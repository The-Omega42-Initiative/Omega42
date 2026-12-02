"""MEX tranche 14 (Claude): independent check of ChatGPT's XXXV (unnormalised reciprocal coupling, forward and
reverse sweep) and of its sharpened bound d^2 <= 2 on the centred unit sphere. Own code; the geometry is the
independent energy of up_claude_07.py with its log barrier off; barrier mu*(mean (13 d^2)^-1 - 1); field weights
W_e = d_e^-p (p = 1), no normalisation and no floor."""
import os, sys, numpy as np
from scipy.optimize import minimize
from scipy.linalg import null_space
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'up'))
import up_claude_07 as c7
c7.MU = 0.0
I, Jx = c7.I, c7.Jx; out = []; MU = 1e-3; G = {'gamma': 1e-4}
def rep(i, s, ok, ev=''): out.append((i, s, 'ACCEPT' if ok else 'DECLINE', ev))
rho = np.zeros(27); rho[0] = 1; rho[26] = -1
def field(Y, p=1):
    d = Y[I] - Y[Jx]; s = np.sum(d * d, 1); W = s ** (-p / 2)
    L = np.zeros((27, 27)); L[I, Jx] = -W; L[Jx, I] = -W; L -= np.diag(L.sum(1))
    psi = np.linalg.solve(L + 1 / 27, rho); return -0.5 * rho @ psi, psi, d, s, L
def U_and_grad(Y):
    e = c7.energy(Y); g = c7.grad(Y)
    F, psi, d, s, _ = field(Y); e += MU * (np.mean(1 / (13 * s)) - 1) + G['gamma'] * F
    cs = -MU / 351 / 13 / s ** 2 + G['gamma'] * 0.5 * (psi[I] - psi[Jx]) ** 2 * (-0.5 * s ** -1.5)
    v = 2 * cs[:, None] * d; np.add.at(g, I, v); np.add.at(g, Jx, -v); return e, g
def fz(z):
    X = z.reshape(27, 3); Xc = X - X.mean(0); n = np.linalg.norm(Xc); Y = Xc / n
    if np.sum((Y[I] - Y[Jx]) ** 2, 1).min() <= 0: return np.inf, np.zeros_like(z)
    e, g = U_and_grad(Y); g = (g - Y * np.sum(g * Y)) / n; g -= g.mean(0); return e, g.ravel()
def hmin(X, h=1e-5):
    x = X.ravel(); Q = null_space(np.array([np.tile(e, 27) for e in np.eye(3)] + [np.cross(X, e).ravel() for e in np.eye(3)] + [x]))
    K = Q.T @ np.column_stack([(fz(x + h * q)[1] - fz(x - h * q)[1]) / (2 * h) for q in Q.T]); return np.linalg.eigvalsh((K + K.T) / 2)
rng = np.random.default_rng(14)
# T14.1 d^2 <= 2 on the centred unit sphere: |xi - xj|^2 <= 2(|xi|^2 + |xj|^2) <= 2; attained by an antipodal pair
mx = max(np.sum((Y[I] - Y[Jx]) ** 2, 1).max() for Y in (c7.norm(rng.normal(size=81) * rng.exponential(size=81)) for _ in range(2000)))
A = np.zeros((27, 3)); A[0] = [0.5 ** 0.5, 0, 0]; A[1] = -A[0]; att = np.sum((A[0] - A[1]) ** 2)
lap = field(c7.norm(rng.normal(size=81)))[4]; gap = np.linalg.eigvalsh(lap)[1]
rep('T14.1', 'XXXV: on the centred unit sphere d^2 <= 2 (attained by an antipodal pair, rest at the centre), so unnormalised d^-p weights give gap >= 27 * 2^(-p/2) and field >= -2^(p/2)|rho|^2/54',
    mx <= 2 + 1e-12 and abs(att - 2) < 1e-12 and gap >= 27 * 2 ** -0.5 - 1e-9, 'max d^2 over 2000 random unit configurations %.4f; antipodal pair %.1f; sample gap %.4f >= %.4f' % (mx, att, gap, 27 * 2 ** -0.5))
z = np.random.default_rng(42).normal(size=81); h = 1e-6; v = rng.normal(size=81)
gerr = abs((fz(z + h * v)[0] - fz(z - h * v)[0]) / (2 * h) - fz(z)[1] @ v)
want_d = [.07085305, .07090875, .07147062, .07202584, .07147068, .07090880, .07085304]
want_m = [.00582566, .00582267, .00578619, .00572771, .00578626, .00582269, .00582566]
x = z; got = []; Xs = []
for gam in (1e-4, 1e-3, 1e-2, 2e-2, 1e-2, 1e-3, 1e-4):
    G['gamma'] = gam; r = minimize(fz, x, jac=True, method='L-BFGS-B', options={'maxiter': 3000, 'ftol': 1e-15, 'gtol': 1e-10})
    X = c7.norm(r.x); x = X.ravel(); Xs.append(X); got.append((np.sqrt(np.sum((X[I] - X[Jx]) ** 2, 1)).min(), hmin(X)[0]))
Dl = lambda X: np.sqrt(np.sum((X[I] - X[Jx]) ** 2, 1)); rms = np.sqrt(np.mean((Dl(Xs[0]) - Dl(Xs[-1])) ** 2))
ok = gerr < 1e-7 and all(abs(a[0] - b) < 1e-6 and abs(a[1] - c) < 1e-6 for a, b, c in zip(got, want_d, want_m)) and rms < 1e-5
rep('T14.2', 'XXXV: forward and reverse sweep gamma 1e-4 .. 2e-2 .. 1e-4 from seed 42: separations and smallest quotient eigenvalues; no hysteresis',
    ok, 'gradient error %.1e; separations %s; smallest eigenvalues %s; return RMS %.1e' % (gerr, [round(float(a[0]), 8) for a in got], [round(float(a[1]), 8) for a in got], rms))
for o in out: print(' | '.join(o))
print('TRANCHE 14: %d of %d ACCEPT, DECLINED %d' % (sum(o[2] == 'ACCEPT' for o in out), len(out), sum(o[2] == 'DECLINE' for o in out)))
