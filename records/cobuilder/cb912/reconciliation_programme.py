"""CB-912: the reconciliation programme's item list, the exact overlaps of its six classes, and five separate status fields.

    python3 records/cobuilder/cb912/reconciliation_programme.py > records/cobuilder/cb912/reconciliation_programme.txt
Reads records/cobuilder/cb911/reconciliation.json (the six classes, computed by cb911/reconciliation.py at main d473062b and
mailbox-2 ab4ff3bb), records/cobuilder/ledger.json and git (main). Writes records/cobuilder/cb912/reconciliation_items.json.
Derived; the scheduled runs update only the status fields of an item and its 'worked' list, never the class membership.

Classes (the Originator's priority order of 26 December 2026):
  P1 PenTOME integration candidates (cb911 R6)    P2 unacknowledged commits (cb911 R1; commits, not ledger items)
  P3 corrected and disputed results (cb911 R5)    P4 verified or ratified, evidence not on main (cb911 R3)
  P5 unverified ChatGPT ledger items (cb911 R2)   P6 matters for the Originator (cb911 R7)
Five fields per ledger item, each from a stated mechanical rule, to be confirmed by reading:
  acknowledgement  AUTHOR-CLAUDE for Claude's own items; ACKNOWLEDGED when a Claude-written file names the item's id or
                   evidence; otherwise NOT ACKNOWLEDGED
  verification     from the ledger status: VERIFIED (RECOMPUTED, AGREED, VERIFIED, INTEGRATED), CORRECTED, DISPUTED,
                   DONE (administrative), UNVERIFIED (PROPOSED, IN PROGRESS)
  ratification     RATIFIED when the status is RATIFIED or the note records an Originator ratification or approval;
                   otherwise NOT RATIFIED (an approval of a direction is recorded as DIRECTION APPROVED)
  integration      ON MAIN when an evidence path is on main; otherwise MAILBOX ONLY
  publication      SERVED when an evidence path is under site/ or papers/ on main, or the note names a deployment; otherwise NOT SERVED
Disposition (class P4 only), a CANDIDATE to be confirmed by reading: ARCHIVE for administrative kinds (governance,
ratification, approval, record, release, process, directive, priority, scope, review); SUPERSEDED when a later ledger item
names the id with corrected, superseded or replaced; INTEGRATE otherwise.
"""
import json, os, re, subprocess, collections, itertools
git = lambda *a: subprocess.run(['git'] + list(a), capture_output=True, text=True).stdout
HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, '..', 'cb911', 'reconciliation.json'), encoding='utf-8'))
L = json.load(open(os.path.join(HERE, '..', 'ledger.json'), encoding='utf-8'))['items']
I = {e['id']: e for e in L}
main = R['refs']['main']
on_main = set(git('ls-tree', '-r', '--name-only', main).split('\n'))
claude_files = [f for f in git('ls-tree', '-r', '--name-only', 'HEAD').split('\n') if re.match(r'records/cobuilder/.*claude.*\.md$', f) or re.match(r'records/cobuilder/cb9\d\d/', f)]
ctext = '\n'.join(open(f, encoding='utf-8', errors='replace').read() for f in claude_files if os.path.isfile(f))
C = {'P1': set(R['R6_pentome_candidates']), 'P3': {x[0] for x in R['R5_contradictions']}, 'P4': set(R['R3_verified_not_on_main']),
     'P5': set(R['R2_unverified_chatgpt']), 'P6': set(R['R7_originator'])}
VER = {'RECOMPUTED': 'VERIFIED', 'AGREED': 'VERIFIED', 'VERIFIED': 'VERIFIED', 'INTEGRATED': 'VERIFIED', 'MEASURED': 'VERIFIED',
       'CORRECTED': 'CORRECTED', 'DISPUTED': 'DISPUTED', 'DONE': 'DONE', 'RATIFIED': 'VERIFIED', 'PROPOSED': 'UNVERIFIED', 'IN': 'UNVERIFIED'}
ADMIN = {'governance', 'ratification', 'approval', 'record', 'release', 'process', 'directive', 'priority', 'scope', 'review', 'clarification'}


def ev(e):
    return [x.strip().rstrip('/') for x in re.split(r'[;,]\s*', e.get('evidence', '') or '') if x.strip().startswith(('records/', 'site/', 'papers/', 'docs/', 'tools/', 'research/'))]


def fields(e):
    st = str(e.get('status', '')).split(' ')[0]
    note = (e.get('note') or '') + ' ' + (e.get('claim') or '')
    paths = ev(e)
    on = [p for p in paths if p in on_main or any(m.startswith(p + '/') for m in on_main)]
    if str(e.get('by', '')).startswith('Claude'):
        ack = 'AUTHOR-CLAUDE'
    else:
        ack = 'ACKNOWLEDGED' if (re.search(r'\b%s\b' % re.escape(e['id']), ctext) or any(os.path.basename(p) in ctext for p in paths)) else 'NOT ACKNOWLEDGED'
    if st == 'RATIFIED' or re.search(r'(Ratified|ratified|Approved|approved) by the Originator|Originator (explicitly |directly )?ratif|Originator approval|Originator ratification of', note):
        rat = 'RATIFIED'
    elif re.search(r'Originator approved', note):
        rat = 'DIRECTION APPROVED'
    else:
        rat = 'NOT RATIFIED'
    pub = 'SERVED' if any(p.startswith(('site/', 'papers/')) for p in on) or re.search(r'deployed|verified live', note) else 'NOT SERVED'
    return {'acknowledgement': ack, 'verification': VER.get(st, st or 'UNKNOWN'), 'ratification': rat,
            'integration': 'ON MAIN' if on else 'MAILBOX ONLY', 'publication': pub}


def disposition(e):
    if str(e.get('kind', '')).split('+')[0] in ADMIN:
        return 'ARCHIVE'
    pat = re.compile(r'\b%s\b' % re.escape(e['id']))
    for x in L:
        if x is not e and pat.search((x.get('claim') or '') + ' ' + (x.get('note') or '')) and re.search(r'correct|supersed|replac|withdrawn', (x.get('claim') or '') + ' ' + (x.get('note') or ''), re.I):
            return 'SUPERSEDED?'
    return 'INTEGRATE'


items = {}
for cls, ids in C.items():
    for i in sorted(ids, key=lambda s: (int(re.match(r'\D*(\d+)', s.split('-')[1]).group(1)), s)):
        e = I[i]
        it = items.setdefault(i, {'id': i, 'by': e.get('by'), 'kind': e.get('kind'), 'ledger_status': e.get('status'), 'subject': (e.get('claim') or '')[:200],
                                  'evidence': e.get('evidence', ''), 'classes': [], 'fields': fields(e), 'worked': []})
        it['classes'].append(cls)
for i, it in items.items():
    if 'P4' in it['classes']:
        it['disposition_candidate'] = disposition(I[i])
commits = [{'commit': x['commit'], 'branch': x['branch'], 'date': x['date'], 'subject': x['subject'], 'files': x['files'], 'classes': ['P2'],
            'fields': {'acknowledgement': 'NOT ACKNOWLEDGED', 'verification': 'UNREAD', 'ratification': 'UNKNOWN', 'integration': 'UNKNOWN', 'publication': 'UNKNOWN'}, 'worked': []}
           for x in R['R1_unacknowledged']]
subj = collections.Counter(c['subject'] for c in commits)
for c in commits:
    c['same_subject_commits'] = subj[c['subject']]
out = {'_about': 'CB-912 reconciliation items (derived by reconciliation_programme.py; scheduled runs update fields and worked only)',
       'source_refs': R['refs'], 'ledger_items': [items[k] for k in sorted(items, key=lambda s: (int(re.match(r'\D*(\d+)', s.split('-')[1]).group(1)), s))], 'commits': commits}
json.dump(out, open(os.path.join(HERE, 'reconciliation_items.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

print('RECONCILIATION PROGRAMME (CB-912): sources main %(main)s, mailbox-2 %(mailbox-2)s' % R['refs'])
print('  class sizes: ' + ', '.join('%s %d' % (k, len(v)) for k, v in sorted(C.items())) + ', P2 %d commits (%d distinct subjects)' % (len(commits), len(subj)))
print('  distinct ledger items in P1, P3, P4, P5, P6: %d' % len(items))
print('  pairwise overlaps (ledger items):')
for a, b in itertools.combinations(sorted(C), 2):
    print('    %s & %s: %d' % (a, b, len(C[a] & C[b])))
print('  items by number of classes: %s' % dict(collections.Counter(len(it['classes']) for it in items.values())))
for f in ('acknowledgement', 'verification', 'ratification', 'integration', 'publication'):
    print('  %-16s %s' % (f, dict(collections.Counter(it['fields'][f] for it in items.values()))))
print('  P4 disposition candidates: %s' % dict(collections.Counter(it['disposition_candidate'] for it in items.values() if 'disposition_candidate' in it)))
print('  P6 by ratification field: %s' % dict(collections.Counter(items[i]['fields']['ratification'] for i in C['P6'])))
print('  P2 commits with a same-subject twin: %d' % sum(1 for c in commits if c['same_subject_commits'] > 1))
print('LIMITS: each field is a mechanical reading of the ledger and the file tree; every item is to be confirmed by reading its record before its fields are relied on.')
