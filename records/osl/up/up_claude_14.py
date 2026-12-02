"""ΩUP-C14 (Claude): (A) independent check of ChatGPT's XL (proposed BT-DZ-035, integrated native field geometry) and
(B) the native susceptibility law of XLII, built on the fly (instrument ΩSUSC) and tested by a symmetric perturbation.

Integrated functional (XL): U = E (UP-C07: eta = 0.03, log barrier mu = 0.001) + lambda*C (UP-C11, Procrustes, lambda = 0.05)
- gamma/2 rho^T L^+ rho with unnormalised weights d^-1. Sources: a = (26 e_0 - 1_nonzero)/sqrt 702, b = (1_cyc1 - 1_cyc2)/sqrt 26.
(B) rho(eps) = (a + eps d)/sqrt(1 + eps^2), d = (e_1 - e_2)/sqrt 2 (balanced, orthogonal to a, breaks T3). Linear response on the
74-dimensional quotient Q: chi = -K^-1 Q^T dg/deps, K = Q^T H Q. Prediction for the 351 labelled distances: dD/deps = J_D Q chi.
Measurement: [D(X(+eps)) - D(X(-eps))]/(2 eps), equilibria polished by Newton steps on the quotient. Distances are invariant
under rotation, so the comparison is gauge-free; a raw coordinate comparison is also reported, because a rigid rotation left
by the optimiser enters coordinates at first order and is a candidate cause of XLII's 25 % discrepancy.
OmegaSL (provisional): SUSC.CHI (linear response), SUSC.CHECK (symmetric-difference test)."""
import os, sys, numpy as np
from scipy.optimize import minimize
from scipy.linalg import null_space
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import up_claude_07 as c7, up_claude_09 as c9, up_claude_11 as c11, up_claude_12 as c12
I, Jx = c7.I, c7.Jx
P = dict(gamma=0.0, lam=0.05, rho=np.zeros(27))
cyc1 = np.array([c7.ix[p] for p in c9.Ov]); cyc2 = np.array([c7.ix[p] for p in c9.Ow])
a = -np.ones(27); a[0] = 26; a /= np.sqrt(702)
b = np.zeros(27); b[cyc1] = 1; b[cyc2] = -1; b /= np.sqrt(26)
def U_grad(Y):
    e = c7.energy(Y); g = c7.grad(Y)
    C, GC, _ = c11.coherence(Y); e += P['lam'] * C; g = g + P['lam'] * GC
    if P['gamma']:
        d = Y[I] - Y[Jx]; s = np.sum(d * d, 1); W = s ** -0.5
        L = np.zeros((27, 27)); L[I, Jx] = -W; L[Jx, I] = -W; L -= np.diag(L.sum(1))
        psi = np.linalg.solve(L + 1 / 27, P['rho']); e += -0.5 * P['gamma'] * P['rho'] @ psi
        cs = P['gamma'] * 0.5 * (psi[I] - psi[Jx]) ** 2 * (-0.5 * s ** -1.5); v = 2 * cs[:, None] * d
        np.add.at(g, I, v); np.add.at(g, Jx, -v)
    return e, g
def fz(z):
    X = z.reshape(27, 3); Xc = X - X.mean(0); n = np.linalg.norm(Xc); Y = Xc / n
    if np.sum((Y[I] - Y[Jx]) ** 2, 1).min() <= 0: return np.inf, np.zeros_like(z)
    e, g = U_grad(Y); g = (g - Y * np.sum(g * Y)) / n; g -= g.mean(0); return e, g.ravel()
def basis(X):
    return null_space(np.array([np.tile(e, 27) for e in np.eye(3)] + [np.cross(X, e).ravel() for e in np.eye(3)] + [X.ravel()]))
def hessQ(X, h=1e-5):
    x = X.ravel(); Q = basis(X); K = Q.T @ np.column_stack([(fz(x + h * q)[1] - fz(x - h * q)[1]) / (2 * h) for q in Q.T]); return Q, (K + K.T) / 2
def relax(x0, polish=True):
    r = minimize(fz, x0, jac=True, method='L-BFGS-B', options={'maxiter': 10000, 'ftol': 1e-16, 'gtol': 1e-12}); X = c7.norm(r.x)
    if polish:                                         # Newton on the quotient
        for _ in range(4):
            Q, K = hessQ(X); step = Q @ np.linalg.solve(K, Q.T @ fz(X.ravel())[1]); X = c7.norm(X.ravel() - step)
    return X
def dist(X): return np.sqrt(np.sum((X[I] - X[Jx]) ** 2, 1))
def jac_dist(X):
    d = X[I] - X[Jx]; r = np.sqrt(np.sum(d * d, 1)); Jd = np.zeros((351, 27, 3))
    Jd[np.arange(351), I] = d / r[:, None]; Jd[np.arange(351), Jx] = -d / r[:, None]; return Jd.reshape(351, 81)
def set_rho(eps, base, dvec): P['rho'] = (base + eps * dvec) / np.sqrt(1 + eps ** 2)
if __name__ == "__main__":
    X0 = c12.native(1)                                  # the C13 native phase (class k = 1) at gamma = 0
    # (A) XL warm sweeps
    wantA = {'A': [.7650051647424276, .7638735625010837, .7536510928922442, .7074857746751348], 'B': [.7650051647424275, .7647608857918783, .761940499178611, .7429865200207787]}
    wcurv = {'A': [.0254027158573, .0250660813787, .0231001931753, .0207399545856], 'B': [.0254027061461, .0283723755641, .0282346904509, .0251634192901]}
    okA = True; eqA1 = None
    for name, src in (('A', a), ('B', b)):
        P['rho'] = src; x = X0.ravel(); out = []
        for gam in (0.0, 0.1, 1.0, 5.0):
            P['gamma'] = gam; X = relax(x); x = X.ravel(); Q, K = hessQ(X); w = np.linalg.eigvalsh(K)
            out.append((fz(x)[0], dist(X).min(), w[0], c11.coherence(X)[0], np.linalg.norm(fz(x)[1])))
            if name == 'A' and gam == 1.0: eqA1 = X.copy()
        print('XL source %s: E %s | min separation %s | min curvature %s | max C %.1e | max gradient %.1e' % (name, [round(float(o[0]), 10) for o in out], [round(float(o[1]), 8) for o in out], [round(float(o[2]), 8) for o in out], max(o[3] for o in out), max(o[4] for o in out)), flush=True)
        okA &= all(abs(o[0] - w_) < 1e-8 for o, w_ in zip(out, wantA[name])) and all(abs(o[2] - w_) < 1e-6 for o, w_ in zip(out, wcurv[name]))
    print('XL energies and curvatures reproduced: %s' % okA, flush=True)
    # (B) susceptibility at the source-A equilibrium, gamma = 1
    P['gamma'] = 1.0; dv = np.zeros(27); dv[1], dv[2] = 1, -1; dv /= np.sqrt(2)
    assert abs(dv @ a) < 1e-15 and abs(dv.sum()) < 1e-15
    set_rho(0.0, a, dv); X0 = relax(eqA1.ravel()); x0 = X0.ravel(); Q, K = hessQ(X0)
    h = 1e-6; set_rho(h, a, dv); gp = fz(x0)[1]; set_rho(-h, a, dv); gm = fz(x0)[1]; dg = (gp - gm) / (2 * h)
    chi = -np.linalg.solve(K, Q.T @ dg); pred = jac_dist(X0) @ (Q @ chi)       # SUSC.CHI
    print('equilibrium gradient %.1e; |chi| = %.4e; |dD/deps| predicted = %.4e' % (np.linalg.norm(fz(x0)[1]), np.linalg.norm(chi), np.linalg.norm(pred)), flush=True)
    rows = []
    for eps in (1e-1, 1e-2, 1e-3, 1e-4):                                          # SUSC.CHECK
        set_rho(eps, a, dv); Xp = relax(x0); set_rho(-eps, a, dv); Xm = relax(x0)
        meas = (dist(Xp) - dist(Xm)) / (2 * eps); err = np.linalg.norm(meas - pred) / np.linalg.norm(pred)
        set_rho(eps, a, dv); Xone = relax(x0); one = (dist(Xone) - dist(X0)) / eps; err1 = np.linalg.norm(one - pred) / np.linalg.norm(pred)
        raw = (Xone - X0).ravel() / eps; errc = np.linalg.norm(raw - Q @ chi) / np.linalg.norm(Q @ chi)
        rows.append((eps, err, err1, errc)); print('eps %-6g symmetric-difference error %.2e | one-sided error %.2e | raw coordinate error %.2e' % (eps, err, err1, errc), flush=True)
    # the law holds if the symmetric-difference error falls like eps^2 (factor ~100 per decade) and is small at eps = 1e-3;
    # the one-sided error falls like eps: its slope estimates the ratio of the quadratic to the linear response
    # XLIII directions 1-3 and 1-26: symmetric-difference errors at eps 1e-2, 1e-3, 1e-4 (with Newton-polished equilibria)
    extra = {}
    for j in (3, 26):
        dj = np.zeros(27); dj[1], dj[j] = 1, -1; dj /= np.sqrt(2)
        set_rho(h, a, dj); gp = fz(x0)[1]; set_rho(-h, a, dj); gm = fz(x0)[1]
        pj = jac_dist(X0) @ (Q @ (-np.linalg.solve(K, Q.T @ (gp - gm) / (2 * h)))); ej = []
        for eps in (1e-2, 1e-3, 1e-4):
            set_rho(eps, a, dj); Xp = relax(x0); set_rho(-eps, a, dj); Xm = relax(x0)
            ej.append(np.linalg.norm((dist(Xp) - dist(Xm)) / (2 * eps) - pj) / np.linalg.norm(pj))
        extra[j] = ej; print('direction 1-%d: symmetric-difference errors at eps 1e-2, 1e-3, 1e-4: %s' % (j, ['%.3e' % e for e in ej]), flush=True)
    conv = rows[2][1] < 1e-4 and rows[1][1] / rows[2][1] > 50 and all(e[2] < 1e-4 for e in extra.values())
    ratio = rows[3][2] / rows[3][0]
    print('UP-C14 summary | XL reproduced: %s | susceptibility law verified (symmetric error ~ eps^2; %.1e at eps 1e-3): %s | one-sided error ~ eps with quadratic/linear ratio %.0f | one-sided error at eps 1e-3: %.2e'
          % (okA, rows[2][1], conv, ratio, rows[2][2]))
