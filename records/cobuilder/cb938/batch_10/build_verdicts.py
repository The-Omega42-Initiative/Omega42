# Assemble verdicts_10.json from entries.jsonl (later lines override earlier for same investigation).
import json, sys
base = sys.argv[1]
batch = json.load(open(base + '/batch_10.json'))
ent = {}
try:
    for line in open(base + '/batch_10/entries.jsonl'):
        if line.strip():
            e = json.loads(line); ent[e['investigation']] = e
except FileNotFoundError:
    pass
out = []
for b in batch:
    e = ent.get(b['investigation'])
    if e is None:
        e = {"verdict": "NOT YET RECOMPUTED", "recomputed": [], "not_recomputed": [{"statement": "all", "reason": "not reached in this pass"}],
             "scripts": [], "prior": "", "contribution": "", "superseded_by": "", "significance": "", "destination": "", "note": ""}
    row = {"investigation": b['investigation'], "files": b['files'], "commits": b['commits']}
    for k in ["verdict", "recomputed", "not_recomputed", "scripts", "prior", "contribution", "superseded_by", "significance", "destination", "note"]:
        row[k] = e.get(k, [] if k in ("recomputed", "not_recomputed", "scripts") else "")
    out.append(row)
json.dump(out, open(base + '/verdicts_10.json', 'w'), indent=1, ensure_ascii=False)
json.load(open(base + '/verdicts_10.json'))
from collections import Counter
print(len(out), Counter(r['verdict'] for r in out))
