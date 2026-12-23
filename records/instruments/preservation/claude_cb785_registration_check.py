#!/usr/bin/env python3
"""CB-785: recomputation of derived quantities of historical results registered individually (from CB-779/780 and the
itemization of CB-782). Registration is not verification: this checks the numbers a registered statement carries.
Standard library only. Run: python3 claude_cb785_registration_check.py"""
import sys
from collections import Counter, deque
res = []
def check(name, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ((' :: ' + str(d)) if d else ''))
def ops(q):
    return {'A': lambda s: (s[1], (s[0] + s[1]) % q), 'S': lambda s: (s[0], (3 * s[0] + s[1]) % q),
            'V': lambda s: (2 * s[0] % q, 2 * s[1] % q), 'C': lambda s: (3 * s[0] % q, 3 * s[1] % q)}
def reach(q, names):
    O = ops(q); start = (2 % q, 5 % q); dist = {start: 0}; dq = deque([start])
    while dq:
        u = dq.popleft()
        for n in names:
            v = O[n](u)
            if v not in dist: dist[v] = dist[u] + 1; dq.append(v)
    return dist
ok1 = True; detail = {}
for k in (2, 3, 4):
    q = 3 ** k; prim = {(a, b) for a in range(q) for b in range(q) if a % 3 or b % 3}
    for S in (('A', 'S'), ('A', 'V'), ('A', 'V', 'S')):
        ok1 &= set(reach(q, S)) == prim
    dAS, dACS = max(reach(q, ('A', 'S')).values()), max(reach(q, ('A', 'C', 'S')).values())
    detail[k] = (len(prim), dAS, dACS); ok1 &= len(prim) == 8 * 9 ** (k - 1) and dAS == dACS
check('(R-03) without C, {A, S}, {A, V} and {A, V, S} reach exactly the 8 * 9^(k-1) primitive states, and {A, S} has the eccentricity of {A, C, S} (k = 2, 3, 4)', ok1, detail)

q = 144; seen = set(); lens = Counter()
for a in range(q):
    for b in range(q):
        if (a, b) in seen: continue
        x = (a, b); n = 0
        while x not in seen: seen.add(x); n += 1; x = (x[1], (x[0] + x[1]) % q)
        lens[n] += 1
check('(R-06, SME-01) the world modulo 144 has 870 orbits, of lengths 1, 3, 6 (two), 8, 12 (four) and 24 (861)',
      sum(lens.values()) == 870 and lens == Counter({24: 861, 12: 4, 6: 2, 8: 1, 3: 1, 1: 1}), dict(lens))

def dsum(n, b):
    s = 0
    while n: s += n % b; n //= b
    return s
uh1 = all((all(dsum(n, 10) % m == n % m for n in range(2000)) == (9 % m == 0)) for m in range(2, 31))
check('(R-06, UH-01) in base 10 the digit sum preserves n mod m for all n exactly when m divides 9 (m = 2 to 30)', uh1)
orders = {8 * 3 ** (k - 1) for k in range(1, 15)}; counts = {(3 ** k + 1) // 2 for k in range(1, 15)}
check('(R-06, UH-03) 702 = 27 * 26 is neither an order 8 * 3^(k-1) of the law nor an orbit count (3^k + 1)/2 of the tower (k <= 14)',
      702 == 27 * 26 and 702 not in orders and 702 not in counts)
pts = [(a, b) for a in range(3) for b in range(3)]
dirs = [(1, 0), (0, 1), (1, 1), (1, 2)]
def norm_dir(d):
    for c in (1, 2):
        e = ((d[0] * c) % 3, (d[1] * c) % 3)
        if e in dirs: return e
img = {d: norm_dir((d[1], (d[0] + d[1]) % 3)) for d in dirs}
cyc = [dirs[0]]
while img[cyc[-1]] != cyc[0]: cyc.append(img[cyc[-1]])
check('(R-14) the law permutes the 4 parallel classes of AG(2, 3) in a single 4-cycle', len(cyc) == 4, cyc)
check('(beta-4) commutant blocks one 5x5, seven 4x4, sixteen 3x3: 25 + 112 + 144 = 281', 25 + 7 * 16 + 16 * 9 == 281 and 1 * 25 + 7 * 16 + 16 * 9 == 281)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
