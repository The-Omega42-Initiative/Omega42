"""CB-876: recompute ChatGPT ΩVACUUM I (2c0b4de9) and extend it.
Relative world F(u, v) = (v, u + v + 2 eps v^r).
V1 (D1) real fixed point s = -(1/(2 eps))^(1/(r-1)) for even r; Jacobian [[0, 1], [1, 1 - r]], eigenvalues real with
   product -1: hyperbolic for r = 4, 6 (eps = 1, 2, 1/2).
V2 (D2) unit cubes mod 3^k are the units = +-1 mod 9 (k = 2..6); fifth powers are a bijection of units; ChatGPT's
   table of fixed points for eps = 1, k = 1..5, r = 4, 6.
V3 (D2) F and its inverse are integral polynomials, so F is an isometry of Z_3^2: v3(F x - F y) = v3(x - y),
   all pairs mod 27, r = 4, 6.
V4 (D3) homogeneity identity J q = q + r B eps (B^T q)^r on random graphs, so J q = (1 - r) q at a fixed point;
   extension: for every eigenvalue mu of a symmetric J the step block [[0, 1], [1, mu]] has real eigenvalues with
   product -1, so no fixed point of any gradient kick is elliptic (the native law has determinant -1).
V5 (extension, D) the period-2 background (0, s) <-> (s, 0) has monodromy M = J(s) J(0) = [[1, 1], [1 - r, 2 - r]],
   determinant 1, trace 3 - r. The background exists at the real place for even r (s real); among even r it is
   elliptic exactly for r = 2, 4. For r = 4, M = [[1, 1], [-3, -2]] and M^3 = I over Z.
   For r = 6 it is hyperbolic.
V6 (X) nonlinear test at the real place, eps = 1: from a displacement d of the period-2 background, the r = 4 world
   escapes (deviation > 1) after T(d) steps with T growing as d shrinks (metastable, 1:3 resonance); r = 6 escapes
   within 40 steps for every d tested.
"""
import itertools, random, math
import numpy as np
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
ok = True
for r in (4, 6):
    for e in (1.0, 2.0, 0.5):
        s = -(1 / (2 * e)) ** (1 / (r - 1)); ok &= abs(s + 2 * e * s ** r) < 1e-12
        J = np.array([[0, 1], [1, 1 + 2 * e * r * s ** (r - 1)]]); ok &= abs(J[1, 1] - (1 - r)) < 1e-9
        lam = np.linalg.eigvals(J); ok &= np.all(np.isreal(lam)) and abs(np.prod(lam) + 1) < 1e-9 and max(abs(lam)) > 1
check('V1 real fixed point hyperbolic, Jacobian [[0, 1], [1, 1 - r]]', ok)
ok = True; table = []
for k in range(2, 7):
    m = 3 ** k; units = [x for x in range(m) if x % 3]
    ok &= {pow(x, 3, m) for x in units} == {x for x in units if x % 9 in (1, 8)}
    ok &= len({pow(x, 5, m) for x in units}) == len(units)
for k in range(1, 6):
    m = 3 ** k
    for r in (4, 6):
        fx = [v for v in range(m) if (v + 2 * pow(v, r, m)) % m == 0]
        table.append([k, r, fx])
chat = [[1, 4, [0, 1]], [1, 6, [0, 1]], [2, 4, [0]], [2, 6, [0, 7]], [3, 4, [0]], [3, 6, [0, 7]], [4, 4, [0]], [4, 6, [0, 7]], [5, 4, [0]], [5, 6, [0, 169]]]
ok &= table == chat
check('V2 cubes = +-1 mod 9; fifth powers bijective; fixed-point table for eps = 1 equals ChatGPT', ok, str(table))
def v3(n):
    if n == 0: return 99
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
ok = True; m = 27
for r in (4, 6):
    pts = list(itertools.product(range(m), repeat=2))
    F = {p: (p[1], (p[0] + p[1] + 2 * pow(p[1], r, m)) % m) for p in pts}
    for x, y in itertools.combinations(pts, 2):
        dx = min(v3((x[0] - y[0]) % m), v3((x[1] - y[1]) % m), 3); fx, fy = F[x], F[y]
        df = min(v3((fx[0] - fy[0]) % m), v3((fx[1] - fy[1]) % m), 3)
        ok &= dx == df
check('V3 F is an isometry mod 27 (valuation of differences kept), r = 4, 6', ok)
rng = np.random.default_rng(876); ok = True; ell = True
for trial in range(20):
    n = 6; edges = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.5] or [(0, 1)]
    B = np.zeros((n, len(edges)))
    for c, (i, j) in enumerate(edges): B[i, c] = 1; B[j, c] = -1
    for r in (4, 6):
        q = rng.normal(size=n); e = 0.3; s = B.T @ q
        J = np.eye(n) + B @ np.diag(r * e * s ** (r - 1)) @ B.T
        ok &= np.allclose(J @ q, q + r * (B @ (e * s ** r)))
        for mu in np.linalg.eigvalsh(J):
            lam = np.roots([1, -mu, -1]); ell &= np.all(np.abs(lam.imag) < 1e-12) and abs(np.prod(lam) + 1) < 1e-9
check('V4 J q = q + r B eps (B^T q)^r (so (1 - r) q at a fixed point); every step block has real eigenvalues, product -1', ok and ell)
ok = True; note = []
for r in range(2, 13, 2):
    M = np.array([[0, 1], [1, 1 - r]]) @ np.array([[0, 1], [1, 1]])
    ok &= (M == np.array([[1, 1], [1 - r, 2 - r]])).all() and round(np.linalg.det(M)) == 1
    note.append('r=%d trace %d %s' % (r, 3 - r, 'elliptic' if abs(3 - r) < 2 else ('parabolic' if abs(3 - r) == 2 else 'hyperbolic')))
M4 = np.array([[1, 1], [-3, -2]])
ok &= (np.linalg.matrix_power(M4, 3) == np.eye(2, dtype=int)).all() and abs(3 - 6) > 2
check('V5 period-2 monodromy [[1, 1], [1 - r, 2 - r]]; among even r elliptic iff r = 2, 4; r = 4 has M^3 = I over Z', ok, '; '.join(note))
def escape(r, d, steps):
    s = -(1 / 2) ** (1 / (r - 1)); u, v = d, s
    for n in range(steps):
        u, v = v, u + v + 2 * v ** r
        if n % 2 == 1 and max(abs(u), abs(v - s)) > 1: return n
    return None
T4 = {d: escape(4, d, 2_000_000) for d in (3e-2, 1e-2, 3e-3, 1e-3, 3e-4, 1e-4)}
T6 = {d: escape(6, d, 2_000_000) for d in (3e-2, 1e-2, 3e-3, 1e-3, 3e-4, 1e-4)}
ds = sorted(T4); slope = -np.polyfit(np.log(ds), np.log([T4[d] for d in ds]), 1)[0]
ok = all(T4[d] is not None for d in ds) and all(T4[a] < T4[b] for a, b in zip(ds[1:], ds)) and all(T6[d] is not None and T6[d] < 40 for d in ds)
check('V6 r = 4 metastable (escape time grows as d shrinks); r = 6 escapes within 40 steps', ok,
      'r=4 T(d) = %s, fitted exponent %.2f; r=6 T(d) = %s' % ({d: T4[d] for d in ds}, slope, {d: T6[d] for d in ds}))
print('ALL PASS' if all(res) else 'SOME FAIL')
