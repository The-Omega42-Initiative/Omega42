#!/usr/bin/env python3
"""CB-846: recompute ChatGPT OmegaVORTEX VII (P0108 §6.11, 0adec5c8): exchange-symmetric pair force h = s^3 (V = s^4/4),
relative map R(u, v) = (v, u + v + 2v^3): censuses mod 3..243; linear control h = s mod 9; three fixed points at every depth;
no prime other than 2, 3 in any period (k <= 5); the five-class counts of the asymmetric F (1, 4, 13, 40, 121); quantum centered difference."""
import numpy as np, sys, sympy as sp
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def cyc(m, g):
    idx = np.arange(m * m, dtype=np.int64); u, v = idx // m, idx % m; img = v * m + (u + v + g(v, m)) % m
    seen = np.zeros(m * m, bool); cen = Counter()
    for s0 in range(m * m):
        if seen[s0]: continue
        x, l = s0, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        cen[l] += 1
    return dict(sorted(cen.items()))
ref = {3: {1: 3, 2: 3}, 9: {1: 3, 2: 3, 8: 9}, 27: {1: 3, 2: 3, 8: 45, 24: 15}, 81: {1: 3, 2: 3, 8: 45, 24: 123, 72: 45}, 243: {1: 3, 2: 3, 8: 369, 24: 15, 72: 369, 216: 135}}
R3 = lambda v, m: (2 * v ** 3) % m
cens = {m: cyc(m, R3) for m in ref}
check('VII-1 relative censuses of h = s^3 mod 3, 9, 27, 81, 243 as reported', all(cens[m] == ref[m] for m in ref))
check('VII-2 linear control h = s mod 9: {1:3, 2:3, 3:2, 6:11}', cyc(9, lambda v, m: (2 * v) % m) == {1: 3, 2: 3, 3: 2, 6: 11})
fx = all(cens[m][1] == 3 for m in ref)
pr = all(all(all(p in (2, 3) for p in sp.factorint(L)) for L in cens[m]) for m in ref)
check('VII-3 three fixed points at every depth; every period has only the prime factors 2 and 3 (exchange-symmetric force, no 5)', fx and pr)
F = lambda v, m: (2 * v ** 4) % m
counts = []
for k in range(2, 7):
    m = 3 ** k; c = cyc(m, F); t = 3 ** (k - 1)
    counts.append((c.get(5 * t, 0), c.get(10 * t, 0)))
check('VII-4 asymmetric F: one cycle of period 5*3^(k-1) and (3^(k-1)-1)/2 of period 10*3^(k-1), counts 1, 4, 13, 40, 121 (k = 2..6)', [c[1] for c in counts] == [1, 4, 13, 40, 121] and all(c[0] == 1 for c in counts))
x, dl, e = sp.symbols('s delta epsilon'); V = e * x ** 4 / 4
check('VII-5 centered phase difference of e s^4/4: e(delta s^3 + delta^3 s/4)', sp.expand(V.subs(x, x + dl / 2) - V.subs(x, x - dl / 2) - e * (dl * x ** 3 + dl ** 3 * x / 4)) == 0)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
