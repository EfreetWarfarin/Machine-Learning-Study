"""只检验 P02 账单示例的接口、行为和资源归属。"""

import unittest
from io import StringIO

from p02_interfaces.quote_demo import FullPrice, Invoice, MemberPrice, PriceRule


class BadRule(PriceRule):
    def due(self, cents, *, member):
        return cents + 1


class InvoiceTests(unittest.TestCase):
    def test_abstract_rule_cannot_be_created(self):
        with self.assertRaises(TypeError):
            PriceRule()

    def test_bound_method_and_rules(self):
        for rule, expected in [(FullPrice(), 125), (MemberPrice(), 112)]:
            with self.subTest(rule=type(rule).__name__), StringIO() as sink:
                emit = Invoice(rule).write
                self.assertEqual(sink.getvalue(), "")
                self.assertEqual(emit(125, sink, member=True), expected)
                self.assertFalse(sink.closed)
                self.assertEqual(sink.getvalue(), f"{expected} 分\n")
            self.assertTrue(sink.closed)

    def test_default_and_keyword_only(self):
        with StringIO() as sink:
            invoice = Invoice(MemberPrice())
            self.assertEqual(invoice.write(125, sink), 125)
            with self.assertRaises(TypeError):
                invoice.write(125, sink, True)

    def test_unusable_rule_and_bad_input_leave_sink_untouched(self):
        for rule, cents in [(BadRule(), 125), (FullPrice(), -1)]:
            with self.subTest(cents=cents), StringIO() as sink:
                with self.assertRaises(ValueError):
                    Invoice(rule).write(cents, sink)
                self.assertFalse(sink.closed)
                self.assertEqual(sink.getvalue(), "")

    def test_real_io_failure_reaches_caller(self):
        sink = StringIO()
        sink.close()
        with self.assertRaises(ValueError):
            Invoice(FullPrice()).write(1, sink)
