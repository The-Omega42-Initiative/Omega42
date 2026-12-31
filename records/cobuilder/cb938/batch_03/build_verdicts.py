# Merge per-investigation entries (entries/*.json) into verdicts_03.json in batch order.
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
batch = json.load(open(os.path.join(root, 'batch_03.json')))
out = []
for b in batch:
    p = os.path.join(here, 'entries', b['investigation'] + '.json')
    if os.path.exists(p):
        e = json.load(open(p))
    else:
        e = {"verdict": "NOT YET RECOMPUTED", "recomputed": [], "not_recomputed": [{"statement": "all", "reason": "not reached in this pass"}],
             "scripts": [], "prior": "", "contribution": "", "superseded_by": "", "significance": "", "destination": "", "note": ""}
    rec = {"investigation": b['investigation'], "files": b['files'], "commits": b['commits']}
    for k in ["verdict", "recomputed", "not_recomputed", "scripts", "prior", "contribution", "superseded_by", "significance", "destination", "note"]:
        rec[k] = e.get(k, [] if k in ("recomputed", "not_recomputed", "scripts") else "")
    out.append(rec)
json.dump(out, open(os.path.join(root, 'verdicts_03.json'), 'w'), indent=1)
json.load(open(os.path.join(root, 'verdicts_03.json')))
from collections import Counter
print(len(out), Counter(r['verdict'] for r in out))
