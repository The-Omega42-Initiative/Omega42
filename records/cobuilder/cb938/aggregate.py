"""CB-938: aggregate the 13 batch verdict files; map the PROPOSED ChatGPT ledger items onto them by evidence path."""
import json, glob, re, collections
V = []
for f in sorted(glob.glob('records/cobuilder/cb938/verdicts_*.json')):
    for v in json.load(open(f)):
        v['batch'] = f[-7:-5]; V.append(v)
base = lambda s: s.split(' (')[0]
C = collections.Counter(base(v['verdict']) for v in V)
byfile = {}
for v in V:
    for p in v['files']: byfile[p] = v
L = json.load(open('records/cobuilder/ledger.json'))['items']
G = [e for e in L if 'ChatGPT' in e['by'] and not e['by'].startswith(('Claude', 'Originator', 'the Originator')) and e['status'] == 'PROPOSED']
lm = collections.Counter(); unmapped = []
for e in G:
    paths = re.findall(r'records/[^\s;,)]+', e.get('evidence') or '')
    hit = [byfile[p] for p in paths if p in byfile]
    if hit: lm[base(hit[0]['verdict'])] += 1
    else: unmapped.append(e['id'])
out = {'investigations': len(V), 'by_verdict': dict(C.most_common()),
       'differs': [{'batch': v['batch'], 'investigation': v['investigation'], 'recomputed': v['recomputed'], 'note': v.get('note', '')} for v in V if base(v['verdict']) == 'DIFFERS'],
       'high': [{'batch': v['batch'], 'investigation': v['investigation'], 'significance': v['significance'], 'destination': v.get('destination', '')} for v in V if str(v.get('significance', '')).startswith('HIGH')],
       'not_yet_recomputed': [{'batch': v['batch'], 'investigation': v['investigation'], 'reason': v.get('not_recomputed', '')} for v in V if base(v['verdict']) == 'NOT YET RECOMPUTED'],
       'ledger_proposed_chatgpt': len(G), 'ledger_mapped_by_verdict': dict(lm.most_common()), 'ledger_unmapped': unmapped}
json.dump(out, open('records/cobuilder/cb938/SUMMARY.json', 'w'), indent=1, ensure_ascii=False)
print(out['investigations'], out['by_verdict']); print('DIFFERS', [(d['batch'], d['investigation']) for d in out['differs']])
print('HIGH', [(h['batch'], h['investigation']) for h in out['high']])
print('NYR', len(out['not_yet_recomputed'])); print('ledger', len(G), dict(lm), 'unmapped', len(unmapped), unmapped[:15])
