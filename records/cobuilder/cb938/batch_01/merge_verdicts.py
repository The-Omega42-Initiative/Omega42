"""Merge per-investigation verdict parts (parts/<index>.json) into records/cobuilder/cb938/verdicts_01.json,
in batch order; investigations without a part are listed as NOT YET RECOMPUTED (not reached in this pass)."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent
batch = json.loads((H.parent / 'batch_01.json').read_text())
out = []
for i, x in enumerate(batch):
    p = H / 'parts' / ('%02d.json' % i)
    base = dict(investigation=x['investigation'], files=x['files'], commits=x['commits'])
    if p.exists():
        v = json.loads(p.read_text())
        assert v['investigation'] == x['investigation'], (i, v['investigation'])
        v.pop('investigation')
        base.update(v)
    else:
        base.update(verdict='NOT YET RECOMPUTED', recomputed=[], not_recomputed=[{'statement': 'all', 'reason': 'not reached in this pass'}],
                    scripts=[], prior='', contribution='', superseded_by='', significance='', destination='', note='')
    for k in ['verdict', 'recomputed', 'not_recomputed', 'scripts', 'prior', 'contribution', 'superseded_by', 'significance', 'destination', 'note']:
        base.setdefault(k, [] if k in ('recomputed', 'not_recomputed', 'scripts') else '')
    import re
    mm = re.match(r'PREVIOUSLY VERIFIED \((CB-\d+)(.*)\)$', base['verdict'])
    if mm:
        base['verdict'] = 'PREVIOUSLY VERIFIED (%s)' % mm.group(1)
        if mm.group(2).strip(', '): base['note'] = ('Also: ' + mm.group(2).strip(', ') + '. ' + base['note']).strip()
    out.append(base)
s = json.dumps(out, indent=1, ensure_ascii=False)
json.loads(s)
(H.parent / 'verdicts_01.json').write_text(s + '\n')
from collections import Counter
print(len(out), dict(Counter(v['verdict'] for v in out)))
