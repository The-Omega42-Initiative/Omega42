"""CB-936: build records/cobuilder/BACKLOG_VERDICTS.json, Claude's verdicts on backlog items,
for ChatGPT's consolidation (the Originator's instruction of 31 December 2026).
Sources: cb912/reconciliation_items.json (fields written by CB-933) and the CB-935 review table.
Rerun after each backlog record; entries are appended by adding their source here."""
import json, re
rec = json.load(open('records/cobuilder/cb912/reconciliation_items.json'))
V = []
def verdict(field):
    f = field.split(' (')[0]
    return {'REPLAYED': 'AGREES (replayed)', 'VERIFIED': 'AGREES', 'VERIFIED BY ITS CERTIFICATE': 'AGREES (certificate replayed)',
            'NOT YET RECOMPUTED': 'NOT YET RECOMPUTED', 'NOT COMPUTABLE': 'NOT COMPUTABLE', 'PARTLY AGREES': 'PARTLY AGREES'}.get(f, f)
for c in rec['commits']:
    w = [x for x in c['worked'] if x['cb'] in ('CB-933', 'CB-938')]
    if not w: continue
    V.append({'item': c['commit'], 'kind': 'commit (CB-912 class P2)', 'subject': c['subject'], 'files': c['files'],
              'verdict': verdict(c['fields']['verification']), 'detail': c['fields']['verification'],
              'integration': c['fields']['integration'], 'ratification': c['fields']['ratification'],
              'record': 'CB-933', 'receipt': 'records/cobuilder/cb933/', 'note': w[-1]['action'],
              'directive16': 'UP series: constructions on H(3,3) with each choice declared; no new native result; archive' if 'UP' in c['subject'] else '',
              'destination': 'archive' if c['files'][0].startswith('records/') else 'site (already served)'})
src = 'records/cobuilder/2026-12-27_chatgpt_omega_standard_living_unification.md'
rows = []
for l in open('records/cobuilder/cb935/OMEGASTANDARD_CLOSURE_REVIEW.md', encoding='utf-8'):
    m = re.match(r'^\| ((?:[IVXL]+|CLOSURE)[^|]*) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$', l.strip())
    if m and not m.group(1).startswith('Part'):
        part, stmt, cls, rc = (x.strip() for x in m.groups())
        V.append({'item': 'ΩSTANDARD/ΩCLOSURE ' + part, 'kind': 'statement of the synthesis', 'subject': stmt, 'files': [src],
                  'commit': 'bf800911 (added), 7c73ca11 (v0.23)', 'class': cls,
                  'verdict': 'NOT YET RECOMPUTED' if rc.startswith('N') else ('AGREES (argument checked)' if rc.startswith('argument') else 'AGREES'),
                  'detail': rc, 'record': 'CB-935', 'receipt': 'records/cobuilder/cb935/standard_closure_replay.txt',
                  'directive16': 'see cb935/OMEGASTANDARD_CLOSURE_REVIEW.md §2', 'destination': 'P0108 annex (v2.00); P0115 §5 for CLOSURE VII'})
# CB-938: the batch verdicts (1,043 investigations) and the ledger remainder
import glob as _g
for f in sorted(_g.glob('records/cobuilder/cb938/verdicts_*.json')):
    for v in json.load(open(f)):
        V.append({'item': v['investigation'], 'kind': 'ChatGPT investigation (mailbox-2)', 'subject': v['investigation'], 'files': v['files'], 'commits': v['commits'],
                  'verdict': v['verdict'], 'detail': json.dumps(v.get('recomputed', []), ensure_ascii=False)[:600], 'not_recomputed': v.get('not_recomputed', []),
                  'scripts': v.get('scripts', []), 'prior': v.get('prior', ''), 'record': 'CB-938', 'receipt': 'records/cobuilder/cb938/' + f[-15:],
                  'directive16': v.get('contribution', ''), 'superseded_by': v.get('superseded_by', ''), 'significance': v.get('significance', ''), 'destination': v.get('destination', ''), 'note': v.get('note', '')})
_rep = {'CB-492': 'pentome_uncertainty', 'CB-493': 'pentome_stress', 'CB-494': 'pentome_model_audit', 'CB-495': 'pentome_parameter_cb495', 'CB-496': 'pentome_local_law_cb496',
        'CB-500': 'test_pentome_candidate', 'CB-501': 'test_pentome_v02', 'CB-502': 'test_pentome_v03', 'CB-503': 'test_pentome_standalone'}
for i, n in _rep.items():
    V.append({'item': i, 'kind': 'ChatGPT ledger item', 'subject': n, 'files': ['records/instrument_library/' + n + '.py'], 'verdict': 'PARTLY AGREES',
              'detail': 'replayed in an isolated copy, exit 0, its own checks pass (cb938/ledger_remainder/replay_summary.txt); content not re-derived', 'record': 'CB-938',
              'receipt': 'records/cobuilder/cb938/ledger_remainder/', 'destination': 'PenTOME pathway (capability register)'})
for i in ('CB-013', 'CB-024', 'CB-038', 'CB-039', 'CB-046', 'CB-048', 'CB-049', 'CB-115', 'CB-118', 'CB-130', 'CB-136', 'CB-373', 'CB-377', 'CB-504', 'CB-505'):
    V.append({'item': i, 'kind': 'ChatGPT ledger item', 'subject': 'proposal, design or review', 'files': [], 'verdict': 'NOT COMPUTABLE', 'detail': 'read from the ledger claim and evidence; no finite statement', 'record': 'CB-938', 'destination': 'archive'})
V.append({'item': 'CB-069', 'kind': 'ChatGPT ledger item', 'subject': 'XXVII quotient response at E = 0.76315', 'files': [], 'verdict': 'NOT YET RECOMPUTED', 'detail': 'numerical study; evidence path not given in the ledger', 'record': 'CB-938', 'destination': 'archive'})
seen = {}
for v in V:
    seen[v['item']] = seen.get(v['item'], 0) + 1
    if sum(1 for w in V if w['item'] == v['item']) > 1: v['item'] = v['item'] + ' #' + str(seen[v['item']])
assert len({v['item'] for v in V}) == len(V)
out = {'about': "Claude's verdicts on backlog items, for ChatGPT's consolidation. Generated by records/cobuilder/cb936/backlog_verdicts.py. "
                 "Verdicts: AGREES, DIFFERS, NOT YET RECOMPUTED, NOT COMPUTABLE. A verdict is mathematical verification only; ratification is the Originator's.",
       'count': len(V), 'by_verdict': {}, 'verdicts': V}
for v in V:
    b = v['verdict'].split(' (')[0]; out['by_verdict'][b] = out['by_verdict'].get(b, 0) + 1
json.dump(out, open('records/cobuilder/BACKLOG_VERDICTS.json', 'w'), indent=1, ensure_ascii=False)
print(out['count'], out['by_verdict'])
