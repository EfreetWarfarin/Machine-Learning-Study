import unittest
from p05_concurrency import demo


class ExampleTests(unittest.TestCase):
    def test_full(self):
        self.assertEqual(demo.print_shop("ABC", 2), (["A", "B"], ["C"]))

    def test_empty(self):
        self.assertEqual(demo.print_shop([], 1), ([], []))
