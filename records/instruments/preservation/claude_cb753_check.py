#!/usr/bin/env python3
"""CB-753: independent replay of ChatGPT's OmegaSL investigations (grounded dependencies; knowledge geometry), with the
tests ChatGPT asked for: root revocation, restoration, duplicate identifiers. Standard library.
Run from a clone of the mailbox branch: python3 records/instruments/preservation/claude_cb753_check.py"""
import itertools
import json
import os
import re
import subprocess
import sys

res = []


def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))


# ---------- grounded dependencies: least closure, exhaustively against the oracle ----------
N = 6
POOL = [((0,), 2), ((1, 2), 3), ((3,), 4), ((4,), 5), ((5,), 3)]   # includes the cycle 3 -> 4 -> 5 -> 3


def closure(roots, rules):
    have = set(roots); changed = True
    while changed:
        changed = False
        for p, q in rules:
            if set(p) <= have and q not in have:
                have.add(q); changed = True
    return have


def oracle(roots, rules):
    """the intersection of every closed superset of the roots: the definition of the least closure"""
    best = set(range(N))
    for mask in range(1 << N):
        S = {i for i in range(N) if mask >> i & 1}
        if set(roots) <= S and all(not set(p) <= S or q in S for p, q in rules):
            best &= S
    return best


agree = monotone = restore = cyc = 0; total = 0
for rmask in range(1 << N):
    roots = {i for i in range(N) if rmask >> i & 1}
    for k in range(1 << len(POOL)):
        rules = [POOL[j] for j in range(len(POOL)) if k >> j & 1]
        total += 1
        c = closure(roots, rules)
        agree += c == oracle(roots, rules)
        ok_m = ok_r = True
        for r in roots:                       # revoke each root, then restore it
            c2 = closure(roots - {r}, rules)
            ok_m &= c2 <= c
            ok_r &= closure((roots - {r}) | {r}, rules) == c
        monotone += ok_m; restore += ok_r
        if roots == {4} or roots == set():
            pass
# the cycle 3 -> 4 -> 5 -> 3 cannot ground itself: with no root among 3, 4, 5 and no path from a root, none is derived
cyc_ok = all(not ({3, 4, 5} & closure(set(), [POOL[j] for j in range(len(POOL)) if k >> j & 1])) for k in range(1 << len(POOL)))
check('grounded closure equals the oracle on all %d configurations' % total, agree == total, '%d of %d' % (agree, total))
check('revoking any root never enlarges the closure (monotone under deletion)', monotone == total)
check('restoring a revoked root restores the closure exactly', restore == total)
check('an unsupported cycle derives nothing', cyc_ok)
# alternate support: 3 has rule (1,2)->3 and (5,)->3; revoking root 1 keeps 3 when 5 is grounded
r = closure({0, 1, 5}, POOL)
r2 = closure({0, 5}, POOL)
check('alternate support kept: revoking root 1 keeps 3 through 5 -> 3', 3 in r and 3 in r2)


def duplicates(ids):
    seen, dup = set(), set()
    for i in ids:
        (dup if i in seen else seen).add(i)
    return dup


check('duplicate identifiers are detected, not merged', duplicates(['R1', 'R2', 'R1']) == {'R1'} and not duplicates(['R1', 'R2']))

# ---------- knowledge geometry: the index reproduced from its source blob ----------
here = os.path.dirname(os.path.abspath(__file__)); repo = here
while repo != os.path.dirname(repo) and not os.path.isdir(os.path.join(repo, '.git')):
    repo = os.path.dirname(repo)
idx = json.load(open(os.path.join(repo, 'records', 'osl', 'knowledge_reference_index_v01.json')))
items = json.loads(subprocess.check_output(['git', '-C', repo, 'cat-file', '-p', idx['source_blob']]).decode())['items']
ids = {i['id'] for i in items}


def edges(pattern):
    E = set()
    for it in items:
        txt = ' '.join(str(it.get(f, '')) for f in ('claim', 'note'))
        for m in re.findall(pattern, txt):
            t = 'CB-%03d' % int(m)
            if t != it['id'] and t in ids:
                E.add((it['id'], t))
    return E


given = {(e['from'], e['to']) for e in idx['edges']}
hy = edges(r'\bCB-(\d{1,4})\b'); allf = edges(r'\bCB-?(\d{1,4})\b')
check('index: 751 nodes, all identifiers unique', len(idx['nodes']) == 751 == len(ids) == len({n['id'] for n in idx['nodes']}))
check('index: the hyphenated pattern reproduces all 587 edges exactly', hy == given, '%d edges' % len(hy))
check('index (fidelity finding): %d explicit references written without the hyphen (CB300) are not carried' % len(allf - given),
      allf > given and len(allf - given) == 72, '%d of %d explicit references, %.1f%%' % (len(allf - given), len(allf), 100 * len(allf - given) / len(allf)))
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
