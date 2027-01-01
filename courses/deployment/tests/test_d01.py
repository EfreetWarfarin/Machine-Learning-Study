import unittest
from d01_export import demo


class ExampleTests(unittest.TestCase):
    def test_freezing_and_boiling(self):
        demo.np.testing.assert_allclose(demo.calibrate([[32, 212]]), [[0, 100]], atol=1e-5)

    def test_bad_width(self):
        from onnxruntime.capi.onnxruntime_pybind11_state import InvalidArgument
        with self.assertRaises(InvalidArgument):
            demo.calibrate([[32, 50, 212]])
