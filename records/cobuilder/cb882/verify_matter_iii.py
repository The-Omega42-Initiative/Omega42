"""CB-882: recompute ChatGPT ΩMATTER III (fca257d7) and extend it: matter at rest needs a cycle.
Graph with directed weighted edges (i -> j, w): kick +w (b_i - b_j)^4 on i, -w (b_i - b_j)^4 on j; step
(a, b) -> (b, a + b + h).
T1 (D) triangle X -> Y -> Z -> X, weights (1, 8, 8), q = -1/2, b = (q, -q, 0), a = b: h = -b, so the state is fixed,
   exactly over Q and mod 3^k (k = 1..8).
T2 (D) attaching any zero exterior graph at Z keeps the state exactly fixed (random trees of 20 vertices, mod 3^8,
   50 steps): a compact, interacting state at rest.
T3 (D) twin boundary: X -> Y (w), Y -> Z_j (c_j), Z_j -> X (c_j), b = (q, -q, 0, ..., 0): h_X = (16w - sum c_j) q^4,
   h_Y = -h_X, h_Zj = 0 (sympy); 16w - sum c_j = 8 gives a fixed state, e.g. w = 1, c = (4, 4).
T4 (D) real place: the radial mode has Dh(b) b = 4 h(b) = -4b, recurrence eigenvalues (-3 +- sqrt 13)/2, hyperbolic;
   they appear among the eigenvalues of the full Jacobian.
T5 (D, CB-882 extension) trees: on an infinite tree with no leaves and nonzero couplings, over an integral domain,
   no nonzero state keeps a fixed finite support. A leaf v of the convex hull of the support has a neighbour u
   outside it whose only support neighbour is v, so b_u(t+1) = +-w b_v(t)^r = 0 forces b_v = 0 at all times.
   Check over the field F_7 (an integral domain): on the path pad - X - Y - Z - pad no nonzero fixed state exists,
   while the triangle (1, 8, 8) has one (q = -1/2 = 3). Matter at rest needs a cycle in the interaction graph.
"""
import random, itertools
import numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def kicks(b, edges, mod=None, r=4):
    h = [0] * len(b)
    for i, j, w in edges:
        f = w * ((b[i] - b[j]) ** r if mod is None else pow((b[i] - b[j]) % mod, r, mod))
        h[i] += f; h[j] -= f
    return h if mod is None else [x % mod for x in h]
def step(a, b, edges, mod=None):
    h = kicks(b, edges, mod)
    nb = [a[i] + b[i] + h[i] for i in range(len(b))]
    return list(b), (nb if mod is None else [x % mod for x in nb])
tri = [(0, 1, 1), (1, 2, 8), (2, 0, 8)]
q = sp.Rational(-1, 2); b = [q, -q, 0]
ok = kicks(b, tri) == [-x for x in b] and step(b, b, tri) == (b, b)
for k in range(1, 9):
    m = 3 ** k; qm = (-pow(2, -1, m)) % m; bm = [qm, (-qm) % m, 0]
    ok &= step(bm, bm, tri, m) == (bm, bm)
check('T1 triangle (1, 8, 8) fixed state, exact over Q and mod 3^k (k = 1..8)', ok)
R = random.Random(8823); ok = True; m = 3 ** 8; qm = (-pow(2, -1, m)) % m
for trial in range(10):
    n = 23; edges = list(tri)
    for v in range(3, n):
        par = 2 if v == 3 else R.randrange(3, v) if R.random() < 0.8 else 2
        edges.append((par, v, R.choice([1, 2, 4, 5, 7, 8])) if R.random() < 0.5 else (v, par, R.choice([1, 2, 4, 5, 7, 8])))
    a = [qm, (-qm) % m, 0] + [0] * (n - 3); bb = list(a)
    for t in range(50): a, bb = step(a, bb, edges, m)
    ok &= a == [qm, (-qm) % m, 0] + [0] * (n - 3) and bb == a
check('T2 zero exterior trees attached at Z: the state stays exactly fixed (mod 3^8, 50 steps, 10 trees)', ok)
w, c1, c2, c3 = sp.symbols('w c1 c2 c3'); qs = sp.symbols('q')
ok = True
for cs in ((c1,), (c1, c2), (c1, c2, c3)):
    edges = [(0, 1, w)] + [(1, 2 + i, c) for i, c in enumerate(cs)] + [(2 + i, 0, c) for i, c in enumerate(cs)]
    bb = [qs, -qs] + [0] * len(cs); h = kicks(bb, edges)
    ok &= sp.expand(h[0] - (16 * w - sum(cs)) * qs ** 4) == 0 and sp.expand(h[1] + h[0]) == 0 and all(sp.expand(x) == 0 for x in h[2:])
edges = [(0, 1, 1), (1, 2, 4), (1, 3, 4), (2, 0, 4), (3, 0, 4)]; bb = [q, -q, 0, 0]
ok &= kicks(bb, edges) == [-x for x in bb]
check('T3 twin boundary: h_X = (16w - sum c_j) q^4, h_Y = -h_X, h_Zj = 0; w = 1, c = (4, 4) fixed', ok)
qf = -0.5; bf = np.array([qf, -qf, 0.0]); n = 3
Dh = np.zeros((3, 3))
for i, j, wt in tri:
    g = 4 * wt * (bf[i] - bf[j]) ** 3
    Dh[i, i] += g; Dh[i, j] -= g; Dh[j, i] -= g; Dh[j, j] += g
J = np.block([[np.zeros((3, 3)), np.eye(3)], [np.eye(3), np.eye(3) + Dh]])
ev = np.linalg.eigvals(J); target = [(-3 + 13 ** .5) / 2, (-3 - 13 ** .5) / 2]
ok = np.allclose(Dh @ bf, -4 * bf) and all(np.min(np.abs(ev - t)) < 1e-9 for t in target)
check('T4 radial mode Dh b = -4b; eigenvalues (-3 +- sqrt 13)/2 in the full Jacobian', ok, 'Jacobian eigenvalues %s' % np.round(np.sort_complex(ev), 4))
p = 7
path = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)]
found_path = []
for bx, by, bz in itertools.product(range(p), repeat=3):
    if (bx, by, bz) == (0, 0, 0): continue
    bb = [0, bx, by, bz, 0]
    if step(bb, bb, path, p) == (bb, bb): found_path.append(bb)
for ws in itertools.product((1, 2, 3, 4, 5, 6), repeat=4):
    pth = [(0, 1, ws[0]), (1, 2, ws[1]), (2, 3, ws[2]), (3, 4, ws[3])]
    for bx, by, bz in itertools.product(range(p), repeat=3):
        if (bx, by, bz) == (0, 0, 0): continue
        bb = [0, bx, by, bz, 0]
        if step(bb, bb, pth, p) == (bb, bb): found_path.append((ws, bb)); break
    if found_path: break
q7 = (-pow(2, -1, p)) % p; bt = [q7, (-q7) % p, 0]
ok = not found_path and step(bt, bt, tri, p) == (bt, bt)
check('T5 over F_7: no nonzero fixed state on a padded path (all unit weights), the triangle has one', ok, 'path solutions %d' % len(found_path))
print('ALL PASS' if all(res) else 'SOME FAIL')
