"""Proposed navigation gateway regression tests; no simulated result is certification."""
import unittest
from tome_navigation_gateway import assess_navigation
Q = "What is coherence?"
TEXT = "QUESTION VERBATIM: "+Q+"\nDOMAIN VERBATIM: "+Q+"\nQUESTION VERBATIM: "+Q
def checker(text):
    return Q, [("A1", True, "fixture")], [], False
def verify(text):
    return False
class NavigationTests(unittest.TestCase):
    def test_text_only(self):
        r = assess_navigation(TEXT,Q,checker,verify)
        self.assertEqual(r["verdict"],"PASS")
        self.assertEqual(r["output_integrity"],"NOT_RUN")
    def test_question_mismatch(self):
        self.assertEqual(assess_navigation(TEXT,Q+"!",checker,verify)["verdict"],"FAIL")
    def test_empty(self):
        self.assertEqual(assess_navigation("",Q,checker,verify)["verdict"],"FAIL")
    def test_bad_digest(self):
        r = assess_navigation(TEXT+"\nOUTPUT ID: invalid",Q,checker,verify)
        self.assertEqual((r["verdict"], r["signature"]), ("PASS", "INVALID"))
    def test_execution_without_digest(self):
        r = assess_navigation(TEXT+"\nEXECUTION STATUS: EXECUTED",Q,checker,verify)
        self.assertEqual((r["verdict"], r["execution_claim"], r["runtime_provenance"]), ("PASS", "EXECUTED_UNVERIFIED", "NOT_ESTABLISHED"))
    def test_canonical_rejection(self):
        self.assertEqual(assess_navigation(TEXT,Q,lambda t:(Q,[("A1",False,"fixture")],[],False),verify)["verdict"],"FAIL")
if __name__ == "__main__":
    unittest.main()
