"""Proposed TOME navigation gateway; canonical checkers supplied by trusted checkout."""
import re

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
    result["domain"] = "PASS" if domain == expected_question else "FAIL"
    result["canonical"] = "PASS" if checks and all(row[1] for row in checks) else "FAIL"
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
    result["verdict"] = "PASS" if all(result[k] == "PASS" for k in ("verbatim", "domain", "canonical")) and result["execution_claim"] != "MALFORMED" else "FAIL"
    return result
