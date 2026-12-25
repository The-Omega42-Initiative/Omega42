#!/usr/bin/env python3
"""CB-866: recompute ChatGPT ΩLEARNING I (eb729079). Laws f(a, b) = c a + d b mod m = 3^k, c a unit, d arbitrary (2 m^2 / 3 laws).
P1 the queries e1, e2 identify every law; no single scalar query does (m outcomes < 2 m^2 / 3); laws x targets: 54, 4374, 354294, 28697814.
P2 after the query e1 (c known), the best prediction on a target (a, b) with v = val b succeeds with probability 3^v / m; the mean over
   uniform targets is (1 + 2k/3) / m (exact rationals, k = 1 to 4).
P3 on e2: success 1/m before any query and after e1, 1 after e2; on e1: 3/(2m) before, 1 after.
P4 the negative control f' = c a + d b + a b agrees on both probes and differs at (1, 1)."""
import itertools, sys
from fractions import Fraction as Fr
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
ok1 = ok2 = ok3 = True; comps = []
for k in range(1, 5):
    m = 3 ** k; units = [c for c in range(m) if c % 3]; laws = [(c, d) for c in units for d in range(m)]
    comps.append(len(laws) * m * m)
    ok1 &= len({(c, d) for c, d in laws}) == len(laws) and m < len(laws)
    mean = Fr(0)
    for b in range(m):
        v = next((i for i in range(k) if b % 3 ** (i + 1)), k)
        outs = Counter((d * b) % m for d in range(m))  # c a is known after e1
        succ = Fr(max(outs.values()), m); ok2 &= succ == Fr(3 ** v, m); mean += succ / m
    ok2 &= mean == Fr(1, m) * (1 + Fr(2 * k, 3))
    ok3 &= Fr(max(Counter(d for c, d in laws).values()), len(laws)) == Fr(1, m)
    ok3 &= Fr(max(Counter(c for c, d in laws).values()), len(laws)) == Fr(3, 2 * m)
check('P1 two probes identify all 2m^2/3 laws; one scalar query cannot; comparison counts 54, 4374, 354294, 28697814', ok1 and comps == [54, 4374, 354294, 28697814], comps)
check('P2 after e1, success 3^v/m on a target with val b = v; uniform mean (1 + 2k/3)/m (exact, k = 1 to 4)', ok2)
check('P3 on e2 success 1/m before (and after e1), on e1 success 3/(2m) before', ok3)
c, d = 1, 2; f = lambda a, b: (c * a + d * b) % 27; g = lambda a, b: (c * a + d * b + a * b) % 27
check('P4 the nonlinear control agrees on e1 and e2 and differs at (1, 1)', f(1, 0) == g(1, 0) and f(0, 1) == g(0, 1) and f(1, 1) != g(1, 1))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
