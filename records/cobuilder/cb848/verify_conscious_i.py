#!/usr/bin/env python3
"""CB-848: recompute ChatGPT OmegaCONSCIOUS I (P0108 v1.16 §10.6, 3e054ca4).
C1 controlled clock x' = A x + e2 u, target g' = A g, error z = x - g = (a, b): u0 = -a - b, u1 = -b synchronize in two steps, for all errors
   mod 3, 9, 27, 81 (9 + 81 + 729 + 6561 = 7380); one step suffices iff b = 0; with u = 0 no nonzero error ever vanishes.
C2 ChatGPT's R59 numbers: X uniform over 81 states, Y = (2, 5), m = 9: I(t = 2), I(t = 24) and max over t <= 24 for e = 0, 3, 1 (common e b d)
   and the pair kick +(b - d)^4."""
import math, sys, itertools
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
ok = True; n = 0
for m in (3, 9, 27, 81):
    for a, b in itertools.product(range(m), repeat=2):
        n += 1
        z = (a, b); u = [(-a - b) % m, (-b) % m]
        for k in range(2): z = (z[1], (z[0] + z[1] + u[k]) % m)
        ok &= z == (0, 0)
        one = any(((b) % m, (a + b + uu) % m) == (0, 0) for uu in range(m))
        ok &= one == (b % m == 0)
check('C1 two-step synchronization for all %d errors; one step iff b = 0' % n, ok and n == 7380)
def step(x, kind, m):
    a, b, c, d = x
    h1 = {'0': 0, 'w': 3 * b * d, 'u': b * d, 'p': (b - d) ** 4}[kind]; h2 = -h1 if kind == 'p' else h1
    return (b, (a + b + h1) % m, d, (c + d + h2) % m)
def H(cnt, N): return -sum(v / N * math.log2(v / N) for v in cnt.values())
m = 9; res = {}
for kind in '0wup':
    pts = [(a, b, 2, 5) for a in range(m) for b in range(m)]; Is = []
    for t in range(25):
        Is.append(H(Counter(p[:2] for p in pts), 81) + H(Counter(p[2:] for p in pts), 81) - math.log2(81)); pts = [step(p, kind, m) for p in pts]
    res[kind] = (round(Is[2], 6), round(Is[24], 6), round(max(Is), 6))
ref = {'0': (0, 0, 0), 'w': (3.169925, 0, 3.169925), 'u': (4.930994, 3.630937, 4.958953), 'p': (3.25525, 3.051184, 5.635422)}
check('C2 R59 numbers from the start Y = (2, 5) as reported: %s' % res, all(abs(res[k][i] - ref[k][i]) < 1e-6 for k in ref for i in range(3)))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
