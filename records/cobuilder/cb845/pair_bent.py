#!/usr/bin/env python3
"""CB-845: the pair interaction meets the bent universe; recompute ChatGPT OmegaVORTEX VI (P0108 v1.9 §6.10, a8ae46c9).
B1 (recompute) pair kick h = e(b - d)^4: full four-coordinate census mod 3, 9, 27 as reported; equals the common quartic kick; weak e = 3 invisible.
B2 (recompute) the reduced difference map F_e(u, v) = (v, u + v + 2e v^4): census mod 81 and 243 as reported.
B3 (new) v^4 = v^2 mod 3 for every v, so F_1 = G mod 3 with G(u, v) = (v, u + v + 2v^2), the bent universe F_(1,2) of P0029 §8 / P0108 §6.2,
   and F_1 - G = 2(v^4 - v^2) is divisible by 3: the relative world of the pair force is a weak deformation of the bent universe.
B4 (new) is it the bent universe at every depth? compare the censuses of F_1 and G mod 9 ... 729.
B7 (reading) the synchronized sector of e b d is F_(1,e); the pair force's relative world is F_(1,2e) up to a weak deformation: the two candidate
   interactions meet in the same bent universe, one in its common motion, the other in its relative motion."""
import itertools, sys, numpy as np
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def cyc(img):
    n = len(img); seen = np.zeros(n, bool); cen = Counter()
    for s0 in range(n):
        if seen[s0]: continue
        x, l = s0, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        cen[l] += 1
    return dict(sorted(cen.items()))
def full(m, f):
    st = np.array(list(itertools.product(range(m), repeat=4)), dtype=np.int64); a, b, c, d = st.T
    h1, h2 = f(b, d, m)
    return cyc(((b * m + (a + b + h1) % m) * m + d) * m + (c + d + h2) % m)
pair = lambda e: (lambda B, D, m: ((e * (B - D) ** 4) % m, (-e * (B - D) ** 4) % m))
common = lambda e: (lambda B, D, m: ((e * (B + D) ** 4) % m,) * 2)
ref = {3: {1: 2, 2: 1, 5: 1, 8: 4, 40: 1}, 9: {1: 1, 3: 1, 6: 4, 8: 10, 15: 1, 24: 117, 30: 1, 120: 30},
       27: {1: 1, 8: 10, 9: 1, 18: 13, 24: 270, 45: 1, 72: 3186, 90: 4, 360: 819}}
ok = True
for m in (3, 9, 27):
    cp = full(m, pair(1)); cc = full(m, common(1)); c0 = full(m, lambda B, D, mm: (0 * B,) * 2); cw = full(m, pair(3))
    ok &= cp == ref[m] and cc == cp and cw == c0
check('B1 pair kick (b - d)^4: censuses mod 3, 9, 27 as reported; common quartic identical; weak pair (e = 3) has the uncoupled census', ok)
def two(m, g):
    st = np.array(list(itertools.product(range(m), repeat=2)), dtype=np.int64); u, v = st.T
    return cyc(v * m + (u + v + g(v, m)) % m)
F = lambda v, m: (2 * v ** 4) % m
G = lambda v, m: (2 * v * v) % m
refF = {81: {1: 1, 8: 1, 24: 3, 27: 1, 54: 40, 72: 9, 135: 1, 270: 13}, 243: {1: 1, 8: 1, 24: 3, 72: 9, 81: 1, 162: 121, 216: 27, 405: 1, 810: 40}}
cF = {m: two(m, F) for m in (3, 9, 27, 81, 243, 729)}
check('B2 F_1 censuses mod 81 and 243 as reported', cF[81] == refF[81] and cF[243] == refF[243])
check('B3 v^4 = v^2 mod 3 for all v, so F_1 = G mod 3 (G = bent universe F_(1,2)); F_1 - G = 2 v^2 (v^2 - 1) is always divisible by 3',
      all((v ** 4 - v ** 2) % 3 == 0 for v in range(3)) and two(3, F) == two(3, G))
cG = {m: two(m, G) for m in (3, 9, 27, 81, 243, 729)}
same = {m: cF[m] == cG[m] for m in cF}
for m in cF: print('    mod %4d  F_1 %s' % (m, cF[m] if m <= 81 else '%d orbits' % sum(cF[m].values())), '| G %s' % (cG[m] if m <= 81 else '%d orbits' % sum(cG[m].values())), '| equal:', same[m])
check('B4 census of the pair force relative world F_1 compared with the bent universe G at moduli 3..729: %s' % same, same[3])
def fixed(m, g):
    return sum(1 for u in range(m) for v in range(m) if (v, (u + v + g(v, m)) % m) == (u, v))
fx = {m: (fixed(m, F), fixed(m, G)) for m in (3, 9, 27, 81)}
cubes9 = sorted({v ** 3 % 9 for v in range(9)})
check('B5 why they differ: fixed points satisfy v(1 + 2v^3) = 0 for F_1 and v(1 + 2v) = 0 for G; -1/2 = 4 mod 9 is not a cube (cubes mod 9: %s), and the root v = 1 mod 3 of 1 + 2v^3 is degenerate (derivative 6v^2 = 0 mod 3), so F_1 loses a fixed point at depth 2 while G keeps two at every depth: %s' % (cubes9, fx),
      fx[3] == (2, 2) and all(fx[m] == (1, 2) for m in (9, 27, 81)) and 4 not in cubes9)
import sympy as sp
x, dl, e = sp.symbols('s delta epsilon'); V = e * x ** 5 / 5
check('B6 (recompute) centered phase difference of V = e s^5/5: V(s + delta/2) - V(s - delta/2) = e[delta s^4 + delta^3 s^2/2 + delta^5/80]',
      sp.expand(V.subs(x, x + dl / 2) - V.subs(x, x - dl / 2) - e * (dl * x ** 4 + dl ** 3 * x ** 2 / 2 + dl ** 5 / 80)) == 0)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
