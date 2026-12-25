#!/usr/bin/env python3
"""CB-870 (R95): the degree law of CB-869 beyond depth 2.
H1 the pair-type joint map T_eps (kicks +eps (b - d)^r, -eps (b - d)^r) is conjugate, by (X, Y) -> (S, D) = (X + Y, X - Y), to A on S
   times the relative world F_eps(u, v) = (v, u + v + 2 eps v^r) on D: its census is the product census (checked mod 9, r = 4, 7).
H2 mod 9, r = 7: the six predicted classes give four censuses because F_1, F_7 and F_5, F_8 share cycle types; no affine map of the plane
   (314 928 maps) conjugates F_1 to F_7 or F_5 to F_8, nor to their inverses: the merges are coincidences, not symmetries.
H3 mod 27 and mod 81: for r = 2 to 8 the predicted classes (cosets of <2^(r - 1)> in the units) are exactly the classes of equal relative
   cycle type: identical inside each class, distinct between classes. So the depth-2 merges at r = 7 disappear at depth 3."""
import itertools, sys
import numpy as np
from collections import Counter
from math import gcd
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def ctype_perm(P):
    n = len(P); seen = np.zeros(n, bool); L = Counter()
    for x0 in range(n):
        if seen[x0]: continue
        x = x0; k = 0
        while not seen[x]: seen[x] = True; x = P[x]; k += 1
        L[k] += 1
    return L
def rel(m, eps, r):
    u, v = np.divmod(np.arange(m * m, dtype=np.int64), m); return v * m + (u + v + 2 * eps * (v ** r % m)) % m
def Aperm(m):
    u, v = np.divmod(np.arange(m * m, dtype=np.int64), m); return v * m + (u + v) % m
def joint(m, eps, r):
    N = m ** 4; s = np.arange(N, dtype=np.int64); a = s // m ** 3; b = (s // m ** 2) % m; c = (s // m) % m; d = s % m
    h = (eps * ((b - d) % m) ** r) % m; return ((b * m + (a + b + h) % m) * m + d) * m + (c + d - h) % m
def product_census(L1, L2):
    out = Counter()
    for a1, n1 in L1.items():
        for a2, n2 in L2.items():
            l = a1 * a2 // gcd(a1, a2); out[l] += n1 * n2 * gcd(a1, a2)
    return out
ok1 = True
for r in (4, 7):
    for eps in (1, 2, 4, 5, 7, 8):
        ok1 &= ctype_perm(joint(9, eps, r)) == product_census(ctype_perm(Aperm(9)), ctype_perm(rel(9, eps, r)))
check('H1 joint census = product of the census of A and of the relative world (mod 9, r = 4, 7, all unit strengths)', ok1)
u, v = np.divmod(np.arange(81), 9)
def inv(P): Q = np.empty_like(P); Q[P] = np.arange(len(P)); return Q
maps = [(p, q, s_, t, e1, e2) for p, q, s_, t in itertools.product(range(9), repeat=4) if (p * t - q * s_) % 3 for e1 in range(9) for e2 in range(9)]
def sig(mp): p, q, s_, t, e1, e2 = mp; return ((p * u + q * v + e1) % 9) * 9 + (s_ * u + t * v + e2) % 9
ok2 = ctype_perm(rel(9, 1, 7)) == ctype_perm(rel(9, 7, 7)) and ctype_perm(rel(9, 5, 7)) == ctype_perm(rel(9, 8, 7))
for e1, e2 in ((1, 7), (5, 8)):
    A1 = rel(9, e1, 7)
    for target in (rel(9, e2, 7), inv(rel(9, e2, 7))):
        ok2 &= not any(np.array_equal(sig(mp)[A1], target[sig(mp)]) for mp in maps)
check('H2 mod 9, r = 7: F_1, F_7 and F_5, F_8 share cycle types but no affine map (or inverse) conjugates them (%d maps)' % len(maps), ok2)
ok3 = True; table = {}
for m in (27, 81):
    for r in range(2, 9):
        units = [e for e in range(m) if e % 3]; H = {pow(2, (r - 1) * n, m) for n in range(2 * m)}
        cl = []
        for e in units:
            c = frozenset(e * h % m for h in H)
            if c not in cl: cl.append(c)
        types = []
        for c in cl:
            ts = {tuple(sorted(ctype_perm(rel(m, e, r)).items())) for e in c}; ok3 &= len(ts) == 1; types.append(ts.pop())
        ok3 &= len(set(types)) == len(cl); table[(m, r)] = len(cl)
check('H3 mod 27 and 81, r = 2 to 8: predicted classes = classes of equal relative cycle type (identical within, distinct between)', ok3, table)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
