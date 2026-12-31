"""ΩUP-C12 (Claude): exact stabilisation thresholds of the rotation-invariant recurrence coherence (ΩRGD, UP-C11) for
both native classes, comparison with ChatGPT's fixed-axis projector (XXXVII-XXXVIII), and basin statistics of the
selected phase.
(a) E_lambda = E + lambda*C is linear in lambda, so the quotient Hessian is H(lambda) = H0 + lambda*HC at a T3-symmetric
    critical point (C = 0 and grad C = 0 there). lambda_s = smallest lambda with H(lambda) >= 0, found by bisection;
    also checks the fixed-axis projector Pi_k of XXXVII (orthogonal, rank 6) and ChatGPT's beta_crit = -min transverse/2.
(b) Selection: lambda in {0.035, 0.04, 0.045} with 60 starts each (is the native phase the lowest found?), and the share
    of starts reaching the native phase at lambda = 0.1 and 0.3 for N = 30, 60, 120."""
import os, sys, numpy as np
from scipy.linalg import null_space
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import up_claude_07 as c7, up_claude_09 as c9, up_claude_11 as c11
from scipy.optimize import minimize
def native(k, starts=12, seed=12):
    rng = np.random.default_rng(seed); best = None
    for _ in range(starts):
        r = minimize(c9.Es, rng.normal(size=5), args=(k, False), method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-15, 'maxiter': 40000})
        if best is None or r.fun < best.fun: best = r
    return c9.build(best.x, k)
def quotient_hessian(X, lam, h=1e-5):
    c11.LAM[0] = lam; x = X.ravel()
    Q = null_space(np.array([np.tile(e, 27) for e in np.eye(3)] + [np.cross(X, e).ravel() for e in np.eye(3)] + [x]))
    K = Q.T @ np.column_stack([(c11.f(x + h * q)[1] - c11.f(x - h * q)[1]) / (2 * h) for q in Q.T]); return (K + K.T) / 2
def projector(k):                                    # independent rebuild of ChatGPT's Pi_k (XXXVII) from my T3 labelling
    t = 2 * np.pi * k / 13; R = np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])
    def proj(x):
        X = x.reshape(27, 3); Y = np.zeros_like(X); a = X.copy(); M = np.eye(3)
        for j in range(13): Y += a @ M; a = a[c11.g3]; M = M @ R
        Y /= 13; Y -= Y.mean(0); return Y.ravel()
    return np.column_stack([proj(e) for e in np.eye(81)])
if __name__ == "__main__":
    rows = []
    for k in (1, 2):
        X = native(k); H0 = quotient_hessian(X, 0.0); HC = quotient_hessian(X, 1.0) - H0
        lo, hi = 0.0, 1.0
        for _ in range(50):
            mid = (lo + hi) / 2
            if np.linalg.eigvalsh(H0 + mid * HC)[0] >= -1e-9: hi = mid
            else: lo = mid
        w0 = np.linalg.eigvalsh(H0); A = projector(k)
        proj_ok = np.linalg.norm(A @ A - A) < 1e-10 and np.linalg.norm(A - A.T) < 1e-10 and np.linalg.matrix_rank(A, tol=1e-9) == 6
        PiX = np.linalg.norm(A @ X.ravel() - X.ravel())
        rows.append((k, c7.energy(X), hi, w0[0], int(sum(w0 < -1e-6)), proj_ok, PiX, np.linalg.eigvalsh(HC)[:4]))
        print('class k = %d: E = %.10f; negative modes at lambda = 0: %d (lowest %.9f); exact lambda_s = %.9f; ChatGPT fixed-axis beta_crit = -lowest/2 = %.9f; Pi_k orthogonal rank 6: %s; |Pi X - X| = %.1e'
              % (k, rows[-1][1], rows[-1][4], w0[0], hi, -w0[0] / 2, proj_ok, PiX), flush=True)
    rng = np.random.default_rng(1212); Enat = rows[0][1]
    for lam in (0.035, 0.04, 0.045):
        c11.LAM[0] = lam; res = [c11.relax(rng.normal(size=81)) for _ in range(60)]; es = np.array([e for e, _ in res])
        low = int(np.argmin(es)); Cl = c11.coherence(res[low][1])[0]
        print('lambda %.3f: 60 starts; lowest %.10f (C %.1e); native phase lowest: %s; native hits %d' % (lam, es.min(), Cl, abs(es.min() - Enat) < 1e-8 and Cl < 1e-10, int(sum(abs(es - Enat) < 1e-8))), flush=True)
    shares = {}
    for lam in (0.1, 0.3):
        c11.LAM[0] = lam; es = []
        for n in (30, 60, 120):
            while len(es) < n: es.append(c11.relax(rng.normal(size=81))[0])
            e = np.array(es); hits = int(sum(abs(e - Enat) < 1e-8)); shares[(lam, n)] = hits / n
            print('lambda %.1f, N = %3d: native share %.3f; lowest %.10f; native is lowest: %s' % (lam, n, hits / n, e.min(), abs(e.min() - Enat) < 1e-8), flush=True)
    print('UP-C12 summary | lambda_s class 1 = %.6f, class 2 = %.6f | share at lambda 0.3 for N = 30, 60, 120: %s | projector check: %s'
          % (rows[0][2], rows[1][2], [round(shares[(0.3, n)], 3) for n in (30, 60, 120)], all(r_[5] for r_ in rows)))
