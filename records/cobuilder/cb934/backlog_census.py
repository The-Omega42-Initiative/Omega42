"""CB-934: census of the Co-Builder backlog for the Originator's directive 15.
Run from the repository root on cobuilder/mailbox-2 with origin/cobuilder/mailbox fetched.
Mechanical classification; each state says what evidence it rests on. Standard library only."""
import json, os, re, subprocess, collections, glob
def sh(*a): return subprocess.run(a, capture_output=True, text=True).stdout
claude_files = [f for f in sh('git', 'ls-files', 'records').split() if re.search(r'claude', f, re.I) and os.path.isfile(f)]
BLOB = ''.join(open(f, errors='ignore').read() for f in claude_files)
blob = BLOB.lower()
DER = {x[:7] for x in re.findall(r'^\| ([0-9a-f]{7,8}) \|', BLOB, re.M)}
papers = ''.join(open(f, errors='ignore').read() for f in glob.glob('records/papers/drafts/*.md'))
pentome = ''.join(open(f, errors='ignore').read() for f in glob.glob('runtime/pentome/**/*', recursive=True) if os.path.isfile(f) and f.endswith(('.py', '.md', '.json')))
rec = json.load(open('records/cobuilder/cb912/reconciliation_items.json'))
R = {i['id']: i for i in rec['ledger_items']}
out = {}

# A. ledger items by ChatGPT (sole or first author)
L = json.load(open('records/cobuilder/ledger.json'))['items']
G = [e for e in L if 'ChatGPT' in e['by'] and not e['by'].startswith(('Claude', 'Originator', 'the Originator'))]
def cited(i): return re.search(r'\b' + re.escape(i) + r'\b', BLOB) is not None
VERI = {}
try:
    for _v in json.load(open('records/cobuilder/BACKLOG_VERDICTS.json'))['verdicts']:
        VERI[_v['item']] = _v['verdict'].split(' (')[0]
        for _f in _v.get('files', []): VERI[_f] = _v['verdict'].split(' (')[0]
except FileNotFoundError: pass
def state(e):
    i, s = e['id'], e['status']; r = R.get(i, {}); note = (e.get('note') or '') + ' ' + ' '.join(w['action'] for w in r.get('worked', []))
    if s == 'PROPOSED':
        _ev = re.findall(r'records/[^\s;,)]+', e.get('evidence') or '')
        _hit = [VERI[x] for x in [i] + _ev if x in VERI]
        if _hit:
            return {'AGREES': 'independently verified (CB-938 verdict)', 'PREVIOUSLY VERIFIED': 'independently verified (CB-938 verdict)', 'PARTLY AGREES': 'partially verified',
                    'DIFFERS': 'returned for correction', 'NOT COMPUTABLE': 'examined (nothing to compute)', 'NOT YET RECOMPUTED': 'examined, not yet recomputed'}[_hit[0]]
    if s == 'INTEGRATED' or (r and any(w.get('p1') == 'integrated' for w in r.get('worked', []))): return 'integrated into PenTOME or the canon'
    if r.get('disposition_candidate') == 'SUPERSEDED' or re.search(r'supersed', note, re.I): return 'superseded'
    if s in ('CORRECTED', 'CHALLENGED'): return 'returned for correction'
    if s in ('DISPUTED', 'OVERRIDDEN'): return 'unresolved'
    if s in ('AGREED', 'RECOMPUTED', 'VERIFIED', 'RATIFIED'):
        return 'integrated into a living paper' if re.search(r'\b' + i + r'\b', papers) else 'independently verified'
    if s == 'DONE': return 'examined (administrative, nothing to verify)'
    if re.search(r'partly|partial', note, re.I): return 'partially verified'
    return 'examined, not yet verified' if cited(i) else 'not yet examined'
A = collections.Counter(state(e) for e in G)
out['A_ledger_chatgpt_items'] = {'total': len(G), 'states': dict(A.most_common())}
out['A_status'] = dict(collections.Counter(e['status'] for e in G).most_common())

# B. ChatGPT mailbox-2 records grouped into investigations and series
log = sh('git', 'log', '--format=@%h %ad', '--date=short', '--diff-filter=A', '--name-only', 'origin/cobuilder/mailbox-2', '--', 'records/cobuilder/')
add, cur = {}, None
for l in log.split('\n'):
    if l.startswith('@'): cur = l[1:].split()
    elif 'chatgpt' in l.lower() and l.strip(): add[l.strip()] = cur
files = sorted(glob.glob('records/cobuilder/*chatgpt*.md'))
suf = re.compile(r'_(open|close|opening|closing|readback|consultation|ack\w*|receipt|notice)(_\d+)?$')
def stem(f):
    b = re.sub(r'^\d{4}-\d{2}-\d{2}_chatgpt_', '', os.path.basename(f)[:-3])
    while suf.search(b): b = suf.sub('', b)
    return b
def series(s):
    s = re.sub(r'^cb-?\d+_', '', s); m = re.match(r'^(.*?)_(?:[ivxl]+|q\d)(?:_|$)', s)
    return m.group(1) if m else s
def forms(s):
    w = s.split('_'); f = {' '.join(w), s, ''.join(w)}
    if w[0] == 'omega' and len(w) > 1: f |= {'ω' + ''.join(w[1:]), 'ω' + ' '.join(w[1:]), 'ω' + '-'.join(w[1:])}
    if w[0].startswith('omega') and len(w[0]) > 5: f |= {'ω' + w[0][5:] + (' ' + ' '.join(w[1:]) if w[1:] else '')}
    return {x for x in f if len(x) > 4}
inv = collections.defaultdict(list)
for f in files:
    h, d = add.get(f, ('?', '?')); b = os.path.basename(f)
    inv[stem(f)].append({'file': f, 'commit': h, 'date': d, 'cited': b in BLOB or h[:7] in BLOB, 'derived': h[:7] in DER})
ser = collections.defaultdict(list)
for k, v in inv.items(): ser[series(k)].append(k)
named = {s: any(x in blob for x in forms(s)) for s in ser}
# CB-938: verdicts recorded in BACKLOG_VERDICTS.json take precedence over citation heuristics
VER = {}
try:
    for _v in json.load(open('records/cobuilder/BACKLOG_VERDICTS.json'))['verdicts']:
        for _f in _v.get('files', []): VER[_f] = _v['verdict'].split(' (')[0]
except FileNotFoundError: pass
def vstate(vd):
    return {'AGREES': 'independently verified (verdict recorded)', 'PREVIOUSLY VERIFIED': 'independently verified (verdict recorded)',
            'PARTLY AGREES': 'partially verified (verdict recorded)', 'DIFFERS': 'returned for correction (verdict DIFFERS)',
            'NOT COMPUTABLE': 'examined, nothing to compute (verdict recorded)', 'NOT YET RECOMPUTED': 'examined, not yet recomputed (verdict recorded)'}.get(vd, vd)
B = collections.Counter()
for k, v in inv.items():
    _vs = [VER[x['file']] for x in v if x['file'] in VER]
    if _vs and not any(x['derived'] for x in v):
        B[vstate(_vs[0])] += 1; continue
    if any(x['derived'] for x in v): B['independently verified (a DERIVED row names its commit)'] += 1
    elif any(x['cited'] for x in v): B['examined (a Claude record cites its file or commit)'] += 1
    elif named[series(k)]: B['series examined, this item not cited (partially examined)'] += 1
    else: B['not yet examined'] += 1
out['B_mailbox2_chatgpt'] = {'files': len(files), 'investigations': len(inv), 'series': len(ser), 'states': dict(B.most_common())}
unexamined = []
for s, ks in ser.items():
    if named[s]: continue
    u = [k for k in ks if not any(x['cited'] or x['derived'] for x in inv[k])]
    if u: unexamined.append({'series': s, 'investigations': len(u), 'first_date': min(x['date'] for k in u for x in inv[k]),
                             'bytes': sum(os.path.getsize(x['file']) for k in u for x in inv[k]),
                             'files': sorted(x['file'] for k in u for x in inv[k])})
unexamined.sort(key=lambda r: (-r['investigations'], -r['bytes']))
out['B_unexamined_series'] = unexamined

# C. files on the retired mailbox that are not on mailbox-2
ret = [l for l in sh('git', 'ls-tree', '-r', '-z', '--name-only', 'origin/cobuilder/mailbox').split('\0') if l]
only = [f for f in ret if not os.path.exists(f)]
out['C_retired_only'] = {'retired_files': len(ret), 'not_on_mailbox2': len(only),
                         'by_folder': dict(collections.Counter('/'.join(f.split('/')[:2]) for f in only).most_common()), 'files': only}

# D. CB-912 reconciliation progress
cnt = {}
for cl in ('P1', 'P3', 'P4', 'P5', 'P6'):
    S = [i for i in rec['ledger_items'] if cl in i['classes']]
    cnt[cl] = {'items': len(S), 'worked': sum(1 for i in S if i['worked'])}
cnt['P2'] = {'items': len(rec['commits']), 'worked': sum(1 for c in rec['commits'] if c['worked'])}
out['D_cb912'] = cnt

# E. PenTOME version names in ChatGPT records beyond the public line
vers = collections.Counter(m for f in files for m in re.findall(r'PenTOME (0\.(?:[6-9]|1\d)(?:\.\d+)?)\b', open(f, errors='ignore').read()))
out['E_pentome_versions_in_chatgpt_records'] = dict(sorted(vers.items()))
json.dump(out, open('records/cobuilder/cb934/backlog_census.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in out.items() if k not in ('B_unexamined_series', 'C_retired_only')}, indent=1, ensure_ascii=False))
print('unexamined series', len(unexamined), 'investigations', sum(r['investigations'] for r in unexamined))
print('retired only', out['C_retired_only']['not_on_mailbox2'], out['C_retired_only']['by_folder'])
