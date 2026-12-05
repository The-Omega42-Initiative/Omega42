"""Proposal-only regression tests; injected checkers are test doubles, not canonical audits."""
import unittest
from tome_navigation_gateway import assess_navigation

Q = "What is coherence?"
TEXT = f"QUESTION VERBATIM: {Q}\nQUESTION VERBATIM (L-499): {Q}\nOUTPUT ID: example"
def checker(text):
    return Q, [("format", True)], [], None

class GatewayIntegrity(unittest.TestCase):
    def test_valid_fixture(self):
        self.assertEqual(assess_navigation(TEXT, Q, checker, lambda _: True)["verdict"], "PASS")

    def test_invalid_input_never_calls_checker(self):
        def forbidden(_):
            self.fail("Invalid input reached checker")
        for value in ("", "  ", None, 42):
            with self.subTest(value=value):
                result = assess_navigation(value, Q, forbidden, forbidden)
                self.assertEqual(result["canonical"], "NOT_RUN")
                self.assertEqual(result["verdict"], "FAIL")

    def test_invalid_expected_question(self):
        for value in ("", " ", None, 42):
            self.assertEqual(assess_navigation(TEXT, value, checker, lambda _: True)["verdict"], "FAIL")

    def test_malformed_checker(self):
        for value in (None, (Q, None, [], None), (Q, [("format", 1)], [], None)):
            with self.subTest(value=value):
                result = assess_navigation(TEXT, Q, lambda _: value, lambda _: True)
                self.assertEqual(result["canonical"], "ERROR")
                self.assertEqual(result["verdict"], "FAIL")

    def test_truthy_signature_not_boolean(self):
        for value in (1, "PASS", [True], None, False):
            self.assertEqual(assess_navigation(TEXT, Q, checker, lambda _: value)["verdict"], "FAIL")

    def test_duplicate_signature(self):
        self.assertEqual(assess_navigation(TEXT + "\nOUTPUT ID: second", Q, checker, lambda _: True)["verdict"], "FAIL")

    def test_execution_requires_signature(self):
        text = TEXT.rsplit("\n", 1)[0] + "\nEXECUTION STATUS: EXECUTED"
        self.assertEqual(assess_navigation(text, Q, checker, lambda _: True)["verdict"], "FAIL")

    def test_question_mismatch(self):
        self.assertEqual(assess_navigation(TEXT.replace(Q, "Other question"), Q, checker, lambda _: True)["verdict"], "FAIL")

    def test_noncanonical_execution_claim_fails(self):
        # Variant spellings of an execution claim still require the signature.
        for claim in ("Execution Status: EXECUTED", "EXECUTION STATUS: EXECUTED (canonical_reference.py --check)", "execution status: executed", "**EXECUTION STATUS:** EXECUTED"):
            with self.subTest(claim=claim):
                text = TEXT.rsplit("\n", 1)[0] + "\n" + claim
                self.assertEqual(assess_navigation(text, Q, checker, lambda _: True)["verdict"], "FAIL")

    def test_unknown_or_conflicting_status_fails(self):
        for extra in ("EXECUTION STATUS: PENDING", "EXECUTION STATUS: TEXT-ONLY\nEXECUTION STATUS: EXECUTED"):
            with self.subTest(extra=extra):
                self.assertEqual(assess_navigation(TEXT + "\n" + extra, Q, checker, lambda _: True)["verdict"], "FAIL")

    def test_non_execution_statuses_pass_without_signature(self):
        base = TEXT.rsplit("\n", 1)[0]
        for status in ("EXECUTION STATUS: TEXT-ONLY (no script executed)", "EXECUTION STATUS: RECONSTRUCTED (text-only)"):
            with self.subTest(status=status):
                self.assertEqual(assess_navigation(base + "\n" + status, Q, checker, lambda _: True)["verdict"], "PASS")

    def test_canonical_execution_claim_with_signature_passes(self):
        for status in ("EXECUTION STATUS: EXECUTED", "EXECUTION STATUS: EXECUTED (canonical_reference.py --check)"):
            text = TEXT + "\n" + status
            self.assertEqual(assess_navigation(text, Q, checker, lambda _: True)["verdict"], "PASS")

    def test_first_line_must_be_a_full_verbatim_line(self):
        self.assertEqual(assess_navigation("QUESTION VERBATIMxyz\n" + TEXT, Q, checker, lambda _: True)["verdict"], "FAIL")

if __name__ == "__main__":
    unittest.main()
