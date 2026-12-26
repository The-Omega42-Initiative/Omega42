"""CB-905, Phase II: the inventory of the research held on cobuilder/mailbox-2 and not on main, with a first-pass destination.
Usage: python3 records/cobuilder/cb905/integration_inventory.py MAIN_REF MAILBOX_REF [PHASE_I_PATHS,...] > records/cobuilder/cb905/integration_inventory.txt
It writes records/cobuilder/cb905/integration_inventory.json: one entry per path that differs between the two refs.

Destinations (the Originator's classification of 26 December 2026; every item is preserved, the class sets placement and status):
  CORE       foundational mathematics proposed for the Core Specification
  PENTOME    operational improvements (instruments, tools, kernels) proposed for PenTOME
  COMPANION  supporting mathematical knowledge
  LIBRARY    research papers, proofs and computational evidence for the public research library
  ARCHIVE    historical exchange records, superseded findings, corrections and negative results
  QUALIFY    unresolved or unverified investigations, and infrastructure that needs review before release
  CONFLICT   a path changed on both sides (Phase III register)
  PHASE-I    carried by the Rev.452 release pull request (Phase I)

The class here is a FIRST PASS computed from the path and the research ledger (records/cobuilder/ledger.json). It is a
proposal: each class is confirmed or changed in the Phase II review, item by item, by the Co-Builder who verifies it.
"""
import json, os, re, subprocess, sys
from collections import Counter, defaultdict
main_ref, mb_ref = sys.argv[1], sys.argv[2]
git = lambda *a: subprocess.run(['git'] + list(a), capture_output=True, text=True).stdout
base = git('merge-base', main_ref, mb_ref).strip()
ns = [l.split('\t') for l in git('diff', '--name-status', '-M', main_ref, mb_ref).splitlines() if l]
main_changed = set(git('diff', '--name-only', base, main_ref).split())
mb_changed = set(git('diff', '--name-only', base, mb_ref).split())
ledger = json.loads(git('show', '%s:records/cobuilder/ledger.json' % mb_ref))['items']
by_path = defaultdict(list)
for e in ledger:
    for ev in re.split(r'[;,]\s*', e.get('evidence', '') or ''):
        ev = ev.strip().rstrip('/')
        if ev: by_path[ev].append(e)
def ledger_of(p):
    hits = []
    for k, v in by_path.items():
        if p == k or p.startswith(k + '/'): hits += v
    return hits
RANK = {'RATIFIED': 5, 'INTEGRATED': 4, 'VERIFIED': 3, 'RECOMPUTED': 3, 'AGREED': 3, 'DONE': 2, 'MEASURED': 2, 'CORRECTED': 1, 'PROPOSED': 0, 'IN PROGRESS': 0}
def best_status(es):
    st = [e.get('status', '') for e in es]
    if not st: return ''
    return max(st, key=lambda s: max([RANK.get(w, -1) for w in RANK if s.startswith(w)] or [-1]))
PHASE1 = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else set()
out = []
for row in ns:
    code = row[0]; p = row[-1]
    if code == 'D': continue   # a file on main only: not part of the mailbox research
    es = ledger_of(p); st = best_status(es)
    both = p in main_changed and p in mb_changed and code.startswith('M')
    if both: cls, basis = 'CONFLICT', ('changed on both sides since %s' % base[:8]) + ('; its Rev.452 part is ported in Phase I' if p in PHASE1 else '')
    elif p in PHASE1: cls, basis = 'PHASE-I', 'ported in the Rev.452 release (Phase I)'
    elif False: cls, basis = 'CONFLICT', 'changed on both sides since %s' % base[:8]
    elif p == 'records/papers/drafts/OMEGA42-P0108.md': cls, basis = 'LIBRARY', 'the living unification master (priority 1 of Phase V)'
    elif re.match(r'records/findings/PROVISIONAL-', p): cls, basis = 'QUALIFY', 'a provisional finding; ledger status %s' % (st or 'none')
    elif p.startswith('site/'): cls, basis = 'QUALIFY', 'a website change on the research branch: main\'s website is kept unless an improvement is separately justified'
    elif p.startswith('.github/workflows/'): cls, basis = 'QUALIFY', 'a CI workflow: reviewed before it runs on main'
    elif re.match(r'records/findings/F-\d+', p):
        cls, basis = ('CORE' if st.startswith('RATIFIED') else 'COMPANION' if RANK.get(st.split()[0] if st else '', -1) >= 3 else 'QUALIFY'), 'a registered finding; ledger status %s' % (st or 'none')
    elif p.startswith(('records/instrument_library/', 'records/instruments/', 'records/osl/', 'tools/', 'scripts/')) or p.endswith('.py') and p.startswith('records/omegaweb/'):
        cls, basis = ('PENTOME' if RANK.get(st.split()[0] if st else '', -1) >= 3 else 'QUALIFY'), 'an instrument or tool; ledger status %s' % (st or 'none')
    elif re.match(r'records/cobuilder/cb\d+/', p) or re.match(r'records/cobuilder/[a-z-]+-cb\d+/', p):
        cls, basis = 'LIBRARY', 'computational receipt of a Co-Builder record; ledger status %s' % (st or 'none')
    elif p.startswith('records/papers/'): cls, basis = 'LIBRARY', 'a research paper or its supporting files'
    elif p.startswith('records/frontier/'): cls, basis = ('LIBRARY' if RANK.get(st.split()[0] if st else '', -1) >= 2 else 'QUALIFY'), 'frontier research; ledger status %s' % (st or 'none')
    elif re.match(r'records/cobuilder/20\d\d-', p):
        neg = re.search(r'correction|negative|refut|withdraw|retract|superseded|erratum', p, re.I)
        cls, basis = 'ARCHIVE', ('an exchange record (correction or negative result)' if neg or st.startswith('CORRECTED') else 'an exchange record') + '; ledger status %s' % (st or 'none')
    else: cls, basis = 'ARCHIVE', 'other research-branch file; placement reviewed in Phase II'
    out.append({'path': p, 'change': code, 'class': cls, 'basis': basis, 'ledger': sorted({e['id'] for e in es})[:6], 'ledger_status': st})
json.dump({'main': git('rev-parse', main_ref).strip(), 'mailbox': git('rev-parse', mb_ref).strip(), 'merge_base': base, 'entries': out},
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'integration_inventory.json'), 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
c = Counter(e['class'] for e in out)
print('RESEARCH INVENTORY (Phase II, first pass): main %s, mailbox-2 %s, merge base %s' % (git('rev-parse', '--short=8', main_ref).strip(), git('rev-parse', '--short=8', mb_ref).strip(), base[:8]))
print('paths differing (mailbox side): %d | by change: %s' % (len(out), dict(Counter(e['change'][0] for e in out))))
for k in ('CORE', 'PENTOME', 'COMPANION', 'LIBRARY', 'ARCHIVE', 'QUALIFY', 'CONFLICT', 'PHASE-I'): print('  %-9s %5d' % (k, c.get(k, 0)))
print('by top area and class:')
area = Counter((('/'.join(e['path'].split('/')[:2])), e['class']) for e in out)
for (a, k), n in sorted(area.items(), key=lambda kv: -kv[1])[:30]: print('  %-40s %-9s %5d' % (a, k, n))
