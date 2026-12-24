#!/usr/bin/env python3
"""CB-834 (R27): the Newton counterpart of the bent universe. Leapfrog with dt = 1 for the force f(q) = q + e q^2
(potential V = -q^2/2 - e q^3/3):  p' = p + q + e q^2,  q' = q + p'.  An area-preserving map with two fixed points:
the origin (linearization kappa = 1: hyperbolic at R, elliptic at 3) and q* = -1/e (kappa = 1 + 2e q* = -1: elliptic at R, rotation 1/6;
reducible mod 3 at 3). Checks: (N1) Jacobian determinant 1; (N2) census mod 3^k, k = 1..5, for e = 0, 3, 9 (weak) and 1 (unit):
weak coupling gives the linear census at every depth computed; (N3) the depth growth of periods near each fixed point;
(N4) kappa table at depth 3 (R26)."""
import numpy as np, sympy as sp, itertools, sys
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
q, p, e = sp.symbols('q p e')
p1 = p + q + e * q ** 2; q1 = q + p1
Jac = sp.Matrix([[sp.diff(q1, q), sp.diff(q1, p)], [sp.diff(p1, q), sp.diff(p1, p)]])
check('N1 Jacobian determinant of the anharmonic leapfrog is 1 (area-preserving)', sp.simplify(Jac.det()) == 1)
def census(e_, m):
    D = m * m; qq = np.repeat(np.arange(m, dtype=np.int64), m); pp = np.tile(np.arange(m, dtype=np.int64), m)
    pn = (pp + qq + e_ * qq * qq) % m; qn = (qq + pn) % m; img = qn * m + pn
    seen = np.zeros(D, bool); c = Counter()
    for s in range(D):
        if seen[s]: continue
        x, l = s, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        c[l] += 1
    return dict(sorted(c.items())), img
cens = {}
for k in range(1, 6):
    m = 3 ** k
    for e_ in (0, 1, 3, 9):
        cens[(k, e_)] = census(e_, m)[0]
weak = all(cens[(k, 3)] == cens[(k, 0)] and cens[(k, 9)] == cens[(k, 0)] for k in range(1, 6))
for k in range(1, 6): print('   k', k, 'e = 0:', cens[(k, 0)], '| e = 1:', cens[(k, 1)])
check('N2 weak anharmonicity (e = 3, 9) leaves the census of the linear law (e = 0) unchanged, k = 1..5', weak)
check('N6 unit anharmonicity creates the prime 7: a 7-cycle mod 3 and periods divisible by 7 at every depth k = 1..5; none for e = 0, 3, 9', all(any(L % 7 == 0 for L in cens[(k, 1)]) and not any(L % 7 == 0 for e_ in (0, 3, 9) for L in cens[(k, e_)]) for k in range(1, 6)) and cens[(1, 1)] == {1: 2, 7: 1})
# N3: period of the lifts of the second fixed point (q* = -1, p = 0 for e = 1) and of the origin, by depth
rows = []
for k in range(1, 6):
    m = 3 ** k; _, img = census(1, m)
    def period(s):
        x, l = img[s], 1
        while x != s: x = img[x]; l += 1
        return l
    qs = (-1) % m
    near_star = sorted({period(((qs + 3 * a) % m) * m + (3 * b) % m) for a in range(m // 3) for b in range(m // 3)}) if k > 1 else [period(qs * m)]
    near_0 = sorted({period(((3 * a) % m) * m + (3 * b) % m) for a in range(m // 3) for b in range(m // 3)}) if k > 1 else [period(0)]
    rows.append((k, near_0, near_star))
for r in rows: print('   k %d periods of states = origin mod 3: %s | = q* mod 3: %s' % r)
def pw(xs, base):
    return all(x == 1 or (x % base == 0 and all(f == 3 for f in sp.factorint(x // base))) for x in xs)
check('N3 3-adic neighbourhoods: periods near the origin are 1 or 4*3^j (rotation, kappa = 1); near q* = -1/e they are 1 or 2*3^j (kappa = -1, double eigenvalue -1 mod 3)',
      all(pw(r[1], 4) and pw(r[2], 2) for r in rows), [r[2] for r in rows])
# N5: real place. Orbits near q* = -1 stay bounded (island around a 1/6-turn elliptic point); orbits near the origin escape.
def real_orbit(q0, p0, n=200000):
    qq, pp = q0, p0; R = 0.0
    for t in range(n):
        pp = pp + qq + qq * qq; qq = qq + pp; R = max(R, abs(qq + 1) + abs(pp))
        if R > 10: return t, R
    return n, R
isl = [real_orbit(-1 + r, 0.0) for r in (0.05, 0.1, 0.2)]; esc = [real_orbit(r, 0.0) for r in (1e-6, 1e-3)]
check('N5 real place: orbits started at distance 0.05, 0.1, 0.2 from q* = -1 stay bounded for 200000 steps; orbits started near the origin escape',
      all(t == 200000 for t, R in isl) and all(t < 200000 for t, R in esc), ([round(R, 3) for t, R in isl], [t for t, R in esc]))
# N4: kappa table at depth 3
tab = []
for kv in range(-4, 6):
    Mk = np.array([[1 + kv, 1], [kv, 1]], dtype=np.int64); sizes = {}
    for m in (3, 9, 27):
        s = set()
        for x0 in itertools.product(range(m), repeat=2):
            if x0[0] % 3 == 0 and x0[1] % 3 == 0: continue
            x = np.array(x0); n = 0
            while True:
                x = (Mk @ x) % m; n += 1
                if tuple(x) == x0: break
            s.add(n)
        sizes[m] = sorted(s)
    tab.append((kv, sizes[3], sizes[9], sizes[27]))
for r in tab: print('   kappa %2d primitive orbit sizes mod 3, 9, 27: %s %s %s' % r)
k1 = [r for r in tab if r[0] == 1][0]; k4 = [r for r in tab if r[0] == 4][0]; km2 = [r for r in tab if r[0] == -2][0]
check('N4 kappa = 1 and kappa = 4 both triple (4 -> 12 -> 36) through depth 3; kappa = -2 stays at 4 (finite order)', k1[1:] == ([4], [12], [36]) and k4[1:] == ([4], [12], [36]) and km2[1:] == ([4], [4], [4]), (k1, k4))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
