"""Verification, tranche 10: Domain Zero XVII-XXI (proposal/instruments-of-being 361e12b), independent reimplementation.
ChatGPT's instruments osl_dimensional_constraint, osl_spectral_selection, osl_line_selection and osl_line_area were also
run, normal and with -O; all exit 0 and print the reported values."""
import itertools, math, numpy as np
from fractions import Fraction as Fr
out = []
def rep(src, s, v, ev=''): out.append((src, s, v, ev))
ok_ = lambda c: 'ACCEPTED' if c else 'DECLINED'
pts = list(itertools.product(range(3), repeat=3)); ix = {p: i for i, p in enumerate(pts)}
X = np.array(pts, dtype=float); Xc = X - X.mean(0)
E = list(itertools.combinations(range(27), 2))
J = np.zeros((351, 81))
for n, (a, b) in enumerate(E): d = X[a] - X[b]; J[n, 3*a:3*a+3] = 2 * d; J[n, 3*b:3*b+3] = -2 * d
rep('XVII', 'squared-distance Jacobian of {0,1,2}^3 has rank 75; centered X^T X = 18 I; codimension 276 = 24*23/2', ok_(np.linalg.matrix_rank(J) == 75 and np.allclose(Xc.T @ Xc, 18 * np.eye(3)) and 351 - 75 == 276 == 24 * 23 // 2), '')
# XVIII: translation-invariant real symmetric centered Gram matrices have even rank; tribonacci fixed space
rng = np.random.default_rng(0); even = True
for _ in range(200):
    f = {p: 0.0 for p in pts}
    for p in pts:                               # symmetric kernel f(p) = f(-p), random sparse support
        if rng.random() < .2: v = rng.normal(); f[p] = v; f[tuple((-c) % 3 for c in p)] = v
    G = np.array([[f[tuple((a - b) % 3 for a, b in zip(pts[i], pts[j]))] for j in range(27)] for i in range(27)])
    H = np.eye(27) - 1 / 27; G = H @ G @ H
    r = np.linalg.matrix_rank(G, tol=1e-9); even &= r % 2 == 0
T3 = [[0, 1, 0], [0, 0, 1], [1, 1, 1]]
perm = [ix[tuple(sum(T3[i][j] * p[j] for j in range(3)) % 3 for i in range(3))] for p in pts]
Pm = np.zeros((27, 27)); Pm[perm, range(27)] = 1; H = np.eye(27) - 1 / 27
fixdim = int(round(np.trace(H @ sum(np.linalg.matrix_power(Pm, k) for k in range(13)) / 13)))
rep('XVIII', 'translation-invariant centered Gram matrices have even rank (conjugate characters pair); tribonacci has a 2-dimensional fixed space on centered fields', ok_(even and fixdim == 2), '200 random symmetric translation-invariant kernels; fixed dimension = orbits - 1 = %d' % fixdim)
# XIX thresholds
k1, k2 = Fr(1, 12), Fr(1, 6)
E_ = lambda r, k: Fr(1, r) + k * r
mid = Fr(1, 8)
rep('XIX', 'min tr(G^2) at rank r and trace 1 is 1/r; with E = tr G^2 + k rank, rank 3 is the unique minimum iff 1/12 < k < 1/6', ok_(min(range(1, 27), key=lambda r: E_(r, mid)) == 3 and E_(2, k2) == E_(3, k2) and E_(3, k1) == E_(4, k1)),
    'exact rationals; ties at the endpoints, as stated (Cauchy-Schwarz gives tr G^2 >= (tr G)^2/r)')
# XX: point-line incidence
lines = sorted({frozenset((i, j, ix[tuple((-a - b) % 3 for a, b in zip(pts[i], pts[j]))])) for i, j in E}, key=sorted)
C = np.zeros((117, 27))
for m, l in enumerate(lines):
    for p in l: C[m, p] = 1
rep('XX', 'line incidence C^T C = 12 I + J; the sum of squared line sums is 12 tr G for centered configurations', ok_(np.allclose(C.T @ C, 12 * np.eye(27) + 1) and np.isclose(np.sum((C @ Xc) ** 2), 12 * np.trace(Xc @ Xc.T))),
    'each point on 13 lines, each pair on one line; the functional sees only the trace, so it cannot orient')
# XXI: line area score
def score(Y):
    s = 0.0
    for l in lines:
        a, b, c = (Y[p] for p in sorted(l)); s += 4 * (np.linalg.norm(np.cross(b - a, c - a)) / 2) ** 2
    return s
grid = np.array([[(c + 1) % 3 - 1 for c in p] for p in pts], dtype=float)
sw = grid.copy(); corner = ix[(1, 1, 1)]; center = ix[(0, 0, 0)]; sw[[corner, center]] = sw[[center, corner]]
GLs = [M for M in itertools.product(range(3), repeat=9) if round(np.linalg.det(np.array(M).reshape(3, 3))) % 3]
inv_ok = True
for M in GLs[::97][:60]:
    Mm = np.array(M).reshape(3, 3)
    for t in pts[::5]:
        g = [ix[tuple((Mm @ np.array(p) + np.array(t)) % 3)] for p in pts]; inv_ok &= np.isclose(score(grid[g]), score(grid))
rep('XXI', 'line-area score: grid 972, corner-centre swap 1134; normalized by (tr G)^2 = 2916: 1/3 and 7/18; invariant under relabelling by affine maps', ok_(np.isclose(score(grid), 972) and np.isclose(score(sw), 1134) and inv_ok and np.isclose(np.trace(grid.T @ grid) ** 2, 2916)),
    '360 affine relabellings sampled; the score sums over the 117 lines, which affine maps permute')
for r in out: print(' | '.join(r))
print('TRANCHE 10: %d entries; ACCEPTED %d, DECLINED %d' % (len(out), sum(r[2] == 'ACCEPTED' for r in out), sum(r[2] == 'DECLINED' for r in out)))
