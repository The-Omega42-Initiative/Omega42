"""Proposed TOME navigation gateway; canonical checkers supplied by trusted checkout."""
import re

def assess_navigation(text, expected_question, check_one, verify_id):
    result = {"scope": "navigation arithmetic, format and output integrity only"}
    lines = text.splitlines()
    questions = [m.group(1) for line in lines if (m := re.fullmatch(r"QUESTION VERBATIM(?: \(L-499\))?: (.*)", line))]
    result["verbatim"] = "PASS" if len(questions) >= 2 and all(q == expected_question for q in questions) and lines[0].startswith("QUESTION VERBATIM") else "FAIL"
    domain, checks, advisory, script = check_one(text)
    result["domain"] = "PASS" if domain == expected_question else "FAIL"
    result["canonical"] = "PASS" if checks and all(row[1] for row in checks) else "FAIL"
    result["checks"] = checks
    result["advisory"] = advisory
    result["output_integrity"] = ("PASS" if verify_id(text) else "FAIL") if re.search(r"^\s*OUTPUT ID:", text, re.M) else "NOT_RUN"
    result["execution_claim"] = "EXECUTED" if re.search(r"^\s*EXECUTION STATUS: EXECUTED\s*$", text, re.M) else "NOT_ESTABLISHED"
    result["verdict"] = "PASS" if all(result[k] == "PASS" for k in ("verbatim", "domain", "canonical")) and result["output_integrity"] != "FAIL" and (result["execution_claim"] != "EXECUTED" or result["output_integrity"] == "PASS") else "FAIL"
    return result
