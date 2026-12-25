#!/usr/bin/env python3
"""CB-851: the causal-access score of the pair force at every depth. J_pair(k) = H(x^4 mod 3^k), x uniform (h depends only on b - d).
Write x = 3^v u, u a unit. If 4v >= k then x^4 = 0. Otherwise x^4 = 3^(4v) u^4 and u^4 is uniform over the 3^(k-4v-1) squares of units
mod 3^(k-4v) (the unit group is cyclic of order 2 3^(k-4v-1) and 4 has gcd 2 with that order). P(v) = (2/3) 3^-v. Hence
  J_pair(k) = H(V) + sum over v < k/4 of (2/3) 3^-v (k - 4v - 1) log2 3, with V the valuation class (v for 4v < k, else 'zero', P = 3^-ceil(k/4)).
P1 (D, checked k = 1 to 12) the formula equals the direct entropy.
P2 (D) for k <= 4 it reduces to H(1/3, 2/3) + (2/3)(k - 1) log2 3: ChatGPT's three values lie on this line, which breaks at k = 5.
P3 (D) inside each block of four depths the score grows by 1 - 3^-j trit per depth (2/3, 8/9, 26/27, ...): the j-th block opens one more
   valuation shell of non-units whose fourth power survives. The first step of each block is irregular (H(V) changes).
P4 (D) the slope tends to 1 trit per depth, the unit rate; the hypothesis of a limiting rate 27/40 is refuted. The deficit
   J_unit - J_pair tends to log2 6 = 1 bit + 1 trit (the sign lost by squaring, and one trit): the pair force loses only a bounded amount of causal access to the unit coupling.
"""
import math, sys
from collections import Counter
from fractions import Fraction as Fr
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
L3 = math.log2(3)
def direct(k):
    m = 3 ** k; c = Counter(pow(x, 4, m) for x in range(m)); return -sum(v / m * math.log2(v / m) for v in c.values())
def formula(k):
    vs = [v for v in range(k) if 4 * v < k]; P = [2 / 3 * 3 ** -v for v in vs]; pz = 1 - sum(P)
    HV = -sum(p * math.log2(p) for p in P + [pz] if p > 0)
    return HV + sum(p * (k - 4 * v - 1) * L3 for p, v in zip(P, vs))
D = {k: direct(k) for k in range(1, 13)}
for k in D: print('   k %2d J_pair direct %.9f formula %.9f per-depth slope (trits) %s' % (k, D[k], formula(k), '%.6f' % ((D[k] - D[k - 1]) / L3) if k > 1 else '-'))
check('P1 the closed formula equals the direct entropy for k = 1 to 12', all(abs(D[k] - formula(k)) < 1e-9 for k in D))
H13 = -(1 / 3 * math.log2(1 / 3) + 2 / 3 * math.log2(2 / 3))
check('P2 for k <= 4 the score is H(1/3, 2/3) + (2/3)(k - 1) log2 3; the line breaks at k = 5',
      all(abs(D[k] - H13 - 2 / 3 * (k - 1) * L3) < 1e-9 for k in range(1, 5)) and abs(D[5] - H13 - 8 / 3 * L3) > 0.1)
Ju = lambda k: (k - (1 - 3 ** -k) / 2) * L3
sl = {k: (D[k] - D[k - 1]) / L3 for k in range(2, 13)}
check('P3 interior slopes 1 - 3^-j (k = 4j - 2 to 4j, j = 1, 2, 3)', all(abs(sl[k] - (1 - 3 ** -j)) < 1e-9 for j in (1, 2, 3) for k in range(max(2, 4 * j - 2), 4 * j + 1)))
defs = [Ju(k) - formula(k) for k in (200, 400, 800)]
print('   deficit J_unit - J_pair (bits) at k = 200, 400, 800: %s' % ', '.join('%.12f' % x for x in defs))
check('P4 the slope tends to 1 trit per depth and the deficit J_unit - J_pair tends to log2 6 = 1 bit + 1 trit', abs((formula(800) - formula(799)) / L3 - 1) < 1e-12 and abs(defs[2] - math.log2(6)) < 1e-9, '%.9f bits' % defs[2])
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
