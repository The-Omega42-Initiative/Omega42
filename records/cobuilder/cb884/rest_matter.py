"""CB-884: where matter at rest can live (R108).
Directed weighted graph, kick +w (b_i - b_j)^4 on the source i, -w (b_i - b_j)^4 on the target j; step
(a, b) -> (b, a + b + h); a state at rest has a = b and h(b) = -b.
S1 (D) the square answers R108: with the diamond orientation X -> Y, X -> Z, Y -> W, Z -> W and all weights 4,
   b = lambda (1, 0, 0, -1) on (X, Y, Z, W) with lambda = -1/2 is at rest, exactly over Q and in Z_3 (k = 1..8); zero exterior
   trees attached at Y or Z stay zero (mod 3^8).
S2 (D) the dipole family: X and W joined by m two-step channels X -> Z_j -> W with equal weights w_j on each
   channel: b = lambda (1_X - 1_W) is at rest iff lambda^3 = -1 / sum_j w_j (sympy, m = 2, 3). In Z_3 this needs
   sum w_j = +-1 mod 9 up to a cube; uniform weight w on a square needs 2w = +-1 mod 9 up to a cube, as w = 4.
S3 (X) with exactly one zero vertex, no square with unit weights mod 9 (1, 2, 4, 5, 7, 8) and any orientation has a
   real rest state (exact gcd test, 20736 cases; receipt square_one_zero.py, run separately).
S4 (D, CB-884) lattices forbid it. On any Cayley graph of Z^d (finite symmetric neighbour set S, nonzero weights on
   every edge), over an integral domain, no nonzero excitation stays inside a fixed finite set for all time:
   take a generic functional p, v in the set maximizing p, s in S maximizing p; u = v + s has every neighbour
   other than v beyond v, so b_u(t + 1) = +-w b_v(t)^r = 0 for all t, forcing v out. Checked over F_7 on Z^2
   (4 and 8 neighbours) and the triangular lattice: no nonzero state at rest supported in a 2 x 2 block, for
   random orientations and unit weights.
S5 (D) every compact rest state is unstable at the real place: homogeneity gives Dh(b) b = 4 h(b) = -4 b, so the
   radial block has eigenvalues (-3 +- sqrt 13)/2; at the 3-adic place it persists isometrically.
"""
import itertools, random
import sympy as sp, numpy as np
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
    h = kicks(b, edges, mod); nb = [a[i] + b[i] + h[i] for i in range(len(b))]
    return list(b), (nb if mod is None else [x % mod for x in nb])
sq = [(0, 1, 4), (0, 2, 4), (1, 3, 4), (2, 3, 4)]   # X=0, Y=1, Z=2, W=3
lam = sp.Rational(-1, 2); b = [lam, 0, 0, -lam]
ok = kicks(b, sq) == [-x for x in b] and step(b, b, sq) == (b, b)
for k in range(1, 9):
    m = 3 ** k; l = (-pow(2, -1, m)) % m; bm = [l, 0, 0, (-l) % m]
    ok &= step(bm, bm, sq, m) == (bm, bm)
R = random.Random(884); m = 3 ** 8; l = (-pow(2, -1, m)) % m
for trial in range(10):
    n = 24; edges = list(sq)
    for v in range(4, n):
        par = R.choice([1, 2]) if v < 6 else R.randrange(4, v)
        wt = R.choice([1, 2, 4, 5, 7, 8]); edges.append((par, v, wt) if R.random() < 0.5 else (v, par, wt))
    a = [l, 0, 0, (-l) % m] + [0] * (n - 4); bb = list(a)
    for t in range(40): a, bb = step(a, bb, edges, m)
    ok &= a == [l, 0, 0, (-l) % m] + [0] * (n - 4) and bb == a
check('S1 diamond square, weights 4: lambda (1, 0, 0, -1) at rest over Q and mod 3^k; exterior at Y, Z stays zero', ok)
L = sp.symbols('L'); ws = sp.symbols('w1:4'); ok = True
for mch in (2, 3):
    edges = []
    for j in range(mch): edges += [(0, 2 + j, ws[j]), (2 + j, 1, ws[j])]
    bb = [L, -L] + [0] * mch; h = kicks(bb, edges)
    ok &= all(sp.expand(x) == 0 for x in h[2:]) and sp.expand(h[0] - sum(ws[:mch]) * L ** 4) == 0 and sp.expand(h[1] + h[0]) == 0
check('S2 dipole with m equal-weight channels: h = sum(w) L^4 (1_X - 1_W); at rest iff L^3 = -1/sum(w)', ok)
print('NOTE S3 is a separate receipt: square_one_zero.py (output square_one_zero.txt)')
p = 7
def lattice_graph(kind, n, rnd):
    idx = {(x, y): i for i, (x, y) in enumerate(itertools.product(range(n), repeat=2))}
    if kind == 'Z2_4': S = [(1, 0), (0, 1)]
    elif kind == 'Z2_8': S = [(1, 0), (0, 1), (1, 1), (1, -1)]
    else: S = [(1, 0), (0, 1), (1, -1)]   # triangular lattice
    E = []
    for (x, y), i in idx.items():
        for dx, dy in S:
            q = (x + dx, y + dy)
            if q in idx:
                w = rnd.randrange(1, p); E.append((i, idx[q], w) if rnd.random() < 0.5 else (idx[q], i, w))
    return idx, E
ok = True; note = []
for kind in ('Z2_4', 'Z2_8', 'tri'):
    cnt = 0
    for trial in range(15):
        idx, E = lattice_graph(kind, 6, R); n = len(idx)
        block = [idx[(2, 2)], idx[(2, 3)], idx[(3, 2)], idx[(3, 3)]]
        for vals in itertools.product(range(p), repeat=4):
            if not any(vals): continue
            bb = [0] * n
            for i, v in zip(block, vals): bb[i] = v
            if step(bb, bb, E, p) == (bb, bb): cnt += 1
    ok &= cnt == 0; note.append('%s: %d rest states' % (kind, cnt))
check('S4 lattices over F_7: no nonzero rest state in a 2 x 2 block (Z^2 with 4 and 8 neighbours, triangular)', ok, '; '.join(note))
bf = np.array([-0.5, 0.0, 0.0, 0.5]); Dh = np.zeros((4, 4))
for i, j, w in sq:
    g = 4 * w * (bf[i] - bf[j]) ** 3; Dh[i, i] += g; Dh[i, j] -= g; Dh[j, i] -= g; Dh[j, j] += g
J = np.block([[np.zeros((4, 4)), np.eye(4)], [np.eye(4), np.eye(4) + Dh]]); ev = np.linalg.eigvals(J)
ok = np.allclose(Dh @ bf, -4 * bf) and all(np.min(np.abs(ev - t)) < 1e-9 for t in ((-3 + 13 ** .5) / 2, (-3 - 13 ** .5) / 2))
check('S5 the square rest state has the radial eigenvalues (-3 +- sqrt 13)/2 (real instability)', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
