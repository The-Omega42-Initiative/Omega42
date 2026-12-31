"""CB-938 batch 11: verdict ledger. add(name, **fields) stores one verdict in entries.jsonl and
rebuilds ../verdicts_11.json in batch order; investigations not yet entered are listed as NOT YET RECOMPUTED."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
BATCH = json.load(open(os.path.join(H, '..', 'batch_11.json')))
ENT = os.path.join(H, 'entries.jsonl')
def _load():
    d = {}
    if os.path.exists(ENT):
        for line in open(ENT):
            if line.strip():
                e = json.loads(line); d[e['investigation']] = e
    return d
def rebuild():
    d = _load(); out = []
    for x in BATCH:
        base = {'investigation': x['investigation'], 'files': x['files'], 'commits': x['commits'], 'verdict': 'NOT YET RECOMPUTED',
                'recomputed': [], 'not_recomputed': [{'statement': 'all', 'reason': 'not reached in this pass'}], 'scripts': [], 'prior': '',
                'contribution': '', 'superseded_by': '', 'significance': '', 'destination': '', 'note': ''}
        if x['investigation'] in d:
            e = d[x['investigation']]; base['not_recomputed'] = []
            base.update({k: v for k, v in e.items() if k in base})
        out.append(base)
    p = os.path.join(H, '..', 'verdicts_11.json')
    json.dump(out, open(p, 'w'), indent=1, ensure_ascii=False); json.load(open(p))
    return sum(1 for x in BATCH if x['investigation'] in d)
def add(name, verdict, recomputed=(), not_recomputed=(), scripts=(), prior='', contribution='', superseded_by='', significance='', destination='', note=''):
    assert name in {x['investigation'] for x in BATCH}, name
    R = [{'statement': s, 'stated': str(a), 'recomputed': str(b)} for s, a, b in recomputed]
    NR = [{'statement': s, 'reason': r} for s, r in not_recomputed]
    e = dict(investigation=name, verdict=verdict, recomputed=R, not_recomputed=NR, scripts=list(scripts), prior=prior,
             contribution=contribution, superseded_by=superseded_by, significance=significance, destination=destination, note=note)
    d = _load(); d[name] = e
    with open(ENT, 'w') as f:
        for v in d.values(): f.write(json.dumps(v, ensure_ascii=False) + '\n')
    return rebuild()
