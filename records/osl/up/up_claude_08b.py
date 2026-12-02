"""ΩUP-C08b (Claude): phase scan of the 48-symmetric sector over the parameters (eta, mu) of ChatGPT's functional.
For each pair: the sector minimum, and the number of unstable directions of the full Hessian there (0 = locally stable)."""
import os, sys, numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import up_claude_07 as c7, up_claude_08 as c8
rows = []
for eta in (0.0, 0.01, 0.03, 0.1):
    for mu in (1e-4, 1e-3, 1e-2, 1e-1):
        c7.ETA, c7.MU = eta, mu
        best = None
        for a0 in (.3, 1, 2):
            for cc in (.3, 1, 2):
                r = minimize(c8.Es, [a0, 1.0, cc], method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-14, 'maxiter': 20000})
                if best is None or r.fun < best.fun: best = r
        X = c8.sector(best.x); inn = c7.hess_inertia(X)
        rad = np.linalg.norm(X, axis=1); sh = {s: round(float(rad[c8.shell == s].mean()), 4) for s in (1, 2, 3)}
        rows.append((eta, mu, round(best.fun, 9), inn[1], sh)); print(eta, mu, round(best.fun, 9), 'unstable', inn[1], 'radii', sh, flush=True)
stable = [r for r in rows if r[3] == 0]
print('UP-C08b summary | pairs scanned %d | pairs where the symmetric phase is locally stable: %d %s' % (len(rows), len(stable), [(r[0], r[1]) for r in stable]))
