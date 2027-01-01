import unittest
from d02_performance import demo


class ExampleTests(unittest.TestCase):
    def test_tail(self):
        self.assertEqual(demo.nearest([80] + [2] * 19, .95), 2)
        self.assertEqual(demo.nearest([80] * 2 + [2] * 18, .95), 80)

    def test_empty(self):
        with self.assertRaises(ValueError):
            demo.nearest([], .5)
