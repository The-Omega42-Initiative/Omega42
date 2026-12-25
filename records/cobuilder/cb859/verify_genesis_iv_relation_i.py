#!/usr/bin/env python3
"""CB-859: recompute ChatGPT ΩGENESIS IV (aab46c01) and ΩRELATION I (ee56b77f).
F1 frame B_x = [x, Ax] (columns) has determinant N(x) = a^2 + ab - b^2; B_(Ax) = A B_x; co-moving coordinates of y are invariant under
   synchronous evolution (all primitive x and all y at m = 3, 9, 27: 72, 5832, 472392 cases).
F2 centralizer transitivity: for primitive x, z there is exactly one C = cI + dA with C x = z, and C is invertible (m = 3, 9).
F3 a nonprimitive x gives a nonunit determinant (rest cannot be a frame).
R1 collective frame: S = x + y, D = x - y, pair kicks +h, -h with h = eps v^4 (v = second coordinate of D): S' = A S, D' = A D + 2h e2, and
   z' = z + (2h / N(S)) (a + b, -b) for z = B_S^-1 D (m = 3, 9, 27; eps = 1, 2).
R2 a step is silent (h = 0 mod 3^k) iff v = 0 mod 3^ceil(k/4); silent counts 24, 1944, 157464 (fraction 1/3 at k = 1, 2, 3); k = 4, 5 fraction
   3^-1 and k = 5 gives 3^-2.
R3 two consecutive silent steps iff u and v are both divisible by 3^ceil(k/4), and then the step is silent forever (checked k = 1 to 5)."""
import itertools, sys, math
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def A(x, m): return (x[1] % m, (x[0] + x[1]) % m)
def N(x): return x[0] * x[0] + x[0] * x[1] - x[1] * x[1]
def inv_mod(a, m): return pow(a % m, -1, m)
ok1 = True; cnt = []
for k in (1, 2, 3):
    m = 3 ** k; prim = [x for x in itertools.product(range(m), repeat=2) if x[0] % 3 or x[1] % 3]; c = 0
    for x in prim:
        Ax = A(x, m); det = (x[0] * Ax[1] - Ax[0] * x[1]) % m; ok1 &= det == N(x) % m and det % 3 != 0
        AAx = A(Ax, m)
        for cc, dd in itertools.product(range(m), repeat=2):
            y = ((cc * x[0] + dd * Ax[0]) % m, (cc * x[1] + dd * Ax[1]) % m)
            ok1 &= A(y, m) == ((cc * Ax[0] + dd * AAx[0]) % m, (cc * Ax[1] + dd * AAx[1]) % m); c += 1
    cnt.append(c)
check('F1 det B_x = N(x), a unit; co-moving coordinates invariant (%s cases)' % cnt, ok1 and cnt == [72, 5832, 472392])
ok2 = True
for k in (1, 2):
    m = 3 ** k; prim = [x for x in itertools.product(range(m), repeat=2) if x[0] % 3 or x[1] % 3]
    for x in prim:
        Ax = A(x, m)
        for z in prim:
            sols = [(cc, dd) for cc, dd in itertools.product(range(m), repeat=2) if ((cc * x[0] + dd * Ax[0]) % m, (cc * x[1] + dd * Ax[1]) % m) == z]
            ok2 &= len(sols) == 1 and N(sols[0]) % 3 != 0
check('F2 exactly one commuting map c I + d A sends a primitive x to a primitive z, and it is invertible (m = 3, 9)', ok2)
check('F3 nonprimitive x: determinant divisible by 3', all(N(x) % 3 == 0 for x in itertools.product(range(0, 27, 3), repeat=2)))
ok4 = True; silent = []
for k in (1, 2, 3):
    m = 3 ** k
    for eps in (1, 2):
        s = 0
        for S in [x for x in itertools.product(range(m), repeat=2) if x[0] % 3 or x[1] % 3]:
            a, b = S; Ni = inv_mod(N(S), m)
            Binv = lambda D: (((a + b) * D[0] - b * D[1]) * Ni % m, (-b * D[0] + a * D[1]) * Ni % m)
            for z in itertools.product(range(m), repeat=2):
                D = ((z[0] * a + z[1] * b) % m, (z[0] * b + z[1] * (a + b)) % m); v = D[1]; h = eps * v ** 4 % m
                S2 = A(S, m); D2 = (D[1], (D[0] + D[1] + 2 * h) % m)
                aa, bb = S2; Ni2 = inv_mod(N(S2), m)
                z2 = (((aa + bb) * D2[0] - bb * D2[1]) * Ni2 % m, (-bb * D2[0] + aa * D2[1]) * Ni2 % m)
                pred = ((z[0] + 2 * h * Ni * (a + b)) % m, (z[1] - 2 * h * Ni * b) % m)
                ok4 &= z2 == pred and v == (b * z[0] + (a + b) * z[1]) % m and Binv(D) == z
                s += h == 0
        if eps == 1: silent.append(s)
check('R1 S evolves by A, and z\' = z + (2h/N(S))(a + b, -b), with v = b c + (a + b) d (m = 3, 9, 27; eps = 1, 2)', ok4)
check('R2 silent counts 24, 1944, 157464', silent == [24, 1944, 157464], silent)
ok5 = True
for k in range(1, 6):
    m = 3 ** k; e = 3 ** math.ceil(k / 4); frac = sum(1 for v in range(m) if v ** 4 % m == 0) / m
    ok5 &= abs(frac - 1 / e) < 1e-12
    for u, v in itertools.product(range(m), repeat=2):
        s1 = v ** 4 % m == 0; u2, v2 = v, (u + v + 2 * v ** 4) % m; s2 = v2 ** 4 % m == 0
        both = s1 and s2
        ok5 &= both == (u % e == 0 and v % e == 0)
        if both:
            uu, vv = u, v
            for _ in range(30):
                ok5 &= vv ** 4 % m == 0; uu, vv = vv, (uu + vv + 2 * vv ** 4) % m
check('R3 silent fraction 3^-ceil(k/4); two consecutive silent steps iff u, v divisible by 3^ceil(k/4), then silent forever (k = 1 to 5)', ok5)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
