"""ΩUP-C10 (Claude): basin statistics of ChatGPT's combined functional, and the T3-constrained sector.

(a) Unconstrained: relax N = 300 random starts (E of UP-C07, eta = 0.03, mu = 0.001). Track the number of distinct
    energy levels (to 1e-8) as N grows, the largest share of starts reaching one level, the energy spread, and shared
    structure: Gram eigenvalues (isotropy), minimum separation. A random sample of 12 minima gets the full Hessian.
    Selection would show as a level whose share stays bounded away from 0 as N grows.
(b) Constrained to T3-equivariance (the C13 sector of UP-C09, class k = 1): 60 starts. Is the constrained minimum
    unique, and what is its shape (two rings of 13 and an axial point)?"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import up_claude_07 as c7, up_claude_09 as c9
from scipy.optimize import minimize
if __name__ == "__main__":
    N = int(sys.argv[sys.argv.index('--n') + 1]) if '--n' in sys.argv else 300
    rng = np.random.default_rng(10); E = []; gram = []; sep = []; Xs = []
    for t in range(N):
        e, X = c7.relax(rng.normal(size=81)); E.append(e); Xs.append(X)
        gram.append(np.linalg.eigvalsh(X.T @ X)); sep.append(np.sqrt(np.sum((X[c7.I] - X[c7.Jx]) ** 2, 1)).min())
    E = np.array(E); gram = np.array(gram); sep = np.array(sep)
    for n in sorted({50, 100, 200, N} & set(range(1, N + 1))):
        lv, cnt = np.unique(np.round(E[:n], 8), return_counts=True)
        print('N = %3d: distinct levels %3d; largest share %.3f; lowest %.10f hit %d' % (n, len(lv), cnt.max() / n, lv[0], cnt[0]))
    lv, cnt = np.unique(np.round(E, 8), return_counts=True)
    print('energy: mean %.6f sd %.2e range [%.10f, %.10f]; distinct/N = %.3f' % (E.mean(), E.std(), E.min(), E.max(), len(lv) / N))
    print('Gram eigenvalues over all minima: min %.4f max %.4f (isotropic = 1/3); min separation: median %.4f range [%.4f, %.4f]' % (gram.min(), gram.max(), np.median(sep), sep.min(), sep.max()))
    samp = rng.choice(N, 12, replace=False); inert = [c7.hess_inertia(Xs[i])[:3] for i in samp]
    nmin = sum(i3[1] == 0 for i3 in inert)
    print('Hessian on 12 sampled endpoints: %d local minima; inertias %s' % (nmin, sorted(set(inert))))
    # (b) the T3-constrained sector, class k = 1
    sec = []
    for t in range(60):
        r = minimize(c9.Es, rng.normal(size=5), args=(1, False), method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-15, 'maxiter': 40000})
        sec.append((r.fun, r.x))
    se = np.array([s_[0] for s_ in sec]); slv, scnt = np.unique(np.round(se, 8), return_counts=True)
    Xc = c9.build(sec[int(np.argmin(se))][1], 1)
    rad = np.linalg.norm(Xc[:, :2], axis=1); z = Xc[:, 2]
    ring = lambda O: (float(np.round(rad[c7.ix[O[0]]], 6)), float(np.round(z[c7.ix[O[0]]], 6)))
    print('T3 sector (k = 1): %d starts, %d distinct levels %s, counts %s' % (len(se), len(slv), slv[:4].tolist(), scnt[:4].tolist()))
    print('constrained minimum: axial point z = %.6f; ring v (radius, height) = %s; ring w = %s' % (z[0], ring(c9.Ov), ring(c9.Ow)))
    share_low = scnt[0] / len(se)
    print('UP-C10 summary | levels/N unconstrained %.3f | largest unconstrained share %.3f | sampled endpoints all minima: %s | T3-constrained lowest share %.3f' % (len(lv) / N, cnt.max() / N, nmin == 12, share_low))
