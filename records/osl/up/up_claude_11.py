"""ΩUP-C11 (Claude): instrument ΩRGD (Recurrence-Governed Dynamics, ChatGPT XXXVI, created on the fly) and the soft
selection of the native phase.

Coherence measure C(X) = min over R in O(3) of sum_v |X(T3 v) - R X(v)|^2 (orthogonal Procrustes, closed form; the
gradient uses the optimal R by the envelope theorem). C = 0 exactly on configurations on which T3 acts as an isometry.
Functional E_lambda = E (UP-C07: eta = 0.03, mu = 0.001) + lambda * C.
Questions: (1) at which lambda does the T3-constrained minimum of UP-C10 become a local minimum in the full space?
(2) above that threshold, does the native phase become the lowest level found from random starts (soft selection)?
OmegaSL (provisional): RGD.COHERENCE (C and its optimal R), RGD.ENERGY (E_lambda with gradient).
Usage: python3 up_claude_11.py [--selftest]"""
import os, sys, numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import up_claude_07 as c7, up_claude_09 as c9
g3 = np.array([c7.ix[tuple(c9.T3 @ np.array(p) % 3)] for p in c7.pts])
def coherence(Y):                                   # RGD.COHERENCE
    A, B = Y[g3], Y; U, _, Vt = np.linalg.svd(B.T @ A); Q = U @ Vt          # min ||A - B Q||, Q = R^T orthogonal
    D = A - B @ Q; C = np.sum(D * D); G = np.zeros_like(Y); np.add.at(G, g3, 2 * D); G -= 2 * D @ Q.T
    return C, G, Q.T
LAM = [0.0]
def f(z):                                           # RGD.ENERGY on the centred unit sphere (same projection as up_claude_07.f)
    X = z.reshape(27, 3); Xc = X - X.mean(0); n = np.linalg.norm(Xc); Y = Xc / n
    if np.sum((Y[c7.I] - Y[c7.Jx]) ** 2, 1).min() <= 0: return np.inf, np.zeros_like(z)
    C, GC, _ = coherence(Y); g = c7.grad(Y) + LAM[0] * GC
    g = (g - Y * np.sum(g * Y)) / n; g -= g.mean(0); return c7.energy(Y) + LAM[0] * C, g.ravel()
def relax(z0):
    r = minimize(f, z0, jac=True, method='L-BFGS-B', options={'maxiter': 8000, 'gtol': 1e-11, 'ftol': 1e-16}); return r.fun, c7.norm(r.x)
def inertia(X, h=1e-5):
    from scipy.linalg import null_space
    x = X.ravel(); Q = null_space(np.array([np.tile(e, 27) for e in np.eye(3)] + [np.cross(X, e).ravel() for e in np.eye(3)] + [x]))
    K = Q.T @ np.column_stack([(f(x + h * q)[1] - f(x - h * q)[1]) / (2 * h) for q in Q.T]); w = np.linalg.eigvalsh((K + K.T) / 2)
    return (int(sum(w > 1e-6)), int(sum(w < -1e-6)), int(sum(abs(w) <= 1e-6))), w[0]
def native_min(starts=15, seed=11):
    rng = np.random.default_rng(seed); best = None
    for _ in range(starts):
        r = minimize(c9.Es, rng.normal(size=5), args=(1, False), method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-15, 'maxiter': 40000})
        if best is None or r.fun < best.fun: best = r
    return c9.build(best.x, 1)
def selftest():
    rng = np.random.default_rng(0); res = []
    Xs = native_min(6); C0 = coherence(Xs)[0]
    res.append(('C = 0 on the T3-symmetric phase (positive control)', C0 < 1e-20))
    Xr = c7.norm(rng.normal(size=81)); res.append(('C > 0 on a random configuration (negative control)', coherence(Xr)[0] > 1e-3))
    R = np.linalg.qr(rng.normal(size=(3, 3)))[0]; res.append(('C invariant under rotation of the configuration', abs(coherence(Xr @ R.T)[0] - coherence(Xr)[0]) < 1e-12))
    LAM[0] = 0.7; z = rng.normal(size=81); v = rng.normal(size=81); h = 1e-6
    res.append(('analytic gradient of E_lambda agrees with central differences', abs((f(z + h * v)[0] - f(z - h * v)[0]) / (2 * h) - f(z)[1] @ v) < 1e-6)); LAM[0] = 0.0
    return res
if __name__ == "__main__":
    if '--selftest' in sys.argv:
        r = selftest(); [print(('PASS ' if ok else 'FAIL ') + n) for n, ok in r]; print('RGD SELFTEST:', 'PASS' if all(ok for _, ok in r) else 'FAIL'); sys.exit(0)
    Xs = native_min(); E_nat = c7.energy(Xs)
    rows = []
    for lam in (0.0, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1):
        LAM[0] = lam; e, X = relax(Xs.ravel()); i3, wmin = inertia(X); rows.append((lam, e, coherence(X)[0], i3, wmin))
        print('lambda %-7g relaxed from the native phase: E_lambda = %.10f, C = %.2e, inertia %s, smallest %.2e' % (lam, e, coherence(X)[0], i3, wmin), flush=True)
    stab = [r_[0] for r_ in rows if r_[3][1] == 0 and r_[2] < 1e-10]
    lam_star = min(stab) if stab else None
    print('native phase (E = %.10f) stable in the full space from lambda = %s among those sampled' % (E_nat, lam_star))
    rng = np.random.default_rng(111); summ = []
    for lam in (1e-2, 2e-2, 3e-2, 5e-2, 1e-1, 3e-1):
        LAM[0] = lam; res = [relax(rng.normal(size=81)) for _ in range(30)]
        es = np.array([e for e, _ in res]); Cs = np.array([coherence(X)[0] for _, X in res])
        sym = int(sum(Cs < 1e-10)); natn = int(sum((Cs < 1e-10) & (abs(es - E_nat) < 1e-8))); low = int(np.argmin(es))
        summ.append((lam, natn, Cs[low] < 1e-10 and abs(es.min() - E_nat) < 1e-8))
        print('lambda %-5g: 30 random starts; %2d end T3-symmetric, %2d on the native phase itself; lowest E_lambda %.10f (C %.1e); lowest is the native phase: %s; distinct levels %d'
              % (lam, sym, natn, es.min(), Cs[low], summ[-1][2], len(np.unique(np.round(es, 8)))), flush=True)
    sel = [r_[0] for r_ in summ if r_[2]]
    print('UP-C11 summary | native phase stabilised at lambda* <= %s | native phase lowest found from lambda = %s | its share of starts at lambda 0.1: %.2f'
          % (lam_star, min(sel) if sel else None, [r_[1] for r_ in summ if r_[0] == 1e-1][0] / 30))
