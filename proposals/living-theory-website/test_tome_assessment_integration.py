"""Integration tests using the trusted checkout's actual canonical checker."""
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import srcas_check as canonical
from tome_assessment_gateway import assess

class Integration(unittest.TestCase):
    def verdict(self, text, expected="SR-CAS"):
        return assess(text, canonical.check, expected)["verdict"]
    def test_valid(self):
        self.assertEqual(self.verdict(canonical.GOOD_V + canonical.GOOD_R), "PASS")
    def test_empty(self):
        self.assertEqual(self.verdict(""), "FAIL")
    def test_wrong_score(self):
        self.assertEqual(self.verdict(canonical.GOOD_V + canonical.GOOD_R.replace("Base Score: 0.79", "Base Score: 0.90")), "FAIL")
    def test_missing_verification(self):
        self.assertEqual(self.verdict(canonical.GOOD_R), "FAIL")
    def test_wrong_type(self):
        self.assertEqual(self.verdict(canonical.GOOD_S), "FAIL")
    def test_snca(self):
        self.assertEqual(self.verdict(canonical.GOOD_S, "SNCA"), "PASS")
    def test_halt_format_only(self):
        result = assess(canonical.HALT, canonical.check)
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["scope"], "assessment format and checker arithmetic only")
    def test_mixed(self):
        self.assertEqual(self.verdict(canonical.GOOD_V + canonical.GOOD_R + canonical.GOOD_S), "FAIL")

if __name__ == "__main__":
    unittest.main()
