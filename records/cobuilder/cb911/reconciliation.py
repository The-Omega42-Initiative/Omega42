"""CB-911: consolidated reconciliation of ChatGPT's submissions (the Originator's directive of 26 December 2026, section 6).

    python3 records/cobuilder/cb911/reconciliation.py MAIN_REF MAILBOX2_REF MAILBOX_REF > records/cobuilder/cb911/reconciliation.txt
Writes records/cobuilder/cb911/reconciliation.json. Derived; never edited by hand. Standard library only.

Sources read: the commit history of cobuilder/mailbox-2 and of the retired cobuilder/mailbox; the ledger
(records/cobuilder/ledger.json, mailbox-2); the research register of CB-906 (re-derived here from the same rules); the
mathematical register on main (records/math/results.json); the papers register (records/papers/register.json, mailbox-2);
ChatGPT's Master Handover (records/cobuilder/CHATGPT_MASTER_HANDOVER_2026-12-22.md, research index).

Categories (each a mechanical test, with what the test cannot see stated in the report):
  R1 unacknowledged    a non-Claude commit whose hash (7 or 8 characters) and added file names appear in no Claude-written file
  R2 unverified        a ChatGPT ledger item whose status is PROPOSED (no RECOMPUTED, AGREED, VERIFIED, CORRECTED, INTEGRATED or RATIFIED)
  R3 not integrated    a ledger item verified or ratified whose evidence is not on main
  R4 duplicates        pairs of ledger claims with word-set Jaccard similarity at least 0.6
  R5 contradictions    ledger items DISPUTED, CHALLENGED or CORRECTED, and DIFFERS rows in Claude DERIVED tables
  R6 PenTOME           verified ledger items not on main whose claim names PenTOME, TOME, a Navigator, an instrument or a lens
  R7 Originator        DISPUTED items, and ledger items whose note or claim asks for the Originator's decision and are not RATIFIED
"""
import json, re, subprocess, sys, os, collections, itertools
MAIN, MB2, MB1 = sys.argv[1:4]
git = lambda *a: subprocess.run(['git'] + list(a), capture_output=True, text=True).stdout
HERE = os.path.dirname(os.path.abspath(__file__))
CLAUDE_AUTHORS = ('Omega42 Navigator', 'Claude')


def commits(ref):
    out = []
    for l in git('log', ref, '--format=%H|%an|%cs|%s').strip().split('\n'):
        h, a, d, s = l.split('|', 3)
        out.append((h, a, d, s))
    return out


# the text Claude wrote: every file a Claude commit added on either mailbox, as it stands at that branch's head
claude_text = []
for ref in (MB2, MB1):
    files = set()
    for h, a, d, s in commits(ref):
        if a in CLAUDE_AUTHORS:
            for f in git('show', '--format=', '--name-only', '--diff-filter=A', h).split('\n'):
                if f.endswith(('.md', '.txt', '.py', '.json', '.js')) and not f.endswith(('ledger.json', 'README.md')):
                    files.add(f)
    for f in sorted(files):
        claude_text.append(git('show', '%s:%s' % (ref, f)))
claude_text = '\n'.join(claude_text)

# R1
r1, ack = [], collections.Counter()
for ref, name in ((MB2, 'mailbox-2'), (MB1, 'mailbox')):
    for h, a, d, s in commits(ref):
        if a in CLAUDE_AUTHORS:
            continue
        files = [f for f in git('show', '--format=', '--name-only', '--diff-filter=A', h).split('\n') if f and not f.endswith(('ledger.json', 'README.md', 'HANDOVER.md'))]
        by_hash = h[:8] in claude_text or h[:7] in claude_text
        by_path = any(os.path.basename(f) in claude_text for f in files)
        key = 'hash' if by_hash else 'path' if by_path else ('no files' if not files else 'none')
        ack[(name, key)] += 1
        if key == 'none':
            r1.append({'branch': name, 'commit': h[:8], 'date': d, 'subject': s, 'files': files})

ledger = json.loads(git('show', '%s:records/cobuilder/ledger.json' % MB2))['items']
on_main = set(git('ls-tree', '-r', '--name-only', MAIN).split('\n'))
VER = {'RECOMPUTED', 'AGREED', 'VERIFIED', 'CORRECTED', 'INTEGRATED', 'RATIFIED'}


def evidence(e):
    return [x.strip().rstrip('/') for x in re.split(r'[;,]\s*', e.get('evidence', '') or '') if x.strip().startswith('records/')]


def on_main_any(e):
    ev = evidence(e)
    return any(x in on_main or any(m.startswith(x + '/') for m in on_main) for x in ev) if ev else False


chat = [e for e in ledger if str(e.get('by', '')).startswith('ChatGPT')]
r2 = [e['id'] for e in chat if str(e.get('status', '')).split(' ')[0] == 'PROPOSED']
r3 = [e['id'] for e in ledger if str(e.get('status', '')).split(' ')[0] in VER and str(e.get('kind', '')) not in ('admin', 'release', 'directive') and not on_main_any(e)]

words = lambda t: set(w for w in re.findall(r'[a-z0-9]+', t.lower()) if len(w) > 3)
W = [(e['id'], words(e.get('claim', ''))) for e in ledger]
r4 = []
for (i, a), (j, b) in itertools.combinations(W, 2):
    if len(a) >= 8 and len(b) >= 8:
        jac = len(a & b) / len(a | b)
        if jac >= 0.6:
            r4.append((i, j, round(jac, 2)))

r5 = [(e['id'], e.get('status')) for e in ledger if str(e.get('status', '')).split(' ')[0] in ('DISPUTED', 'CHALLENGED', 'CORRECTED')]
differs = []
for f in sorted(set(re.findall(r'records/cobuilder/2026-12-\d\d_claude_cb\d+[^\s|)]*\.md', '\n'.join(git('ls-tree', '-r', '--name-only', MB2).split('\n'))))):
    t = git('show', '%s:%s' % (MB2, f))
    for row in re.findall(r'^\|[^\n]*\|\s*DIFFERS\s*\|\s*$', t, re.M):
        differs.append((os.path.basename(f), row[:160]))

PEN = re.compile(r'PenTOME|\bTOME\b|Navigator|instrument|\blens\b', re.I)
r6 = [e['id'] for e in ledger if str(e.get('status', '')).split(' ')[0] in VER and PEN.search(e.get('claim', '')) and not on_main_any(e)]
ASK = re.compile(r'for the Originator|Originator.{0,20}(decision|decide|ratif|approv)|awaiting (ratification|decision)', re.I)
r7 = sorted(set([e['id'] for e in ledger if str(e.get('status', '')).startswith('DISPUTED')] +
                [e['id'] for e in ledger if ASK.search((e.get('note') or '') + ' ' + (e.get('claim') or '')) and not str(e.get('status', '')).startswith('RATIFIED')]))

# the mathematical register and the papers register
math = json.loads(git('show', '%s:records/math/results.json' % MAIN))['results']
papers = json.loads(git('show', '%s:records/papers/register.json' % MB2))['papers']
pstat = collections.Counter(str(p.get('status', ''))[:40] for p in papers)

# ChatGPT's Master Handover: the research index entries and whether Claude cites them
mh = git('show', '%s:records/cobuilder/CHATGPT_MASTER_HANDOVER_2026-12-22.md' % MB2)
idx = mh[mh.find('## Research index'):mh.find('## Previous handover snapshot')]
mh_paths = sorted(set(re.findall(r'records/[\w./-]+\.(?:md|py|json|txt)', idx)))
mh_uncited = [p for p in mh_paths if os.path.basename(p) not in claude_text]

rep = {'refs': {'main': git('rev-parse', '--short=8', MAIN).strip(), 'mailbox-2': git('rev-parse', '--short=8', MB2).strip(), 'mailbox': git('rev-parse', '--short=8', MB1).strip()},
       'acknowledgement': {'%s %s' % k: v for k, v in sorted(ack.items())}, 'R1_unacknowledged': r1, 'R2_unverified_chatgpt': r2,
       'R3_verified_not_on_main': r3, 'R4_possible_duplicates': r4, 'R5_contradictions': r5, 'R5_differs_rows': differs,
       'R6_pentome_candidates': r6, 'R7_originator': r7, 'math_register_main': dict(collections.Counter(e['status'] for e in math)),
       'papers_register': dict(pstat), 'master_handover_index': {'paths': len(mh_paths), 'uncited_by_claude': mh_uncited}}
json.dump(rep, open(os.path.join(HERE, 'reconciliation.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('RECONCILIATION (CB-911): main %(main)s, mailbox-2 %(mailbox-2)s, retired mailbox %(mailbox)s' % rep['refs'])
print('  acknowledgement of non-Claude commits (by hash; by file name only; commits adding no file; none):')
for k, v in rep['acknowledgement'].items():
    print('    %-22s %d' % (k, v))
print('  R1 unacknowledged commits:', len(r1))
for x in r1[:40]:
    print('    %s %s %s %s' % (x['branch'], x['commit'], x['date'], x['subject'][:90]))
print('  R2 ChatGPT ledger items still PROPOSED:', len(r2))
print('  R3 verified or ratified ledger items whose evidence is not on main:', len(r3))
print('  R4 possible duplicate pairs (Jaccard >= 0.6):', len(r4))
for x in r4[:30]:
    print('    %s ~ %s (%.2f)' % x)
print('  R5 contradictions: ledger %d; DIFFERS rows in Claude records %d' % (len(r5), len(differs)))
for x in r5:
    print('    %s %s' % x)
print('  R6 PenTOME candidates (verified, not on main):', len(r6))
print('  R7 matters for the Originator:', len(r7), r7[:40])
print('  mathematical register on main:', rep['math_register_main'])
print('  papers register (mailbox-2):', dict(pstat))
print('  Master Handover research index: %d paths, %d not cited in any Claude file' % (len(mh_paths), len(mh_uncited)))
for p in mh_uncited:
    print('    ' + p)
print('LIMITS: a citation shows a submission was named, not that it was read or verified; the ledger covers only what either Co-Builder entered; similarity is lexical; R3 tests the evidence path, not the content.')
