"""只检验 P01 示例及其反例，不替代独立练习。"""

import unittest

from p01_objects.ledger_demo import compare_copies, make_receipt_printer, price_of


class LedgerTests(unittest.TestCase):
    def test_copy_boundaries(self):
        copies = compare_copies()
        original = copies["原件"]
        self.assertIs(copies["别名"], original)
        self.assertIsNot(copies["浅拷贝"], original)
        self.assertIs(copies["浅拷贝"][0], original[0])
        self.assertEqual(copies["浅拷贝"], [["茶", "咖啡"], ["苹果"]])
        self.assertEqual(copies["深拷贝"], [["茶"], ["苹果"]])

    def test_counterexample_persists_across_calls(self):
        # 这里验证的是错误现象能复现，不代表这种写法可用于独立订单。
        issue = make_receipt_printer()
        one = issue("茶")
        self.assertEqual(one, ["茶"])
        self.assertIs(issue("苹果"), one)
        self.assertEqual(one, ["茶", "苹果"])
        self.assertEqual(make_receipt_printer()("面包"), ["面包"])

    def test_zero_price_is_valid(self):
        self.assertEqual(price_of({"赠品": 0}, "赠品"), 0)

    def test_unknown_item_retains_cause(self):
        with self.assertRaises(ValueError) as caught:
            price_of({}, "茶")
        self.assertIsInstance(caught.exception.__cause__, KeyError)

    def test_negative_price_is_invalid(self):
        with self.assertRaisesRegex(ValueError, "负"):
            price_of({"茶": -1}, "茶")
