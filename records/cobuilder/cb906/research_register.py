"""CB-906, Phase VI: the research register with five separate status fields (the Originator's refinement, 26 December 2026).
Usage: python3 records/cobuilder/cb906/research_register.py MAIN_REF MAILBOX_REF TODAY > records/cobuilder/cb906/research_register.txt
Writes records/cobuilder/cb906/research_register.json (prototype; derived, never edited by hand).

Every ledger entry (records/cobuilder/ledger.json) is a registered discovery, verified or not. For each the register keeps:
  math_status          the evidential type stated in the record: D, X, C, P, I, E or A, read from the record's typed
                       statements; UNTYPED where the record states none (to be typed by its author)
  verification_status  UNVERIFIED (proposed), VERIFIED (replayed by the other Co-Builder, recomputed or agreed), CORRECTED,
                       or DONE (an administrative step)
  integration_status   REGISTERED (an inventory destination exists), INTEGRATED (its evidence is on main), or UNCLASSIFIED
  publication_status   PUBLISHED (its evidence file is on main) or UNPUBLISHED
  ratification_status  RATIFIED (by the Originator) or NOT RATIFIED; publication never implies ratification
Thresholds (approved): a record older than 14 days without a destination is flagged CLASSIFY; a REGISTERED record older than
30 days and not integrated is flagged ESCALATE. No threshold changes a mathematical or verification status.
"""
import json, re, subprocess, sys, datetime, os
main_ref, mb_ref, today = sys.argv[1], sys.argv[2], datetime.date.fromisoformat(sys.argv[3])
git = lambda *a: subprocess.run(['git'] + list(a), capture_output=True, text=True).stdout
ledger = json.loads(git('show', '%s:records/cobuilder/ledger.json' % mb_ref))['items']
on_main = set(git('ls-tree', '-r', '--name-only', main_ref).split('\n'))
on_mb = set(git('ls-tree', '-r', '--name-only', mb_ref).split('\n'))
inv_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cb905', 'integration_inventory.json')
inv = {e['path']: e['class'] for e in json.load(open(inv_p, encoding='utf-8'))['entries']}
VER = {'VERIFIED': 'VERIFIED', 'RECOMPUTED': 'VERIFIED', 'AGREED': 'VERIFIED', 'CORRECTED': 'CORRECTED', 'DONE': 'DONE', 'INTEGRATED': 'VERIFIED', 'RATIFIED': 'VERIFIED', 'MEASURED': 'VERIFIED'}
TYPES = re.compile(r'\((?:[DXCPIEA](?:, ?[DXCPIEA])*)\)')
rows = []
for e in ledger:
    ev = [x.strip().rstrip('/') for x in re.split(r'[;,]\s*', e.get('evidence', '') or '') if x.strip()]
    rec = next((x for x in ev if x.endswith('.md')), ev[0] if ev else '')
    m = re.search(r'(20\d\d-\d\d-\d\d)', rec); date = datetime.date.fromisoformat(m.group(1)) if m else None
    st = (e.get('status') or '').upper()
    ver = next((v for k, v in VER.items() if st.startswith(k)), 'UNVERIFIED')
    body = e.get('claim', '') + ' ' + (git('show', '%s:%s' % (mb_ref, rec)) if rec.endswith('.md') and rec in on_mb else '')
    types = sorted(set(re.findall(r'[DXCPIEA]', ' '.join(TYPES.findall(body)))))
    pub = 'PUBLISHED' if rec and rec in on_main else 'UNPUBLISHED'
    cls = inv.get(rec, 'ON MAIN' if pub == 'PUBLISHED' else '')
    integ = 'INTEGRATED' if pub == 'PUBLISHED' else ('REGISTERED' if cls else 'UNCLASSIFIED')
    age = (today - date).days if date else None
    flag = ''
    if integ == 'UNCLASSIFIED' and age is not None and age > 14: flag = 'CLASSIFY'
    if integ == 'REGISTERED' and age is not None and age > 30: flag = 'ESCALATE'
    rows.append({'id': e['id'], 'by': e.get('by'), 'kind': e.get('kind'), 'record': rec, 'date': str(date) if date else None,
                 'math_status': ','.join(types) if types else 'UNTYPED', 'verification_status': ver, 'integration_status': integ,
                 'destination': cls or None, 'publication_status': pub, 'ratification_status': 'RATIFIED' if st.startswith('RATIFIED') else 'NOT RATIFIED', 'flag': flag or None})
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'research_register.json')
json.dump({'main': git('rev-parse', main_ref).strip(), 'mailbox': git('rev-parse', mb_ref).strip(), 'today': str(today), 'entries': rows}, open(out, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
from collections import Counter
print('RESEARCH REGISTER (Phase VI prototype): %d registered entries; main %s, mailbox-2 %s, %s' % (len(rows), git('rev-parse', '--short=8', main_ref).strip(), git('rev-parse', '--short=8', mb_ref).strip(), today))
for f in ('math_status', 'verification_status', 'integration_status', 'publication_status', 'ratification_status', 'flag'):
    c = Counter(r[f] if f != 'math_status' else ('TYPED' if r[f] != 'UNTYPED' else 'UNTYPED') for r in rows)
    print('  %-20s %s' % (f, dict(c.most_common())))
print('  oldest unclassified: %s' % [r['id'] for r in sorted((r for r in rows if r['flag'] == 'CLASSIFY'), key=lambda r: r['date'])[:8]])
