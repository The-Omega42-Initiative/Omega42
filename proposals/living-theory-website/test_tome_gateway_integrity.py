"""Proposal-only regression tests; injected checkers are test doubles, not canonical audits."""
import unittest
from tome_navigation_gateway import assess_navigation

Q = "What is coherence?"
TEXT = f"QUESTION VERBATIM: {Q}\nQUESTION VERBATIM (L-499): {Q}\nOUTPUT ID: example"
def checker(text):
    return Q, [("A1 anchor", True), ("A2 arms", True), ("A3 format", True), ("A4 layer 1", True)], [], None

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
        # Not a verified signature: accepted on the mathematics, reported INVALID, never VERIFIED.
        for value in (1, "PASS", [True], None, False):
            with self.subTest(value=value):
                result = assess_navigation(TEXT, Q, checker, lambda _: value)
                self.assertEqual(result["signature"], "INVALID")
                self.assertEqual(result["verdict"], "PASS")
                self.assertIn("recommendation", result)

    def test_duplicate_signature(self):
        result = assess_navigation(TEXT + "\nOUTPUT ID: second", Q, checker, lambda _: True)
        self.assertEqual(result["signature"], "DUPLICATE")
        self.assertEqual(result["verdict"], "PASS")

    def test_execution_claim_without_signature_is_unverified(self):
        text = TEXT.rsplit("\n", 1)[0] + "\nEXECUTION STATUS: EXECUTED"
        result = assess_navigation(text, Q, checker, lambda _: True)
        self.assertEqual(result["execution_claim"], "EXECUTED_UNVERIFIED")
        self.assertEqual(result["verdict"], "PASS")

    def test_mathematics_for_a_different_question_fails(self):
        other = lambda _: ("Other question", [("A1 anchor", True), ("A4 layer 1", True)], [], None)
        self.assertEqual(assess_navigation(TEXT, Q, other, lambda _: True)["verdict"], "FAIL")

    def test_variant_execution_claims_are_never_treated_as_verified(self):
        for claim in ("Execution Status: EXECUTED", "EXECUTION STATUS: EXECUTED (canonical_reference.py --check)", "execution status: executed", "**EXECUTION STATUS:** EXECUTED"):
            with self.subTest(claim=claim):
                text = TEXT.rsplit("\n", 1)[0] + "\n" + claim
                self.assertEqual(assess_navigation(text, Q, checker, lambda _: True)["execution_claim"], "EXECUTED_UNVERIFIED")

    def test_math_failure_fails_even_with_signature(self):
        bad = lambda _: (Q, [("arithmetic", False)], [], None)
        self.assertEqual(assess_navigation(TEXT, Q, bad, lambda _: True)["verdict"], "FAIL")

    def test_unknown_or_conflicting_status_is_reported(self):
        for extra in ("EXECUTION STATUS: PENDING", "EXECUTION STATUS: TEXT-ONLY\nEXECUTION STATUS: EXECUTED"):
            with self.subTest(extra=extra):
                result = assess_navigation(TEXT + "\n" + extra, Q, checker, lambda _: True)
                self.assertEqual((result["execution_claim"], result["verdict"]), ("MALFORMED", "PASS"))

    def test_non_execution_statuses_pass_without_signature(self):
        base = TEXT.rsplit("\n", 1)[0]
        for status in ("EXECUTION STATUS: TEXT-ONLY (no script executed)", "EXECUTION STATUS: RECONSTRUCTED (text-only)"):
            with self.subTest(status=status):
                self.assertEqual(assess_navigation(base + "\n" + status, Q, checker, lambda _: True)["verdict"], "PASS")

    def test_canonical_execution_claim_with_signature_passes(self):
        for status in ("EXECUTION STATUS: EXECUTED", "EXECUTION STATUS: EXECUTED (canonical_reference.py --check)"):
            with self.subTest(status=status):
                result = assess_navigation(TEXT + "\n" + status, Q, checker, lambda _: True)
                self.assertEqual((result["verdict"], result["signature"], result["execution_claim"]), ("PASS", "VERIFIED", "EXECUTED"))
                self.assertNotIn("recommendation", result)

    def test_unsigned_navigation_is_accepted_with_recommendation(self):
        result = assess_navigation(TEXT.rsplit("\n", 1)[0], Q, checker, lambda _: True)
        self.assertEqual((result["verdict"], result["signature"]), ("PASS", "ABSENT"))
        self.assertIn("recommendation", result)


    def test_malformed_first_line_is_reported(self):
        result = assess_navigation("QUESTION VERBATIMxyz\n" + TEXT, Q, checker, lambda _: True)
        self.assertEqual((result["verbatim"], result["verdict"]), ("FAIL", "PASS"))

    def test_format_failure_alone_is_reported_not_decisive(self):
        fmt = lambda _: (Q, [("A1 anchor", True), ("A2 arms", True), ("A3 format", False, "layout"), ("A4 layer 1", True)], [], None)
        result = assess_navigation(TEXT, Q, fmt, lambda _: True)
        self.assertEqual((result["verdict"], result["mathematics"], result["canonical"]), ("PASS", "PASS", "FAIL"))
        self.assertEqual(len(result["format_findings"]), 1)

    def test_any_mathematical_failure_is_decisive(self):
        for label in ("A1 anchor", "A2 arms", "A4 layer 1", "unlabelled check"):
            with self.subTest(label=label):
                bad = lambda _, l=label: (Q, [(l, False), ("A3 format", True)], [], None)
                self.assertEqual(assess_navigation(TEXT, Q, bad, lambda _: True)["verdict"], "FAIL")

    def test_format_rows_alone_do_not_establish_mathematics(self):
        only_fmt = lambda _: (Q, [("A3 format", True)], [], None)
        self.assertEqual(assess_navigation(TEXT, Q, only_fmt, lambda _: True)["verdict"], "FAIL")

    def test_layout_and_status_wording_are_not_decisive(self):
        for text in ("QUESTION VERBATIMxyz\n" + TEXT, TEXT + "\nEXECUTION STATUS: PENDING"):
            with self.subTest(text=text[-30:]):
                self.assertEqual(assess_navigation(text, Q, checker, lambda _: True)["verdict"], "PASS")

    def test_omitted_values_are_reported_not_decisive(self):
        omit = lambda _: (Q, [("A1 anchor", True, "ok"), ("A2 arms", False, "Yang PNone (recomputed P7); Yin PNone (recomputed P20)"),
                              ("A3 format", False, "x"), ("A4 layer 1", False, "no (1) INTERNAL line found")], [], None)
        result = assess_navigation(TEXT, Q, omit, lambda _: True)
        self.assertEqual((result["verdict"], len(result["not_reported"])), ("PASS", 2))

    def test_wrongly_stated_values_fail(self):
        for row in (("A2 arms", False, "Yang P3 (recomputed P7)"), ("A2 arms", False, "Yang PNone (recomputed P7); Yin P2 (recomputed P20)"),
                    ("A4 layer 1", False, "norm 4 (recomputed 5)")):
            with self.subTest(row=row):
                bad = lambda _, r=row: (Q, [("A1 anchor", True, "ok"), r], [], None)
                self.assertEqual(assess_navigation(TEXT, Q, bad, lambda _: True)["verdict"], "FAIL")

    def test_anchor_must_be_reported_and_correct(self):
        for detail in ("reported PNone, recomputed P5", "reported P4, recomputed P5"):
            with self.subTest(detail=detail):
                bad = lambda _, d=detail: (Q, [("A1 anchor", False, d), ("A2 arms", True, "ok")], [], None)
                self.assertEqual(assess_navigation(TEXT, Q, bad, lambda _: True)["verdict"], "FAIL")

    def test_missing_anchor_cannot_be_replaced_by_other_math(self):
        for rows in ([("A2 arms", True)], [("A4 layer 1", True)], [("A10 unrelated", True)], [("A1fake", True)]):
            with self.subTest(rows=rows):
                result = assess_navigation(TEXT, Q, lambda _: (Q, rows, [], None), lambda _: True)
                self.assertEqual(result["mathematics"], "FAIL")
                self.assertEqual(result["verdict"], "FAIL")

    def test_digest_does_not_establish_runtime_provenance(self):
        result = assess_navigation(TEXT + "\nEXECUTION STATUS: EXECUTED", Q, checker, lambda _: True)
        self.assertEqual(result["signature"], "VERIFIED")
        self.assertEqual(result["runtime_provenance"], "NOT_ESTABLISHED")

    def test_spacing_and_line_breaks_in_the_question_are_folded(self):
        for asked in (Q + " ", "  " + Q, "What is\ncoherence?", "What  is coherence?", "What is\r\ncoherence?"):
            with self.subTest(asked=asked):
                self.assertEqual(assess_navigation(TEXT, asked, checker, lambda _: True)["domain"], "PASS")

    def test_words_and_punctuation_still_compared_exactly(self):
        for asked in ("What is coherence", "What is cohesion?", "What is coherence!"):
            with self.subTest(asked=asked):
                self.assertEqual(assess_navigation(TEXT, asked, checker, lambda _: True)["verdict"], "FAIL")

    def test_case_and_unicode_form_follow_l348(self):
        for asked in ("what is coherence?", "WHAT IS COHERENCE?", "What is cohe\u0301rence?".replace("e\u0301", "e")):
            with self.subTest(asked=asked):
                self.assertEqual(assess_navigation(TEXT, asked, checker, lambda _: True)["domain"], "PASS")
        nfd = lambda _: ("Qu'est-ce que la conscience\u0301 ?", [("A1 anchor", True)], [], None)
        self.assertEqual(assess_navigation(TEXT, "Qu'est-ce que la conscienc\u00e9 ?", nfd, lambda _: True)["domain"], "PASS")

if __name__ == "__main__":
    unittest.main()
