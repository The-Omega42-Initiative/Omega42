# usage: python3 -I add_verdict.py entry.json  (merges entries into verdicts_05.json in batch order)
import json, sys, os
root = os.path.dirname(os.path.abspath(__file__))
batch = json.load(open(os.path.join(root, '..', 'batch_05.json')))
vpath = os.path.join(root, '..', 'verdicts_05.json')
cur = {v['investigation']: v for v in (json.load(open(vpath)) if os.path.exists(vpath) else [])}
new = json.load(open(sys.argv[1]))
if isinstance(new, dict): new = [new]
fields = ["investigation","files","commits","verdict","recomputed","not_recomputed","scripts","prior","contribution","superseded_by","significance","destination","note"]
for e in new:
    b = next(x for x in batch if x['investigation'] == e['investigation'])
    e.setdefault('files', b['files']); e.setdefault('commits', b['commits'])
    for f in fields: e.setdefault(f, [] if f in ('recomputed','not_recomputed','scripts') else "")
    cur[e['investigation']] = {f: e[f] for f in fields}
out = [cur[b['investigation']] for b in batch if b['investigation'] in cur]
json.dump(out, open(vpath, 'w'), indent=1, ensure_ascii=False)
json.load(open(vpath))
print(len(out), 'verdicts')
