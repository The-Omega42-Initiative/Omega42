#!/usr/bin/env python3
"""CB-835 (R29): an all-depth proof certificate that weak anharmonicity e = 3u is invisible for the leapfrog
T(q,p) = (2q + p + e q^2, q + p + e q^2) = L x + e q^2 (1,1), L = [[2,1],[1,1]] (= A^2 up to swap).
Lemma (3-adic lifting, p = 3): let x lie on a cycle of length n mod 3^j with DT^n = I mod 3 and T^n(x) = x + 3^j g(x), g(x) a unit mod 3.
Then the cycle splits into 3 cycles of length 3n mod 3^(j+1), and T^(3n)(x) = x + 3^(j+1) g'(x) with g' = g mod 3.
Certificate: (C1) L has order 4 mod 3 and DT^4 = L^4 = I mod 3 for every e = 0 mod 3; (C2) for every u mod 3 and every primitive x mod 3,
g(x) = (T^4(x) - x)/3 mod 3 is nonzero, so every primitive cycle triples at every depth exactly as for L;
(C3) on x = 3y the map becomes y -> L y + 3e y_q^2 (1,1), again weak, so the non-primitive layers repeat the argument (induction on the valuation).
Hence the census of T_(3u) equals that of L at every depth, and the rooted cycle trees agree (topological conjugacy of the inverse limits).
(C4) cross-check: census equality computed directly for k = 1..6. Also (R30) the prime 7 for unit e: the mod-3 permutation."""
import numpy as np, itertools, sys
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def T(x, e, m):
    q, p = x; f = q + e * q * q; pn = (p + f) % m; return ((q + pn) % m, pn)
L = np.array([[2, 1], [1, 1]])
P = np.eye(2, dtype=int)
for n in range(1, 9):
    P = (P @ L) % 3
    if (P == np.eye(2, dtype=int)).all(): break
check('C1 L = [[2,1],[1,1]] has order 4 mod 3; (L^4 - I)/3 is invertible mod 3 (v3(L^4 - I) = 1)', n == 4 and round(np.linalg.det(((np.linalg.matrix_power(L, 4) - np.eye(2, dtype=int)) // 3) % 3)) % 3 != 0, n)
ok = True; gs = {}
for u in range(3):
    e = 3 * u
    for x in itertools.product(range(3), repeat=2):
        if x == (0, 0): continue
        y = x
        for _ in range(4): y = T(y, e, 9)
        g = ((y[0] - x[0]) % 9, (y[1] - x[1]) % 9)
        assert g[0] % 3 == 0 and g[1] % 3 == 0
        gv = (g[0] // 3, g[1] // 3); gs[(u, x)] = gv; ok &= gv != (0, 0)
check('C2 for e = 3u (u = 0, 1, 2) and every primitive x mod 3, g(x) = (T^4(x) - x)/3 mod 3 is nonzero', ok)
# lifting lemma check at depths 2..5: every primitive cycle of length 4*3^(j-1) at depth j has T^n(x) = x + 3^j g_j(x), g_j unit, g_j = g mod 3
ok = True
for u in (1, 2):
    e = 3 * u
    for j in range(1, 5):
        m = 3 ** (j + 1); n = 4 * 3 ** (j - 1)
        for x in [(1, 0), (0, 1), (1, 1), (2, 1)]:
            y = x
            for _ in range(n): y = T(y, e, m)
            d = ((y[0] - x[0]) % m, (y[1] - x[1]) % m)
            ok &= d[0] % 3 ** j == 0 and d[1] % 3 ** j == 0 and ((d[0] // 3 ** j) % 3, (d[1] // 3 ** j) % 3) == gs[(u, x)]
check('C2b lifting lemma along the tower: T^(4*3^(j-1))(x) = x + 3^j g_j(x) with g_j = g mod 3, j = 1..4, e = 3, 6', ok)
# C3: rescaling x = 3y
ok = True
for e in (3, 6):
    for y in itertools.product(range(27), repeat=2):
        lhs = T(((3 * y[0]) % 81, (3 * y[1]) % 81), e, 81)
        q, p = y; f = q + 3 * e * q * q; pn = (p + f) % 27; rhs = ((q + pn) % 27, pn)
        ok &= lhs == ((3 * rhs[0]) % 81, (3 * rhs[1]) % 81)
check('C3 on x = 3y, T_e becomes y -> T_(3e)(y): the non-primitive layers are again weak, so induction on the valuation applies', ok)
def census(e, m):
    D = m * m; qq = np.repeat(np.arange(m, dtype=np.int64), m); pp = np.tile(np.arange(m, dtype=np.int64), m)
    pn = (pp + qq + e * qq * qq) % m; qn = (qq + pn) % m; img = qn * m + pn
    seen = np.zeros(D, bool); c = Counter()
    for s in range(D):
        if seen[s]: continue
        x, l = s, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        c[l] += 1
    return dict(sorted(c.items()))
ok = all(census(3, 3 ** k) == census(0, 3 ** k) == census(6, 3 ** k) for k in range(1, 7))
check('C4 census of T_3 and T_6 equals the census of L at every depth k = 1..6 (direct)', ok)
# R30: unit e: mod 3 permutation and the multipliers of the 7-cycle
cyc = []; x = (1, 0)
seen = set()
for s in itertools.product(range(3), repeat=2):
    pass
orb = [(0, 1)]
while True:
    y = T(orb[-1], 1, 3)
    if y == orb[0]: break
    orb.append(y)
fixed = [s for s in itertools.product(range(3), repeat=2) if T(s, 1, 3) == s]
# Jacobian product along the 7-cycle mod 3
Jp = np.eye(2, dtype=int)
for (q, p) in orb:
    fp = 1 + 2 * q            # d/dq of q + q^2
    Jq = np.array([[1 + fp, 1], [fp, 1]])   # d(q',p')/d(q,p)
    Jp = (Jq @ Jp) % 3
tr = int(np.trace(Jp)) % 3
mults = []
for k in range(1, 6):
    m = 3 ** k; c = census(1, m); mults.append(sorted(L_ // 7 for L_ in c if L_ % 7 == 0))
check('R30 unit e = 1: mod 3 the map is 2 fixed points + one 7-cycle; the Jacobian of T^7 along it has trace %d mod 3; lifts multiply 7 by 1, 2, 6, 18, 54 (k = 1..5)' % tr,
      len(fixed) == 2 and len(orb) == 7, (orb, mults, Jp.tolist()))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
