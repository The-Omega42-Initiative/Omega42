"""Regression tests for CB-101 corrections, using actual canonical checker."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
from tome_assessment_gateway import assess

class ErrorPaths(unittest.TestCase):
    def test_checker_exception(self):
        def broken(text):
            raise RuntimeError("test")
        self.assertEqual(assess("x", broken), {"verdict":"FAIL","reason":"checker error"})
    def test_lazy_checker_exception(self):
        def broken(text):
            yield ("SR-CAS", "x", [])
            raise RuntimeError("test")
        self.assertEqual(assess("x", broken)["verdict"], "FAIL")
    def run_cli(self, path):
        p = subprocess.run([sys.executable, str(HERE/"tome_assessment_gateway.py"), str(ROOT), str(path)], capture_output=True, text=True)
        self.assertEqual(p.returncode, 1)
        self.assertEqual(json.loads(p.stdout), {"verdict":"FAIL","reason":"submission read error"})
    def test_non_utf8(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"bad.txt"
            path.write_bytes(bytes([255]))
            self.run_cli(path)
    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as d:
            self.run_cli(Path(d)/"absent.txt")

if __name__ == "__main__":
    unittest.main()
