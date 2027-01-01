"""运行 python3 -m unittest -v 即可检查演示工具。"""

import io
import subprocess
import sys
import unittest
from fractions import Fraction

import screen


def read(text):
    return screen.read_rows(io.StringIO(",".join(screen.COLUMNS) + "\n" + text))


class ScreenTests(unittest.TestCase):
    def setUp(self):
        with screen.SAMPLE.open(encoding="utf-8", newline="") as f:
            self.rows = screen.read_rows(f)

    def test_all_combinations(self):
        expected = {
            "": "ABCDEFGHIJKL",
            "gross": "ACEFIL",
            "current": "ACDEKL",
            "stock": "ABCDEF",
            "gross current": "ACEL",
            "gross stock": "ACEF",
            "current stock": "ACDE",
            "gross current stock": "ACE",
        }
        for rules, letters in expected.items():
            with self.subTest(rules=rules):
                centers, names = screen.screen(self.rows, rules.split())
                self.assertEqual(centers, {"gross": Fraction(3, 10), "current": Fraction(9, 5),
                                           "stock": Fraction(1, 4)})
                self.assertEqual(names, ["样本 " + x for x in letters])
                self.assertEqual(screen.screen(self.rows, rules.split()[::-1])[1], names)

    def test_median_inclusive_and_zero_stock(self):
        rows = read("A,10,10,12,6,0\nB,12,6,10,5,0\nC,15,3,8,4,0")
        self.assertEqual(screen.screen(rows, list(screen.LABELS))[1], ["B", "C"])

    def test_compare_before_rounding(self):
        rows = read("A,10,7,101,100,0\nB,10,7,102,101,0")
        self.assertEqual(screen.screen(rows, ["current"])[1], ["A"])

    def test_bad_rows(self):
        for text in ["", "A,10,2", ",10,5,6,3,2", "A,10,5,6,3,2\nA,20,5,6,3,1",
                     "A,10,11,6,3,2", "A,10,5,6,3,7", "A,10,5,6,0,2", "A,10,5,6,3,-1",
                     "A,10,2.5,6,3,0", "A,10,NaN,6,3,0", "A,0,0,6,3,0", "A,1,1,0,3,0"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                read(text)
        with self.assertRaises(ValueError):
            screen.read_rows(io.StringIO("name,amount\nA,10"))

    def test_command_line(self):
        for flags, count in [([], 3), (["--rules", "gross", "stock"], 4), (["--rules"], 12)]:
            result = subprocess.run([sys.executable, "-X", "utf8", screen.__file__,
                                     "--csv", str(screen.SAMPLE), *flags],
                                    check=True, capture_output=True, encoding="utf-8")
            self.assertIn(f"符合条件  {count} / 12", result.stdout)


if __name__ == "__main__":
    unittest.main()
