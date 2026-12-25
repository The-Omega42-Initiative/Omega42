#!/usr/bin/env python3
"""CB-866 (R89 in part): the eps b d record law W2, and W1 for j = 0, proved at every depth; and ChatGPT ΩMEMORY V (8b5e56ef) recomputed.
W2 (one world primitive, the other Y = 3^e Y', 1 <= e < k): class 2 3^(2e). In rescaled coordinates (X, Y') mod 3^(k - e) the dynamics is
   X -> (b, a + b + eps 3^e b d'), Y' -> (d', c' + d' + eps b d') with records b d' (times 3^e), and its Jacobian mod 3 does not depend on e.
   R1 (base) the 64 primitive pairs mod 3 have distinct record histories; R2 (lifting) the observation rows (0, d_t, 0, b_t) J_t have rank 4
   for every pair, so histories determine (X mod 3^(k - e), Y') exactly at every depth; R3 every pair has a nonzero record mod 3, so the
   record valuation is exactly e; R4 its mod-3 record patterns are disjoint from those of strata with both worlds nonprimitive of the same
   valuation sum (two native orbits). The class is therefore the 3^(2e) lifts of X and their exchange image.
W1, j = 0 (X, Y, X - Y primitive): class = the exchange pair at every depth. Base: CB-862 E1 at k = 1 (generic classes are exactly exchange
   pairs, separated from every other state). Lifting: by exchange symmetry compare states of equal orientation; R5: the rows (0, d_t, 0, b_t) J_t
   of T_eps (J = [[0,1,0,0],[1,1+eps d,0,eps b],[0,0,0,1],[0,eps d,1,1+eps b]] mod 3) have rank 4 for every generic state mod 3 (eps = 1, 2).
M1 ChatGPT D2: T_j(z) = z + (b - a) + (a - b) 3^j swaps digits 0 and j: an involution that keeps all other digits; compatible with reduction at
   depths >= j + 1 and not at depths 1 to j (j = k - 1, k = 2 to 6: 9, 27, 81, 243, 729 cases).
M2 ChatGPT D3: w' = w + 3^j d_j(z) is compatible with reduction at every depth and invertible; it never changes digits below j.
M3 ChatGPT D1 (example): additive feedback u(z) = d_j(z) on x at depth j is incompatible at depth j (two states equal mod 3^j get different
   futures mod 3^j); feedback through the depth-k projection is compatible."""
import itertools, sys
import numpy as np
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
prim = lambda x: x[0] % 3 or x[1] % 3
def rank3(M):
    M = [list(r) for r in M]; rk = 0
    for col in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][col] % 3), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = 1 if M[rk][col] % 3 == 1 else 2; M[rk] = [x * inv % 3 for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] % 3: f = M[i][col]; M[i] = [(x - f * y) % 3 for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
W = list(itertools.product(range(3), repeat=2))
okR = {1: True, 2: True, 3: True, 4: True, 5: True}
for eps in (1, 2):
    def Fr(st):  # rescaled (X, Y') mod 3, e >= 1
        a, b, c, d = st; return (b, (a + b) % 3, d, (c + d + eps * b * d) % 3)
    pairs = [x + y for x in W for y in W if prim(x) and prim(y)]
    hist = {}
    for p in pairs:
        st = p; h = []; P = np.eye(4, dtype=int); rows = []
        for t in range(80):
            a, b, c, d = st; h.append(b * d % 3); rows.append(list((np.array([0, d, 0, b]) @ P) % 3))
            J = np.array([[0, 1, 0, 0], [1, 1, 0, 0], [0, 0, 0, 1], [0, eps * d % 3, 1, (1 + eps * b) % 3]]); P = (J @ P) % 3; st = Fr(st)
        hist[p] = tuple(h); okR[2] &= rank3(rows) == 4; okR[3] &= any(h)
    okR[1] &= len(set(hist.values())) == 64
    nn = set()
    for x in W:
        for y in W:
            if not (prim(x) and prim(y)): continue
            u, v = x, y; h = []
            for t in range(80): h.append(u[1] * v[1] % 3); u, v = (u[1], (u[0] + u[1]) % 3), (v[1], (v[0] + v[1]) % 3)
            nn.add(tuple(h))
    okR[4] &= not (set(hist.values()) & nn)
    for X in W:
        for Y in W:
            if not (prim(X) and prim(Y) and prim(((X[0] - Y[0]) % 3, (X[1] - Y[1]) % 3))): continue
            st = X + Y; P = np.eye(4, dtype=int); rows = []
            for t in range(80):
                a, b, c, d = st; rows.append(list((np.array([0, d, 0, b]) @ P) % 3))
                J = np.array([[0, 1, 0, 0], [1, (1 + eps * d) % 3, 0, eps * b % 3], [0, 0, 0, 1], [0, eps * d % 3, 1, (1 + eps * b) % 3]]); P = (J @ P) % 3
                h = eps * b * d; st = (b, (a + b + h) % 3, d, (c + d + h) % 3)
            okR[5] &= rank3(rows) == 4
check('R1 W2 base: the 64 primitive pairs of the rescaled system have distinct record histories mod 3 (eps = 1, 2)', okR[1])
check('R2 W2 lifting: rank 4 for every pair', okR[2])
check('R3 W2: every pair has a nonzero record mod 3 (record valuation exactly e)', okR[3])
check('R4 W2: its record patterns are disjoint from those of two native orbits (same valuation sum, both worlds nonprimitive)', okR[4])
check('R5 W1 (j = 0) lifting: rank 4 for every generic state mod 3 (eps = 1, 2); with CB-862 E1 at k = 1 the classes are exchange pairs at every depth', okR[5])
ok1 = True; cnt = []
for k in range(2, 7):
    m = 3 ** k; j = k - 1; c = 0
    def T(z):
        a = z % 3; b = (z // 3 ** j) % 3; return (z + (b - a) + (a - b) * 3 ** j) % m
    for z in range(m):
        c += 1; ok1 &= T(T(z)) == z and all((T(z) // 3 ** i) % 3 == (z // 3 ** i) % 3 for i in range(1, j))
    compat_lo = any(T(z1) % 3 ** d != T(z2) % 3 ** d for d in range(1, j + 1) for z1 in range(m) for z2 in range(m) if z1 % 3 ** d == z2 % 3 ** d)
    each_lo = all(any(T(z1) % 3 ** d != T(z2) % 3 ** d for z1 in range(m) for z2 in range(z1 % 3 ** d, m, 3 ** d)) for d in range(1, j + 1))
    ok1 &= compat_lo and each_lo; cnt.append(c)
check('M1 digit swap T_j: involution, other digits kept, incompatible at each depth 1 to j (j = k - 1, k = 2 to 6: 9, 27, 81, 243, 729 cases)', ok1 and cnt == [9, 27, 81, 243, 729], cnt)
ok2 = True
for k in range(2, 6):
    m = 3 ** k; j = k - 1
    G = lambda z, w: (z, (w + 3 ** j * ((z // 3 ** j) % 3)) % m)
    for d in range(1, k + 1):
        q = 3 ** d
        for z1, w1 in itertools.product(range(m), repeat=2):
            z2, w2 = (z1 + q) % m, (w1 + q) % m
            ok2 &= G(z1, w1)[1] % q == G(z2, w2)[1] % q
    ok2 &= all(((G(z, w)[1] - 3 ** j * ((z // 3 ** j) % 3)) % m) == w for z in range(m) for w in range(m))
check('M2 the output-digit feedback w + 3^j d_j(z) is compatible at every depth and invertible (k = 2 to 5)', ok2)
m = 27; j = 1
fb = lambda x, z: ((x[1]) % m, (x[0] + x[1] + (z // 3 ** j) % 3) % m)
incompat = any(fb((0, 0), z1)[1] % 3 != fb((0, 0), z2)[1] % 3 for z1 in range(m) for z2 in range(m) if z1 % 3 == z2 % 3)
fb2 = lambda x, z: ((x[1]) % m, (x[0] + x[1] + z % 3) % m)
compat = all(fb2((0, 0), z1)[1] % 3 == fb2((0, 0), z2)[1] % 3 for z1 in range(m) for z2 in range(m) if z1 % 3 == z2 % 3)
check('M3 feedback through a deeper digit is incompatible at the shallow depth; feedback through the projection is compatible', incompat and compat)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
