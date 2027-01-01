import unittest
from p04_packages import demo


class ExampleTests(unittest.TestCase):
    def test_boundary(self):
        import io
        stream = io.StringIO()
        log = demo.logging.Logger("test")
        log.addHandler(demo.logging.StreamHandler(stream))
        self.assertFalse(demo.inspect_stock('{"limit": 4}', 4, log, lambda: 7))
        self.assertEqual(demo.json.loads(stream.getvalue())["at"], 7)

    def test_bad_config(self):
        with self.assertRaises(ValueError):
            demo.limit({"limit": True})
