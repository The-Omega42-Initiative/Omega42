#!/usr/bin/env python3
"""CB-835: recompute ChatGPT OmegaEQUATE III (856df7a2), IV (ea661d08), V (8b9c9a4a)."""
import numpy as np, itertools, sys, math
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
# ---- III: 3D cell complex identities via periodic forward differences
ok = True; nchk = 0
for L in (8, 24):
    rng = np.random.default_rng(L); g = rng.integers(-50, 50, (L, L, L)); f = [rng.integers(-50, 50, (L, L, L)) for _ in range(3)]
    d = lambda u, ax: np.roll(u, -1, axis=ax) - u
    grad = [d(g, i) for i in range(3)]
    curl = lambda F: [d(F[2], 1) - d(F[1], 2), d(F[0], 2) - d(F[2], 0), d(F[1], 0) - d(F[0], 1)]
    cg = curl(grad); div = lambda F: d(F[0], 0) + d(F[1], 1) + d(F[2], 2)
    ok &= all((c == 0).all() for c in cg) and (div(curl(f)) == 0).all(); nchk += 4 * L ** 3
check('III-1 CG = 0 and HC = 0 (curl grad = 0, div curl = 0) on the periodic L^3 complex, L = 8, 24', ok, nchk)
ok = True
for j in [(1, 0, 0), (1, 2, 3), (0, 5, 7)]:
    L = 24; dd = [(np.exp(2j * np.pi * ji / L) - 1) for ji in j]
    Cm = np.array([[0, -dd[2], dd[1]], [dd[2], 0, -dd[0]], [-dd[1], dd[0], 0]])
    ok &= np.linalg.matrix_rank(Cm) == 2
check('III-2 Fourier curl has rank 2 for nonzero modes (two transverse polarizations)', ok)
ok = True; sizes = []
for m in (4, 12, 36, 108):
    # D_m as pairs (i, f): r^i s^f, with s r s = r^-1
    def mul(x, y):
        i, f = x; j, g_ = y; return ((i + (j if f == 0 else -j)) % m, (f + g_) % 2)
    def inv(x):
        i, f = x; return ((-i) % m, 0) if f == 0 else x
    els = [(i, f) for i in range(m) for f in range(2)]
    comm = {mul(mul(inv(x), inv(y)), mul(x, y)) for x in els for y in els}
    ok &= comm == {(i, 0) for i in range(0, m, 2)}; sizes.append(len(comm))
check('III-3 commutators of D_m (m = 4*3^(k-1)) fill <r^2>, sizes 2, 6, 18, 54; 4(16+144+1296+11664) = 52480 pairs', ok and sizes == [2, 6, 18, 54] and 4 * sum(m * m for m in (4, 12, 36, 108)) == 52480, sizes)
ok = True
for m in (4, 12):
    r = np.diag([np.exp(1j * np.pi / m), np.exp(-1j * np.pi / m)]); jm = np.array([[0, 1], [-1, 0]])
    ok &= np.allclose(np.linalg.matrix_power(jm, 2), np.linalg.matrix_power(r, m)) and np.allclose(np.linalg.matrix_power(r, m), -np.eye(2)) and np.allclose(jm @ r @ np.linalg.inv(jm), np.linalg.inv(r))
check('III-4 binary dihedral lift: r of angle pi/m, j^2 = r^m = -I, j r j^-1 = r^-1 (order 4m, quotient by +-I is D_m)', ok)
# ---- IV: closures in Sp4(F3)
B = np.array([[1, 1], [1, 2]]); I2 = np.eye(2, dtype=int); Z2 = np.zeros((2, 2), dtype=int)
B1 = np.block([[B, Z2], [Z2, I2]]); B2 = np.block([[I2, Z2], [Z2, B]])
K = np.eye(4, dtype=int); K[1, 2] = 1; K[3, 0] = 1        # (q1,p1,q2,p2) -> (q1, p1 + q2, q2, p2 + q1)
J = np.block([[np.array([[0, 1], [-1, 0]]), Z2], [Z2, np.array([[0, 1], [-1, 0]])]])
sym = all(((M.T @ J @ M - J) % 3 == 0).all() for M in (B1, B2, K))
def closure(gens):
    start = tuple(np.eye(4, dtype=int).flatten()); seen = {start}; frontier = [start]
    G = [np.array(g) % 3 for g in gens]
    while frontier:
        nf = []
        for x in frontier:
            X = np.array(x).reshape(4, 4)
            for g in G:
                y = tuple(((X @ g) % 3).flatten())
                if y not in seen: seen.add(y); nf.append(y)
        frontier = nf
    return seen
c12 = closure([B1, B2]); cAll = closure([B1, B2, K]); cSync = closure([B1 @ B2, K])
check('IV closures mod 3: <B1,B2> = 16, <B1,B2,K> = 51840 = |Sp4(F3)|, <B1B2,K> = 48; all generators symplectic', sym and (len(c12), len(cAll), len(cSync)) == (16, 51840, 48), (len(c12), len(cAll), len(cSync)))
# ---- V: K^(3^s) = I + 3^s N exactly; conjugates of N span sp4(F3) (dimension 10)
N = K - np.eye(4, dtype=int)
okp = all((np.linalg.matrix_power(K, 3 ** s) == np.eye(4, dtype=int) + 3 ** s * N).all() for s in range(1, 6)) and not (N @ N).any()
vecs = []
for x in cAll:
    g = np.array(x).reshape(4, 4)
    gi = np.round(np.linalg.inv(g) * round(np.linalg.det(g))).astype(int) * pow(int(round(np.linalg.det(g))) % 3, -1, 3) % 3
    vecs.append(((g @ N @ gi) % 3).flatten())
    if len(vecs) > 4000: break
def rank_mod3(Vs):
    M = np.array(Vs) % 3; r = 0; cols = M.shape[1]
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i, c] % 3), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]; M[r] = (M[r] * pow(int(M[r, c]), -1, 3)) % 3
        for i in range(len(M)):
            if i != r and M[i, c]: M[i] = (M[i] - M[i, c] * M[r]) % 3
        r += 1
    return r
rk = rank_mod3(vecs)
# every conjugate lies in sp4: X^T J + J X = 0
insp = all((((v.reshape(4, 4)).T @ J + J @ v.reshape(4, 4)) % 3 == 0).all() for v in vecs[:500])
check('V K^(3^s) = I + 3^s N exactly (N^2 = 0); conjugates of N lie in sp4(F3) and span it (rank 10); hence |G_k| = 51840 * 3^(10(k-1)) = |Sp4(Z/3^k)|', okp and rk == 10 and insp, rk)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
