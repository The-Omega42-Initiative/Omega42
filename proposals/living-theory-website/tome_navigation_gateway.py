"""Proposed TOME navigation gateway; canonical checkers supplied by trusted checkout."""
import re
import unicodedata

def assess_navigation(text, expected_question, check_one, verify_id):
    result = {"scope": "navigation arithmetic, format and output integrity only"}
    if not isinstance(text, str) or not text.strip() or not isinstance(expected_question, str) or not expected_question.strip():
        return {**result, "verbatim": "FAIL", "canonical": "NOT_RUN", "output_integrity": "NOT_RUN", "verdict": "FAIL"}
    lines = text.splitlines()
    questions = [m.group(1) for line in lines if (m := re.fullmatch(r"QUESTION VERBATIM(?: \(L-499\))?: (.*)", line))]
    first_is_verbatim = bool(lines) and re.fullmatch(r"QUESTION VERBATIM(?: \(L-499\))?: (.*)", lines[0]) is not None
    result["verbatim"] = "PASS" if len(questions) >= 2 and all(q == expected_question for q in questions) and first_is_verbatim else "FAIL"
    try:
        domain, checks, advisory, script = check_one(text)
        if not isinstance(domain, str) or not isinstance(checks, (list, tuple)):
            raise ValueError("Malformed canonical checker result")
        if any(not isinstance(row, (list, tuple)) or len(row) < 2 or type(row[1]) is not bool for row in checks):
            raise ValueError("Malformed canonical checker finding")
    except Exception:
        return {**result, "canonical": "ERROR", "verdict": "FAIL", "output_integrity": "NOT_RUN"}
    # Question identity per L-348 / L-414 (canonical_domain_form): Unicode NFC, every run of whitespace
    # collapsed, ends trimmed, case-folded -- the differences the canon permits between two verbatim copies.
    # Words and punctuation are compared exactly. (Canonical counts are invariant under all of these.)
    def same_question(a, b):
        form = lambda q: re.sub(r"\s+", " ", unicodedata.normalize("NFC", q)).strip().casefold()
        return form(a) == form(b)
    result["domain"] = "PASS" if same_question(domain, expected_question) else "FAIL"
    result["canonical"] = "PASS" if checks and all(row[1] for row in checks) else "FAIL"
    # Originator ruling, 5 Dec 2026: "All that matters is mathematical legitimacy."
    # Format rows (A3, or a row labelled "format") are reported; every other row is mathematical and must pass.
    # Unrecognised rows count as mathematical (fail closed).
    is_format = lambda label: str(label).startswith("A3") or str(label).strip().lower() == "format"
    # A value the navigation omits is not a mathematical error; a value it states wrongly is.
    # Omission is recognised only for the canonical checker's own omission messages (fail closed otherwise),
    # and the anchor (A1) must always be reported and correct.
    def omitted(row):
        label, ok = str(row[0]), row[1]
        detail = str(row[2]) if len(row) > 2 else ""
        if ok or label.startswith("A1"):
            return False
        if label.startswith("A4"):
            return detail == "no (1) INTERNAL line found"
        if label.startswith("A2"):
            items = [part.strip() for part in detail.split(";") if part.strip()]
            return bool(items) and all(re.match(r"\S+ PNone \(recomputed P\d+\)$", part) for part in items)
        return False
    math_rows = [row for row in checks if not is_format(row[0])]
    result["format_findings"] = [row for row in checks if is_format(row[0]) and not row[1]]
    result["not_reported"] = [row for row in math_rows if omitted(row)]
    stated = [row for row in math_rows if not omitted(row)]
    anchor_ok = any(re.match(r"^A1(?:\s|$)", str(row[0])) and row[1] for row in stated)
    result["mathematics"] = "PASS" if stated and anchor_ok and all(row[1] for row in stated) else "FAIL"
    result["checks"] = checks
    result["advisory"] = advisory
    # Originator ruling, 5 Dec 2026: a navigation whose mathematics checks out is accepted regardless of
    # signature. A verified signature is preferred and recommended; its state is reported, never a gate.
    ids = re.findall(r"^[ \t]*OUTPUT ID:.*$", text, re.M)
    if not ids:
        signature = "ABSENT"
    elif len(ids) > 1:
        signature = "DUPLICATE"
    else:
        try:
            signature = "VERIFIED" if verify_id(text) is True else "INVALID"
        except Exception:
            signature = "INVALID"
    result["signature"] = signature
    result["output_integrity"] = {"VERIFIED": "PASS", "ABSENT": "NOT_RUN"}.get(signature, "FAIL")
    # Status word read case-insensitively; a trailing note such as "(canonical_reference.py ...)" is allowed.
    statuses = [m.group(1).upper() for line in lines
                if (m := re.match(r"(?i)\s*\**\s*execution\s+status\s*:\**\s*([A-Za-z-]+)", line))]
    if any(word not in ("EXECUTED", "TEXT-ONLY", "RECONSTRUCTED") for word in statuses) or len(set(statuses)) > 1:
        result["execution_claim"] = "MALFORMED"
    elif "EXECUTED" in statuses:
        # A digest binds content, not runtime provenance; execution remains a claim.
        result["execution_claim"] = "EXECUTED" if signature == "VERIFIED" else "EXECUTED_UNVERIFIED"
        result["runtime_provenance"] = "NOT_ESTABLISHED"
    else:
        result["execution_claim"] = "NOT_ESTABLISHED"
    if signature != "VERIFIED":
        result["recommendation"] = "A verified OUTPUT ID is preferred and recommended; see the separate admission verdict."
    # Admission rests on mathematical legitimacy only: the recomputed mathematics passes, for the question asked.
    # Verbatim layout, format rows, execution-status wording and signature are reported, never decisive.
    result["verdict"] = "PASS" if result["mathematics"] == "PASS" and result["domain"] == "PASS" else "FAIL"
    return result
