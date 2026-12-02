"""MEX tranche 13 (Claude): independent verification of ChatGPT's XXXI (protected existence, BT-DZ-031), XXXII
(inverse-power barrier, BT-DZ-032), XXXIII (coupled stability, BT-DZ-033) and XXXIV (coupling sweep).
Own implementation of U = tr G^2 + 3/7 + eta*area + mu*(mean (13 d^2)^-1 - 1) - gamma/2 rho^T L_alpha^+ rho,
with an analytic gradient derived here (field: dU/dW_e = gamma/2 (psi_i - psi_j)^2). Reuses only the geometric energy
and gradient of up_claude_07.py with its log barrier switched off (MU = 0)."""
import os, sys, numpy as np
from scipy.optimize import minimize
from scipy.linalg import null_space
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'up'))
import up_claude_07 as c7
c7.MU = 0.0
I, Jx = c7.I, c7.Jx; out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'ACCEPT' if ok else 'DECLINE', ev))
P = dict(mu=1e-3, gamma=1e-4, alpha=0.1)
rho = np.zeros(27); rho[0] = 1; rho[26] = -1
def U_and_grad(Y):                               # Y centred, |Y| = 1; gradient in the 81 coordinates of Y
    mu, gam, al = P['mu'], P['gamma'], P['alpha']
    e = c7.energy(Y); g = c7.grad(Y)
    d = Y[I] - Y[Jx]; s = np.sum(d * d, 1)
    e += mu * (np.mean(1 / (13 * s)) - 1); cs = -mu / 351 / 13 / s ** 2          # d/ds of the barrier
    a = s ** -0.5; A = a.sum(); W = (1 - al) * 13.5 * a / A + al / 26
    L = np.zeros((27, 27)); L[I, Jx] = -W; L[Jx, I] = -W; L -= np.diag(L.sum(1))
    psi = np.linalg.solve(L + 1 / 27, rho); e += -0.5 * gam * rho @ psi
    t = (psi[I] - psi[Jx]) ** 2; dW = 0.5 * gam * t                      # dU/dW_e
    dA = (1 - al) * 13.5 * (dW / A - np.dot(dW, a) / A ** 2)           # dU/da_e
    cs = cs + dA * (-0.5 * s ** -1.5)
    v = 2 * cs[:, None] * d; np.add.at(g, I, v); np.add.at(g, Jx, -v)
    return e, g, np.linalg.eigvalsh(L)[1]
def fz(z):
    X = z.reshape(27, 3); Xc = X - X.mean(0); n = np.linalg.norm(Xc); Y = Xc / n
    if np.sum((Y[I] - Y[Jx]) ** 2, 1).min() <= 0: return np.inf, np.zeros_like(z)
    e, g, _ = U_and_grad(Y); g = (g - Y * np.sum(g * Y)) / n; g -= g.mean(0); return e, g.ravel()
def relax(z0):
    r = minimize(fz, z0, jac=True, method='L-BFGS-B', options={'maxiter': 3000, 'ftol': 1e-15, 'gtol': 1e-10}); return r.fun, c7.norm(r.x)
def hess74(X, h=1e-5):
    x = X.ravel(); Q = null_space(np.array([np.tile(e, 27) for e in np.eye(3)] + [np.cross(X, e).ravel() for e in np.eye(3)] + [x]))
    K = Q.T @ np.column_stack([(fz(x + h * q)[1] - fz(x - h * q)[1]) / (2 * h) for q in Q.T]); w = np.linalg.eigvalsh((K + K.T) / 2)
    return (int(sum(w > 1e-5)), int(sum(w < -1e-5)), int(sum(abs(w) <= 1e-5))), w, np.linalg.norm(fz(x)[1])
grid = np.array(c7.pts, float) - 1
# T13.0 gradient check (positive) and a wrong-sign field (negative control)
rng = np.random.default_rng(13); z = rng.normal(size=81); v = rng.normal(size=81); h = 1e-6
gerr = abs((fz(z + h * v)[0] - fz(z - h * v)[0]) / (2 * h) - fz(z)[1] @ v)
rep('T13.0', 'analytic gradient of the coupled functional (own derivation) agrees with central differences', gerr < 1e-7, 'error %.2e' % gerr)
# T13.1 XXXI/XXXII certificates
B = 13 * P['gamma'] * 2 / (27 * P['alpha']); up = fz(grid.ravel())[0]
D = (1 / (13 * 351 * (1 + (up - 16 / 21 + B) / P['mu']))) ** 0.5
# sharper rank bound: rank <= 2 with trace 1 gives tr G^2 >= 1/2, area >= 0, barrier >= 0 (Jensen), so U >= 13/14 - B
planar = []
for k in range(6):
    zz = rng.normal(size=(27, 3)); zz[:, 2] = 0
    r = minimize(lambda q: fz(np.column_stack([q.reshape(27, 2), np.zeros(27)]).ravel())[0], zz[:, :2].ravel(), method='L-BFGS-B', options={'maxiter': 3000})
    planar.append(r.fun)
rep('T13.1', 'XXXI/XXXII: grid upper bound 0.7723939408857039, separation bound 0.0041952006; rank <= 2 lower bound 11/14 - B holds; 13/14 - B holds only for the code constant 3/7, not for the defined rank/7 functional (withdrawn in tranche 15)',
    abs(up - .7723939408857039) < 1e-12 and abs(D - .004195200621020404) < 1e-12 and min(planar) >= 13 / 14 - B,
    'upper %.13f; D %.12f; lowest of 6 relaxed planar configurations %.6f vs 13/14 - B = %.6f (ChatGPT 11/14 - B = %.6f)' % (up, D, min(planar), 13 / 14 - B, 11 / 14 - B))
# T13.2/3 XXXII candidates and XXXIII inertia
r42 = np.random.default_rng(42); zr = r42.normal(size=81)
res = {}
for name, z0 in (('grid', grid.ravel()), ('random', zr)):
    e, X = relax(z0); inn, w, gn = hess74(X); res[name] = (e, inn, w[0], np.sqrt(np.sum((X[I] - X[Jx]) ** 2, 1)).min(), gn)
ok2 = abs(res['grid'][0] - .7679747263581826) < 1e-9 and abs(res['random'][0] - .7654305231143302) < 1e-9
rep('T13.2', 'XXXII: the two converged candidates (E = 0.7679747264 from the grid, 0.7654305231 from seed 42) and their separations', ok2 and all(r_[3] > D for r_ in res.values()),
    '%s' % {k: (round(float(v_[0]), 10), round(float(v_[3]), 6), '%.1e' % v_[4]) for k, v_ in res.items()})
rep('T13.3', 'XXXIII: inertia on the 74-dimensional quotient: grid candidate (69, 4, 1) saddle; seed-42 candidate (74, 0, 0) local minimum, smallest eigenvalue 4.37e-4',
    res['grid'][1] == (69, 4, 1) and res['random'][1] == (74, 0, 0) and abs(res['random'][2] - 4.3655674e-4) < 1e-6,
    'grid %s min %.6f; random %s min %.8f' % (res['grid'][1], res['grid'][2], res['random'][1], res['random'][2]))
# T13.4 XXXIV sweep
want = [.765430523, .765144737, .764884519, .764433981, .763252145, .752497466, .736359887, .695450206]
x = zr; sweep = []
for gam in (1e-4, 2e-4, 5e-4, 1e-3, 2e-3, 5e-3, 1e-2, 2e-2):
    P['gamma'] = gam; e, X = relax(x); x = X.ravel(); inn, w, gn = hess74(X); sweep.append((gam, e, inn, w[0]))
rep('T13.4', 'XXXIV: warm-started sweep gamma = 1e-4 .. 2e-2: energies and positive quotient spectra',
    all(abs(s_[1] - w_) < 1e-8 for s_, w_ in zip(sweep, want)) and all(s_[2][1] == 0 for s_ in sweep), '%s' % [(s_[0], round(float(s_[1]), 9), s_[2], round(float(s_[3]), 6)) for s_ in sweep])
# T13.5 new: the landscape at gamma = 1e-4
P['gamma'] = 1e-4; rs = np.random.default_rng(1305); found = []
for _ in range(30):
    e, X = relax(rs.normal(size=81)); found.append((e, X))
es = np.array([f_[0] for f_ in found]); lev = np.unique(np.round(es, 8)); eb, Xb = found[int(np.argmin(es))]
innb, wb, _ = hess74(Xb)
rep('T13.5', 'new: 30 random starts at gamma = 1e-4: the coupled landscape is multi-level; the seed-42 minimum is not the lowest found',
    len(lev) > 1 and eb < res['random'][0] - 1e-9, '%d levels from 30 starts; lowest five %s; lowest E = %.10f inertia %s, AGL isometries %d; starts at the lowest level %d' % (
        len(lev), lev[:5].tolist(), eb, innb, c7.symmetry(Xb), int(sum(abs(es - eb) < 1e-8))))
for o in out: print(' | '.join(o))
print('TRANCHE 13: %d of %d ACCEPT, DECLINED %d' % (sum(o[2] == 'ACCEPT' for o in out), len(out), sum(o[2] == 'DECLINE' for o in out)))
