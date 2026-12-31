"""Merge per-investigation entries (entries/<investigation>.json) into verdicts_12.json, in batch order."""
import json, os, sys
root = os.path.dirname(os.path.abspath(__file__))
cb = os.path.dirname(root)
batch = json.load(open(os.path.join(cb, 'batch_12.json')))
out = []
for x in batch:
    p = os.path.join(root, 'entries', x['investigation'] + '.json')
    if os.path.exists(p):
        e = json.load(open(p))
    else:
        e = {"verdict": "NOT YET RECOMPUTED", "recomputed": [], "not_recomputed": [{"statement": "all", "reason": "not reached in this pass"}],
             "scripts": [], "prior": "", "contribution": "", "superseded_by": "", "significance": "", "destination": "", "note": ""}
    rec = {"investigation": x['investigation'], "files": x['files'], "commits": x['commits']}
    for k in ["verdict", "recomputed", "not_recomputed", "scripts", "prior", "contribution", "superseded_by", "significance", "destination", "note"]:
        rec[k] = e.get(k, [] if k in ("recomputed", "not_recomputed", "scripts") else "")
    out.append(rec)
json.dump(out, open(os.path.join(cb, 'verdicts_12.json'), 'w'), indent=1, ensure_ascii=False)
json.load(open(os.path.join(cb, 'verdicts_12.json')))
from collections import Counter
print(len(out), dict(Counter(r['verdict'] for r in out)))
