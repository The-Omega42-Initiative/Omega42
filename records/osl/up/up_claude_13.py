"""ΩUP-C13 (Claude): the native phase with the coupled field, using a T3-invariant source.

Coupled functional of XXXII (verified in tranche 13): U = tr G^2 + 3/7 + eta*area + mu*(mean (13 d^2)^-1 - 1)
- gamma/2 rho^T L_alpha^+ rho, protected normalised weights (alpha = 0.1, p = 1), eta = 0.03, mu = 0.001.
T3-invariant sources are spanned by e_0, 1_cycle1, 1_cycle2 with zero sum. Two natural choices, both scaled to |rho|^2 = 2
like e_0 - e_26:
  UNITY : the fixed point as source, sink spread over the 26 nonzero points, rho ~ e_0 - (1/26) 1_nonzero;
  DIPOLE: one 13-cycle as source, the other as sink, rho ~ 1_cycle1 - 1_cycle2.
By symmetric criticality a T3-invariant functional has its sector critical points critical in the full space. Negative
control: with ChatGPT's source e_0 - e_26 (not T3-invariant) the sector minimum is not critical in the full space.
Then: quotient inertia, with the rotation-invariant coherence C of UP-C11 added (E + lambda*C), and the exact lambda_s."""
import os, sys, numpy as np
from scipy.optimize import minimize
from scipy.linalg import null_space
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import up_claude_07 as c7, up_claude_09 as c9, up_claude_11 as c11
T13 = {'__file__': os.path.join(here, '..', 'mex', 'tranche13.py')}
exec(open(os.path.join(here, '..', 'mex', 'tranche13.py')).read().split('# T13.0')[0], T13)
c7.MU = 0.0                                            # the coupled functional uses the inverse-power barrier, not the log barrier
cyc1 = np.array([c7.ix[p] for p in c9.Ov]); cyc2 = np.array([c7.ix[p] for p in c9.Ow])
def src(kind):
    r = np.zeros(27)
    if kind == 'UNITY': r[0] = 1; r[1:] -= 1 / 26; r[0] = 1          # index 0 is the point (0,0,0)
    elif kind == 'DIPOLE': r[cyc1] = 1; r[cyc2] = -1
    else: r[0] = 1; r[26] = -1
    return r * np.sqrt(2 / (r @ r))
LAM = [0.0]
def F(z):                                              # coupled functional + lambda * coherence, gradient on the unit sphere
    X = z.reshape(27, 3); Xc = X - X.mean(0); n = np.linalg.norm(Xc); Y = Xc / n
    if np.sum((Y[c7.I] - Y[c7.Jx]) ** 2, 1).min() <= 0: return np.inf, np.zeros_like(z)
    e, g, _ = T13['U_and_grad'](Y); C, GC, _ = c11.coherence(Y); g = g + LAM[0] * GC
    g = (g - Y * np.sum(g * Y)) / n; g -= g.mean(0); return e + LAM[0] * C, g.ravel()
def qhess(X, lam, h=1e-5):
    LAM[0] = lam; x = X.ravel(); Q = null_space(np.array([np.tile(e, 27) for e in np.eye(3)] + [np.cross(X, e).ravel() for e in np.eye(3)] + [x]))
    K = Q.T @ np.column_stack([(F(x + h * q)[1] - F(x - h * q)[1]) / (2 * h) for q in Q.T]); return (K + K.T) / 2
def sector_min(starts=10, seed=13):
    rng = np.random.default_rng(seed); best = None
    obj = lambda q: (lambda X: 1e3 if np.sum((X[c7.I] - X[c7.Jx]) ** 2, 1).min() < 1e-12 else F(X.ravel())[0])(c9.build(q, 1))
    for _ in range(starts):
        r = minimize(obj, rng.normal(size=5), method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-15, 'maxiter': 40000})
        if best is None or r.fun < best.fun: best = r
    X = c9.build(best.x, 1); r = minimize(lambda q: F(c9.build(q, 1).ravel())[0], best.x, method='BFGS', options={'gtol': 1e-12}); return c9.build(r.x, 1)
if __name__ == "__main__":
    quick = '--quick' in sys.argv              # CI mode: UNITY and the negative control at gamma = 1e-3, 3 starts (full run: 27 minutes)
    T13['P'].update(mu=1e-3, alpha=0.1); rows = []
    for kind in (('UNITY', 'e0-e26') if quick else ('UNITY', 'DIPOLE', 'e0-e26')):
        T13['rho'] = src(kind)
        for gam in ((1e-3,) if quick else (1e-3, 1e-2)):
            T13['P']['gamma'] = gam; LAM[0] = 0.0; X = sector_min(3 if quick else 10)
            gn = np.linalg.norm(F(X.ravel())[1]); H0 = qhess(X, 0.0); w = np.linalg.eigvalsh(H0)
            ls = None
            if gn < 1e-6:
                HC = qhess(X, 1.0) - H0; lo, hi = 0.0, 1.0
                for _ in range(40):
                    mid = (lo + hi) / 2
                    if np.linalg.eigvalsh(H0 + mid * HC)[0] >= -1e-9: hi = mid
                    else: lo = mid
                ls = hi
            d = np.linalg.norm(X - X[0], axis=1)[1:]
            rows.append((kind, gam, F(X.ravel())[0], gn, int(sum(w < -1e-6)), ls, d.min()))
            print('%-7s gamma %-6g sector minimum U = %.10f | full-space gradient %.1e | negative modes %2d | exact lambda_s %s | zero-to-others min %.4f'
                  % (kind, gam, rows[-1][2], gn, rows[-1][4], ('%.6f' % ls) if ls is not None else 'n/a (not critical)', d.min()), flush=True)
    inv_ok = all(r_[3] < 1e-6 for r_ in rows if r_[0] != 'e0-e26'); neg_ok = all(r_[3] > 1e-4 for r_ in rows if r_[0] == 'e0-e26')
    print('UP-C13 summary | invariant sources keep the native phase critical: %s | non-invariant source breaks criticality (negative control): %s | lambda_s range %s'
          % (inv_ok, neg_ok, [round(r_[5], 6) for r_ in rows if r_[5] is not None]))
