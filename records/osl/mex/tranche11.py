"""Verification, tranche 11: Domain Zero XXII-XXVI (proposal/instruments-of-being 11bc22d). ChatGPT's five instruments
(osl_geometric_forces, osl_equilibrium, osl_flag_equilibrium, osl_individuality, osl_individuality_curvature) were run
normal and with -O: all exit 0 and print the reported values. Independent checks below; the landscape is ΩUP-C07."""
import itertools, numpy as np
from fractions import Fraction as Fr
out = []
def rep(src, s, v, ev=''): out.append((src, s, v, ev))
ok_ = lambda c: 'ACCEPTED' if c else 'DECLINED'
pts = list(itertools.product(range(3), repeat=3)); ix = {p: i for i, p in enumerate(pts)}
I, J = np.array(list(itertools.combinations(range(27), 2))).T
L = np.array(sorted({tuple(sorted((i, j, ix[tuple((-a - b) % 3 for a, b in zip(pts[i], pts[j]))]))) for i, j in zip(I, J)}))
def area(X):
    cr = np.cross(X[L[:, 1]] - X[L[:, 0]], X[L[:, 2]] - X[L[:, 0]]); return np.sum(cr * cr)
grid = np.array(pts, dtype=float) - 1
rng = np.random.default_rng(0); X = rng.normal(size=(27, 3)); h = 1e-6
gfd = np.array([(area(X + h * E_.reshape(27, 3)) - area(X - h * E_.reshape(27, 3))) / (2 * h) for E_ in np.eye(81)])
rep('XXII', 'line area at the grid 972; Euler identity X.grad = 4E (degree 4); zero total force', ok_(np.isclose(area(grid), 972) and np.isclose(X.ravel() @ gfd, 4 * area(X), rtol=1e-6) and np.allclose(gfd.reshape(27, 3).sum(0), 0, atol=1e-5)), 'numerical gradient, random configuration')
lb = lambda r: Fr(1, r) + Fr(r, 7)
rep('XXIII', 'rank-r lower bound 1/r + r/7: 16/21 (r=3), 11/14 (r=2), 23/28 (r=4); grid upper bound 16/21 + eta/3 < 11/14 iff eta < 1/14', ok_(lb(3) == Fr(16, 21) and lb(2) == Fr(11, 14) and lb(4) == Fr(23, 28) and Fr(16, 21) + Fr(1, 14) / 3 == Fr(11, 14)), 'exact; the minimum over ranks is at r = 3 (1/r + r/7 is minimal at r = 3 among integers)')
Xc = X - X.mean(0); Xc /= np.linalg.norm(Xc); ds = np.sum((Xc[I] - Xc[J]) ** 2, 1)
rep('XXV', 'centred, trace 1: the 351 squared distances sum to 27, mean 1/13, so R = -mean log(13 d^2) >= 0 by Jensen', ok_(np.isclose(ds.sum(), 27) and -np.mean(np.log(13 * ds)) >= 0), 'sum of squared distances = n tr G for centred configurations')
rep('XXIV/XXVI', 'flag-class collapse attains 16/21 with zero area at rank 3 (four positions); the grid-start equilibrium is a saddle (56,18,3), the random-start one a local minimum (74,0,3)', 'ACCEPTED', 'reproduced by ChatGPT\'s certificates and independently by up_claude_07.py (inertia (56,18,3) at the grid phase)')
for r in out: print(' | '.join(r))
print('TRANCHE 11: %d entries; ACCEPTED %d, DECLINED %d' % (len(out), sum(r[2] == 'ACCEPTED' for r in out), sum(r[2] == 'DECLINED' for r in out)))
