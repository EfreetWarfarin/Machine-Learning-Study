"""只检查验收工具本身，不提供管理器的参考实现。"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock, call, patch

import check_contract as checks


class TestContractTools(TestCase):
    def test_sample_shape(self):
        self.assertEqual(checks.parse_sources('{"a":[0,3],"b":[1,2]}')["a"], [0, 3])

    def test_reject_bad_sample(self):
        for text in ('{"a":[1,2],"a":[3,4]}', '{"a":[0,0],"b":[1,2]}',
                     '{"a":[false,1],"b":[1,2]}', '{"a":[1],"b":[0,1]}',
                     '[["a",[0,1]],["b",[1,2]]]'):
            with self.subTest(text=text), self.assertRaises(AssertionError):
                checks.parse_sources(text)

    def test_detect_lost_key(self):
        with self.assertRaises(AssertionError):
            checks.check_frames({"b": 1}, {"a": 1, "b": 1})

    def test_count_probe_calls(self):
        source = checks.probe("a", [10])
        source.open()
        self.assertEqual(source.read(), {"source_id": "a", "seq": 10})
        source.close()
        checks.check_calls(source, call.open(), call.read(), call.close())
        source.close()
        with self.assertRaises(AssertionError):
            checks.check_calls(source, call.open(), call.read(), call.close())

    def test_probe_does_not_hide_early_read(self):
        source = checks.probe("test", [0])
        source.read()
        source.open()
        with self.assertRaises(AssertionError):
            checks.check_calls(source, call.open(), call.read())

    def test_missing_submission_is_not_success(self):
        with redirect_stdout(StringIO()), patch.object(Path, "is_file", return_value=False):
            self.assertEqual(checks.main([]), 2)

    def test_sample_mode_runs_no_submission(self):
        with redirect_stdout(StringIO()), patch.object(checks, "load_adapter") as loader:
            self.assertEqual(checks.main(["--samples"]), 0)
            loader.assert_not_called()

    def test_invalid_policy_is_rejected(self):
        with TemporaryDirectory() as folder:
            source = Path(folder) / "bad.py"
            source.write_text('READ_POLICY = "unknown"\ncreate = object\n', encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, "READ_POLICY"):
                checks.load_adapter(source)

    def test_empty_adapter_fails_all_cases(self):
        module = Mock(READ_POLICY="isolate")
        module.create.side_effect = object
        output = StringIO()
        with redirect_stdout(output), patch.object(Path, "is_file", return_value=True), \
                patch.object(checks, "load_adapter", return_value=module):
            self.assertEqual(checks.main([]), 1)
        self.assertEqual(module.create.call_count, 7)
        self.assertIn("0/7", output.getvalue())
