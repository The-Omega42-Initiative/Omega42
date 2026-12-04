"""Proposed TOME admission adapter. Run from a trusted checkout; never execute submissions."""
import argparse
import json
from pathlib import Path
import sys

def assess(text, checker, expected="SR-CAS"):
    if expected not in ("SR-CAS", "SNCA"):
        raise ValueError("unknown assessment type")
    try:
        rows = list(checker(text))
    except Exception:
        return {"verdict":"FAIL","reason":"checker error"}
    if not rows:
        return {"verdict":"FAIL","reason":"missing assessment"}
    # The canonical checker returns (kind, name, list[str]) tuples.
    # Reject malformed records before interpreting their findings.
    for row in rows:
        if not isinstance(row, (tuple, list)) or len(row) != 3:
            return {"verdict":"FAIL","reason":"malformed checker record"}
        kind, name, problems = row
        if (not isinstance(kind, str) or not isinstance(name, str)
                or not isinstance(problems, list)
                or not all(isinstance(problem, str) for problem in problems)):
            return {"verdict":"FAIL","reason":"malformed checker record"}
    if any(kind != expected or problems for kind, _, problems in rows):
        return {"verdict":"FAIL","reason":"unexpected type or checker findings"}
    return {"verdict":"PASS","scope":"assessment format and checker arithmetic only","count":len(rows)}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("checkout",type=Path)
    p.add_argument("submission",type=Path)
    p.add_argument("--expected",choices=["SR-CAS","SNCA"],default="SR-CAS")
    a=p.parse_args()
    sys.path.insert(0,str(a.checkout.resolve()/"tools"))
    from srcas_check import check
    try:
        result=assess(a.submission.read_text(encoding="utf-8"),check,a.expected)
    except (OSError, UnicodeError):
        result={"verdict":"FAIL","reason":"submission read error"}
    print(json.dumps(result,sort_keys=True))
    return 0 if result["verdict"]=="PASS" else 1

if __name__=="__main__":
    sys.exit(main())
