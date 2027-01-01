#!/usr/bin/env python3
"""The website's paper register against the living register (CB-951).

    paper_registers_check.py SITE_DIR [LIVING_REGISTER.json]

Always: every paper marked for release has its file, its card and its served copy; no held paper is served; every hold
names its reason. With the living register (cobuilder/mailbox-2): every paper it marks for release is served or held, so
that the two never part silently, and a newer living version is listed. Neither register is ever copied over the other."""
import hashlib, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load = lambda p: json.load(open(p, encoding='utf-8'))
site = sys.argv[1]; reg = {p['id']: p for p in load(os.path.join(ROOT, 'records/papers/register.json'))['papers']}
held = load(os.path.join(ROOT, 'records/papers/held.json'))['held']
rows = {r['id']: r for r in load(os.path.join(site, 'api/papers.json'))['papers']}
bad = [i for i, p in reg.items() if p.get('public_release') is True and i not in rows]
bad += [i for i, r in rows.items() if hashlib.sha256(open(os.path.join(site, r['path']), 'rb').read()).hexdigest() != r['sha256']]
bad += [i for i, why in held.items() if i in reg or not why.strip() or os.path.exists(os.path.join(site, 'papers', i + '.md'))]
behind = []
if len(sys.argv) > 2:
    living = {p['id']: p for p in load(sys.argv[2])['papers']}
    bad += [i for i, p in living.items() if p.get('public_release') is True and i not in reg and i not in held]
    bad += [i for i in reg if i not in living]
    behind = ['%s %s < %s' % (i, reg[i]['version'], living[i]['version']) for i in reg if i in living and reg[i]['version'] != living[i]['version']]
print('PAPER REGISTERS: %s (%d served, %d held%s)' % ('FAIL ' + ', '.join(sorted(set(bad))) if bad else 'PASS', len(rows), len(held), '; editions that differ: ' + (', '.join(behind) or 'none') if len(sys.argv) > 2 else ''))
sys.exit(1 if bad else 0)
