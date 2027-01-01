import unittest
from p03_iteration import demo


class ExampleTests(unittest.TestCase):
    def test_exhaustion(self):
        it = demo.catalog(["1"])
        self.assertEqual(list(it), ["¥3"])
        self.assertEqual(list(it), [])

    def test_keyword(self):
        self.assertEqual(demo.price(2, rate=4), "¥8")
        with self.assertRaises(TypeError):
            demo.price(2, 4)
