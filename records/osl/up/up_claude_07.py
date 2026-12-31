"""ΩUP-C07 (Claude): the landscape of ChatGPT's combined functional (XXV) and the symmetry of its minima.

E(X) = tr(G^2) + 3/7 + eta * sum_lines |cross|^2 + mu * R,  R = -mean log(13 d^2),  X centred, |X| = 1, G = X^T X,
eta = 0.03, mu = 0.001 (ChatGPT's parameters). Independent implementation (energy only; gradients by SciPy's numerical
differentiation are avoided: we use an analytic gradient written here from scratch and check it against differences).
Questions: (1) does E have a unique minimum up to rotation and affine relabelling? (2) what symmetry does it have?
(3) is the grid phase (48 symmetries) a minimum or a saddle?"""
import itertools, numpy as np
from scipy.optimize import minimize
pts = list(itertools.product(range(3), repeat=3)); ix = {p: i for i, p in enumerate(pts)}
I, Jx = np.array(list(itertools.combinations(range(27), 2))).T
L = np.array(sorted({tuple(sorted((i, j, ix[tuple((-a - b) % 3 for a, b in zip(pts[i], pts[j]))]))) for i, j in zip(I, Jx)}))
ETA, MU = 0.03, 0.001
grid = np.array([[(c + 1) % 3 - 1 for c in p] for p in pts], dtype=float)
def norm(z):
    X = z.reshape(27, 3); X = X - X.mean(0); return X / np.linalg.norm(X)
def energy(X):
    G = X.T @ X; a, b, c = X[L[:, 0]], X[L[:, 1]], X[L[:, 2]]; cr = np.cross(b - a, c - a)
    ds = np.sum((X[I] - X[Jx]) ** 2, 1)
    return np.sum(G * G) + 3 / 7 + ETA * np.sum(cr * cr) - MU * np.mean(np.log(13 * ds))
def grad(X):                                     # gradient of energy(X) in the unconstrained 81 coordinates of X
    G = X.T @ X; g = 4 * X @ G
    a, b, c = X[L[:, 0]], X[L[:, 1]], X[L[:, 2]]; u, v = b - a, c - a; cr = np.cross(u, v)
    gu = 2 * np.cross(v, cr); gv = 2 * np.cross(cr, u)
    np.add.at(g, L[:, 1], ETA * gu); np.add.at(g, L[:, 2], ETA * gv); np.add.at(g, L[:, 0], -ETA * (gu + gv))
    d = X[I] - X[Jx]; ds = np.sum(d * d, 1); f = -2 * MU / len(I) * d / ds[:, None]
    np.add.at(g, I, f); np.add.at(g, Jx, -f); return g
def f(z):
    X = z.reshape(27, 3); m = X.mean(0); Xc = X - m; n = np.linalg.norm(Xc); Y = Xc / n
    ds = np.sum((Y[I] - Y[Jx]) ** 2, 1)
    if ds.min() <= 0: return np.inf, np.zeros_like(z)
    g = grad(Y); g = (g - Y * np.sum(g * Y)) / n; g -= g.mean(0)
    return energy(Y), g.ravel()
def relax(z0):
    r = minimize(f, z0, jac=True, method='L-BFGS-B', options={'maxiter': 5000, 'gtol': 1e-11, 'ftol': 1e-16}); return r.fun, norm(r.x)
def hess_inertia(X, h=1e-5):
    z = X.ravel(); H = np.column_stack([(f(z + h * e)[1] - f(z - h * e)[1]) / (2 * h) for e in np.eye(81)]); H = (H + H.T) / 2
    from scipy.linalg import null_space
    Q = null_space(np.vstack([np.tile(np.eye(3), (1, 27)), z])); w = np.linalg.eigvalsh(Q.T @ H @ Q)
    return int(sum(w > 1e-5)), int(sum(w < -1e-5)), int(sum(abs(w) <= 1e-5)), w
# symmetry: affine relabellings that act as isometries of a configuration
GL = [M for M in itertools.product(range(3), repeat=9) if round(np.linalg.det(np.array(M).reshape(3, 3))) % 3]
AGL = []
for M in GL:
    Mm = np.array(M).reshape(3, 3); lin = [tuple(Mm @ np.array(p) % 3) for p in pts]
    for t in pts: AGL.append(np.array([ix[tuple((np.array(l) + np.array(t)) % 3)] for l in lin]))
AGL = np.array(AGL)
def symmetry(X, tol=1e-6):
    D = np.sum((X[:, None] - X[None]) ** 2, 2); return int(sum(np.abs(D[g][:, g] - D).max() < tol for g in AGL))
if __name__ == '__main__':
    rng = np.random.default_rng(0)
    z = rng.normal(size=81); v = rng.normal(size=81); h = 1e-6
    fd = (f(z + h * v)[0] - f(z - h * v)[0]) / (2 * h)
    grad_ok = abs(fd - f(z)[1] @ v) < 1e-6
    eA, XA = relax(grid.ravel())
    inA = hess_inertia(XA)
    starts = [relax(rng.normal(size=81)) for _ in range(40)]
    es = np.array([e for e, _ in starts]); order = np.argsort(es); eB, XB = starts[order[0]]
    levels = np.unique(np.round(es, 9))
    inB = hess_inertia(XB)
    print('gradient check', grad_ok)
    print('grid start: E = %.13f, symmetry %d, Hessian inertia (+,-,0) = %s, lowest %s' % (eA, symmetry(XA), inA[:3], np.round(inA[3][:5], 6).tolist()))
    print('40 random starts: %d distinct energy levels; lowest five %s' % (len(levels), levels[:5].tolist()))
    print('lowest: E = %.13f, symmetry %d, Hessian inertia %s, Gram eigenvalues %s, min d^2 %.3e' % (eB, symmetry(XB), inB[:3], np.round(np.linalg.eigvalsh(XB.T @ XB), 6).tolist(), np.min(np.sum((XB[I] - XB[Jx]) ** 2, 1))))
    hits = int(sum(abs(es - eB) < 1e-9))
    print('starts reaching the lowest level: %d of 40' % hits)
    print('UP-C07 summary | grid-phase saddle: %s | lowest below grid phase: %s | lowest symmetry: %d | unique lowest level hit by >1 start: %s' % (inA[1] > 0, eB < eA - 1e-9, symmetry(XB), hits > 1))
