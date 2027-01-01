# 北交所财务筛查工具 · 教学演示

同样是 12 个样本，为什么只看毛利率有 6 个入选，加上另外两项就只剩 3 个？在网页中勾选条件，点开任一样本，就能看到每一步的计算。

全部样本和金额均为虚构，不对应真实证券、上市公司或实际持仓。演示只比较样本之间的相对位置，不代表交易所规则或投资建议。

## 打开演示

选择 **Code → Download ZIP**，解压后双击 **[demo.html](demo.html)**。网页内置全部演示数据，可单独离线打开，无需登录、安装软件或连接行情服务。

1. 勾选「只看入选样本」。默认三个条件同时启用，入选的是 A、C、E。
2. 取消「流动比率」，样本 F 也会出现。点开 F，查看它的流动资产和流动负债。
3. 点击「恢复全选」。表格会列出全部样本，并标记每个未入选样本缺少的条件。

## 比较方法

| 指标 | 计算方法 | 演示条件 |
| --- | --- | --- |
| 毛利率 | （营业收入 − 营业成本）÷ 营业收入 | 不低于全样本中位数 |
| 流动比率 | 流动资产 ÷ 流动负债 | 不低于全样本中位数 |
| 存货占流动资产比例 | 存货 ÷ 流动资产 | 不高于全样本中位数 |

每项中位数都从完整输入表计算。勾选多项时取交集，改变勾选顺序不会改变结果。不勾选任何条件时保留全部样本。比较先于显示舍入。

## 用 Python 复算

在解压后的文件夹中运行以下命令。使用 Python 3.9 或以上版本，仅依赖标准库。

```sh
python3 screen.py
python3 screen.py --rules gross stock
python3 screen.py --rules
python3 -m unittest -v
```

前三条命令依次展示全选、只选毛利率与存货占比、取消所有条件的结果。最后一条运行测试。

也可以用 `python3 screen.py --csv sample.csv` 指定本地 UTF-8 文件。网页内置的样本与随附的 [sample.csv](sample.csv) 一致。替换 CSV 只影响命令行计算。

| 列名 | 含义 |
| --- | --- |
| `name` | 唯一样本名 |
| `revenue` / `cost` | 营业收入 / 营业成本 |
| `current_assets` / `current_liabilities` | 流动资产 / 流动负债 |
| `inventory` | 存货 |

按样例的列顺序填写，金额使用相同单位的正整数，存货允许为零。本教学模型只接受成本不高于收入、存货不高于流动资产的样本。

## English

An offline financial screening exercise with 12 fictional examples. Open `demo.html` to compare three ratios against the sample medians, or run `python3 screen.py` for the command-line version. All figures are invented for teaching purposes.
