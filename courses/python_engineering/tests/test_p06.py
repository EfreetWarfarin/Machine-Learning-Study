import unittest
from p06_recovery import demo


class ExampleTests(unittest.TestCase):
    def test_retry_read(self):
        self.assertEqual(demo.asyncio.run(demo.forecast([0.1, 0])), 18)

    def test_exhausted(self):
        with self.assertRaises(TimeoutError):
            demo.asyncio.run(demo.forecast([0.1]))
