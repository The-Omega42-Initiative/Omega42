"""ΩUP-C08 (Claude): the 48-symmetric sector of ChatGPT's combined functional.

A configuration fixed by the 48 grid symmetries (signed permutations acting on labels and on R^3 together) has the
centre at 0, the 6 face points at a(+-e_i), the 12 edge points at b(+-e_i +- e_j), the 8 corners at c(+-1,+-1,+-1):
the stabiliser of each label forces these directions. After centring and normalisation |X| = 1 the sector is
two-dimensional. We minimise E there, compare with the glassy minimum of UP-C07 (0.7631378378), and compute the full
Hessian at the sector minimum to see whether symmetry is stable once imposed."""
import itertools, os, sys, numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import up_claude_07 as c7          # reuses the independent energy, gradient, Hessian and symmetry code (runs its own checks on import)
pts = c7.pts
lab = np.array([[(c + 1) % 3 - 1 for c in p] for p in pts], dtype=float)      # balanced coordinates of each label
shell = (lab != 0).sum(1)
def sector(abc):
    a, b, c = abc
    X = lab / np.maximum(np.linalg.norm(lab, axis=1, keepdims=True), 1e-300) * np.array([0, a, b, c])[shell][:, None]
    return c7.norm(X.ravel())
def Es(abc):
    X = sector(abc); ds = np.sum((X[c7.I] - X[c7.Jx]) ** 2, 1)
    return np.inf if ds.min() <= 1e-14 else c7.energy(X)
if __name__ == "__main__":
  best = None
  for a0 in np.linspace(.2, 2, 7):
      for c0 in np.linspace(.2, 2, 7):
          r = minimize(Es, [a0, 1.0, c0], method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-15, 'maxiter': 20000})
          if best is None or r.fun < best.fun: best = r
  X48 = sector(best.x); e48 = c7.energy(X48)
  sym = c7.symmetry(X48)
  inn = c7.hess_inertia(X48)
  grid_e = c7.energy(c7.norm(c7.grid.ravel()))
  radii = np.linalg.norm(X48, axis=1); shells = {s: round(float(radii[shell == s].mean()), 6) for s in (1, 2, 3)}
  print('48-sector minimum E = %.13f at shell radii (face, edge, corner) = %s; symmetry %d' % (e48, shells, sym))
  print('grid (equal spacing) in the sector: E = %.13f' % grid_e)
  print('full-space Hessian at the sector minimum: inertia %s, lowest %s' % (inn[:3], np.round(inn[3][:6], 6).tolist()))
  print('glassy minimum (UP-C07): 0.7631378378; sector minimum above it by %.3e' % (e48 - 0.7631378378))
  print('UP-C08 summary | sector minimum stable in full space: %s | sector minimum is global: %s' % (inn[1] == 0, e48 <= 0.7631378378 + 1e-9))
