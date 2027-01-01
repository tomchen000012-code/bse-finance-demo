"""在本地比较一组虚构财务样本，按所选条件的交集展示结果。"""

import argparse
import csv
from fractions import Fraction
from pathlib import Path
from statistics import median

SAMPLE = Path(__file__).with_name("sample.csv")
COLUMNS = ["name", "revenue", "cost", "current_assets", "current_liabilities", "inventory"]
LABELS = {"gross": "毛利率", "current": "流动比率", "stock": "存货占流动资产比例"}


def read_rows(source):
    """读取整数金额，逐行校验并计算精确比值。"""
    reader = csv.reader(source, strict=True)
    if next(reader, None) != COLUMNS:
        raise ValueError("表头须为 " + ",".join(COLUMNS))
    rows = {}
    for fields in reader:
        where = f"第 {reader.line_num} 行"
        if len(fields) != len(COLUMNS):
            raise ValueError(where + "列数错误")
        name, *amounts = (value.strip() for value in fields)
        if not name or not name.isprintable() or name in rows:
            raise ValueError(where + "需要唯一且可显示的样本名")
        if not all(x.isascii() and x.isdecimal() for x in amounts):
            raise ValueError(where + "金额须为十进制非负整数")
        revenue, cost, assets, liabilities, inventory = map(int, amounts)
        if min(revenue, cost, assets, liabilities) <= 0:
            raise ValueError(where + "仅存货可以为零")
        if cost > revenue or inventory > assets:
            raise ValueError(where + "超出本演示范围，成本须不高于收入，存货须不高于流动资产")
        rows[name] = {
            "gross": Fraction(revenue - cost, revenue),
            "current": Fraction(assets, liabilities),
            "stock": Fraction(inventory, assets),
        }
    if not rows:
        raise ValueError("需要至少一行样本")
    return rows


def screen(rows, rules):
    """始终使用全样本中位数。条件顺序不影响结果，等于中位数也满足条件。"""
    centers = {key: median(row[key] for row in rows.values()) for key in LABELS}
    selected = []
    for name, row in rows.items():
        if all(row[k] <= centers[k] if k == "stock" else row[k] >= centers[k] for k in rules):
            selected.append(name)
    return centers, selected


def display(key, number):
    if key == "current":
        return f"{float(number):.2f}"
    return f"{float(number):.2%}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=SAMPLE, help="同格式的本地 UTF-8 文件")
    parser.add_argument("--rules", nargs="*", choices=list(LABELS), default=list(LABELS),
                        help="默认全选，单独写 --rules 则展示全部样本")
    args = parser.parse_args()
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as source:
            rows = read_rows(source)
        centers, selected = screen(rows, args.rules)
        lines = [name + "  " + "  ".join(display(k, rows[name][k]) for k in LABELS)
                 for name in selected]
        medians = "  ".join(LABELS[k] + " " + display(k, centers[k]) for k in LABELS)
    except OSError:
        parser.error("无法打开本地 CSV 文件")
    except (UnicodeError, csv.Error):
        parser.error("请检查 UTF-8 编码和 CSV 引号")
    except OverflowError:
        parser.error("数值超出显示范围")
    except ValueError as exc:
        parser.error(str(exc))

    conditions = [LABELS[k] + (" ≤ 中位数" if k == "stock" else " ≥ 中位数")
                  for k in LABELS if k in args.rules]
    print("全样本中位数  " + medians)
    print("筛查条件  " + ("，".join(conditions) or "未启用条件"))
    print(f"符合条件  {len(selected)} / {len(rows)}")
    print("名称  " + "  ".join(LABELS.values()))
    for line in lines:
        print(line)


if __name__ == "__main__":
    main()
