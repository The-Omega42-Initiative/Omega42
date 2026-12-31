"""ΩUP-C06 (Claude): does ChatGPT's native line-area functional (XXI) select the axis grid among isotropic 3D configurations?

S(Y) = sum over the 117 lines of 4 (triangle area)^2, affine-invariant under relabelling. Unconstrained, S/(tr G)^2 -> 0 by
collapse to a line (rank 1). Here Y is centred and isotropic, Y^T Y = I (so tr G = 3): the 3D phase without collapse.
We minimise S over this Stiefel manifold from many random starts (SciPy L-BFGS on an unconstrained parametrisation,
Y = polar factor of a free 27x3 matrix after centring), and compare with the grid (normalised value 1/3)."""
import itertools, numpy as np
from scipy.optimize import minimize
pts = list(itertools.product(range(3), repeat=3)); ix = {p: i for i, p in enumerate(pts)}
lines = sorted({tuple(sorted((i, j, ix[tuple((-a - b) % 3 for a, b in zip(pts[i], pts[j]))]))) for i, j in itertools.combinations(range(27), 2)})
L = np.array(lines)
def S(Y):
    a, b, c = Y[L[:, 0]], Y[L[:, 1]], Y[L[:, 2]]
    cr = np.cross(b - a, c - a); return float(np.sum(cr * cr))          # 4 * area^2 = |cross|^2
def iso(Z):
    Z = Z - Z.mean(0); U, _, Vt = np.linalg.svd(Z, full_matrices=False); return U @ Vt
def f(z): return S(iso(z.reshape(27, 3))) / 9.0
grid = np.array([[(c + 1) % 3 - 1 for c in p] for p in pts], dtype=float)
g0 = f(grid.ravel())
rng = np.random.default_rng(42); vals = []; best = None
for trial in range(60):
    r = minimize(f, rng.normal(size=81), method='L-BFGS-B', options={'maxiter': 4000})
    vals.append(r.fun)
    if best is None or r.fun < best[0]: best = (r.fun, iso(r.x.reshape(27, 3)))
vals = np.sort(vals)
# describe the best configuration: Gram spectrum, how many lines are (nearly) straight, symmetry under AGL relabelling
Y = best[1]; cr = np.cross(Y[L[:, 1]] - Y[L[:, 0]], Y[L[:, 2]] - Y[L[:, 0]]); straight = int(np.sum(np.sum(cr * cr, 1) < 1e-8))
print('grid normalised score S/(tr G)^2 =', round(g0, 9), '(1/3 =', round(1 / 3, 9), ')')
print('60 random starts: minimum %.9f, median %.9f, maximum %.9f' % (vals[0], np.median(vals), vals[-1]))
print('lowest 10:', np.round(vals[:10], 6).tolist())
print('best configuration: straight lines %d of 117 (the grid has 49)' % straight)
print('UP-C06: grid is the minimum among isotropic configurations:', bool(vals[0] >= g0 - 1e-7), '| below the grid found:', bool(vals[0] < g0 - 1e-7))
D = np.linalg.norm(Y[:, None, :] - Y[None, :, :], axis=2); iu = np.triu_indices(27, 1)
distinct = len({tuple(np.round(y, 5)) for y in Y})
print('best configuration: minimum pairwise distance %.2e, distinct positions %d of 27 (near-collision: two points approach each other)' % (D[iu].min(), distinct))
# is the grid a critical point on the isotropic manifold?  numerical gradient of f at the grid in the free parametrisation
z0 = grid.ravel() / np.sqrt(18); h = 1e-6
gr = np.array([(f(z0 + h * e) - f(z0 - h * e)) / (2 * h) for e in np.eye(81)])
Hs = np.array([[(f(z0 + h * (e1 + e2)) - f(z0 + h * (e1 - e2)) - f(z0 - h * (e1 - e2)) + f(z0 - h * (e1 + e2))) / (4 * h * h) for e2 in np.eye(81)] for e1 in np.eye(81)]) if False else None
print('gradient norm at the grid on the isotropic manifold: %.2e (critical point: %s)' % (np.linalg.norm(gr), np.linalg.norm(gr) < 1e-5))
# second-order: random isotropic injective perturbations of the grid
rs = np.random.default_rng(1); dv = [f(z0 + 1e-3 * rs.normal(size=81)) - g0 for _ in range(400)]
print('400 small random perturbations: value change min %.3e, max %.3e (grid is a local minimum among nearby configurations: %s)' % (min(dv), max(dv), min(dv) > -1e-12))
