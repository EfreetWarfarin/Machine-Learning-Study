import unittest
from d03_service import demo


class ExampleTests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(demo.bookstore("/lookup", '{"isbn":"B"}', set()), (200, {"available": False}))

    def test_malformed(self):
        for raw in ("{", "[]", '{"isbn":5}'):
            self.assertEqual(demo.bookstore("/lookup", raw, set())[0], 400)
