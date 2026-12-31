"""Helper: merge verdict entries (JSON list on stdin) and rewrite verdicts_06.json in batch order."""
import json, sys, os
ROOT = os.path.dirname(os.path.abspath(__file__))
CB = os.path.dirname(ROOT)
batch = json.load(open(os.path.join(CB, 'batch_06.json')))
store = os.path.join(ROOT, 'entries.json')
entries = json.load(open(store)) if os.path.exists(store) else {}
for e in json.load(sys.stdin):
    entries[e['investigation']] = e
json.dump(entries, open(store, 'w'), indent=1, ensure_ascii=False)
out = []
for b in batch:
    e = entries.get(b['investigation'])
    base = dict(investigation=b['investigation'], files=b['files'], commits=b['commits'])
    if e is None:
        base.update(verdict='NOT YET RECOMPUTED', recomputed=[], not_recomputed=[{"statement": "all", "reason": "not reached in this pass"}],
                    scripts=[], prior='', contribution='', superseded_by='', significance='', destination='', note='')
    else:
        for k in ('verdict','recomputed','not_recomputed','scripts','prior','contribution','superseded_by','significance','destination','note'):
            base[k] = e.get(k, [] if k in ('recomputed','not_recomputed','scripts') else '')
    out.append(base)
s = json.dumps(out, indent=1, ensure_ascii=False)
json.loads(s)
open(os.path.join(CB, 'verdicts_06.json'), 'w').write(s + '\n')
print('entries', len(entries), 'of', len(batch))
