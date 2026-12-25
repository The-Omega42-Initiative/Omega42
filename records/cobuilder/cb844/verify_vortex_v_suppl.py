#!/usr/bin/env python3
"""CB-844: recompute ChatGPT's P0108 v1.7 §6.8 supplement (aa507f8f): common kick h = s^3 mod 3 census {1:3, 2:3, 8:9} vs {1:1, 8:10};
h = s^2 at p = 7: {1:2, 2:1, 4:1, 16:24, 18:1, 23:1, 144:6, 368:3} vs {1:1, 16:150}; at p = 13 as listed vs {1:1, 28:1020}.
Also the Hopf scale law E(L) = aL + b/L: minimum at sqrt(b/a), value 2 sqrt(ab), second derivative 2b/L^3 > 0 (symbolic)."""
import itertools, sys, numpy as np, sympy as sp
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def census(hf, m):
    st = np.array(list(itertools.product(range(m), repeat=4)), dtype=np.int64); a_, b_, c_, d_ = st.T
    h = hf(b_, d_) % m
    img = ((b_ * m + (a_ + b_ + h) % m) * m + d_) * m + (c_ + d_ + h) % m
    seen = np.zeros(m ** 4, bool); cen = Counter()
    for s0 in range(m ** 4):
        if seen[s0]: continue
        x, l = s0, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        cen[l] += 1
    return dict(sorted(cen.items()))
ok = census(lambda B, D: (B + D) ** 3, 3) == {1: 3, 2: 3, 8: 9} and census(lambda B, D: 0 * B, 3) == {1: 1, 8: 10}
ok7 = census(lambda B, D: (B + D) ** 2, 7) == {1: 2, 2: 1, 4: 1, 16: 24, 18: 1, 23: 1, 144: 6, 368: 3} and census(lambda B, D: 0 * B, 7) == {1: 1, 16: 150}
ok13 = census(lambda B, D: (B + D) ** 2, 13) == {1: 2, 2: 1, 4: 1, 13: 1, 24: 2, 28: 48, 36: 1, 64: 1, 168: 48, 252: 24, 364: 6, 448: 24} and census(lambda B, D: 0 * B, 13) == {1: 1, 28: 1020}
check('S1 h = s^3 mod 3 census {1:3, 2:3, 8:9} (uncoupled {1:1, 8:10})', ok)
check('S2 h = s^2 censuses at p = 7 and 13 as reported (uncoupled {1:1, 16:150}, {1:1, 28:1020})', ok7 and ok13)
L, a, b = sp.symbols('L a b', positive=True); E = a * L + b / L; Ls = sp.solve(sp.diff(E, L), L)[0]
check('S3 E(L) = aL + b/L: minimum at sqrt(b/a), value 2 sqrt(ab), second derivative 2b/L^3', sp.simplify(Ls - sp.sqrt(b / a)) == 0 and sp.simplify(E.subs(L, Ls) - 2 * sp.sqrt(a * b)) == 0 and sp.simplify(sp.diff(E, L, 2) - 2 * b / L ** 3) == 0)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
