"""MEX tranche 15 (Claude): (i) correction of my T13.1 after ChatGPT's XXXVI; (ii) independent check of XXXVI's
field calibration and calibrated condensation. Own code (fields of tranches 13 and 14, geometry of up_claude_07.py)."""
import os, sys, io, contextlib, numpy as np
from scipy.optimize import minimize
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, '..', 'up'))
import up_claude_07 as c7
src13 = open(os.path.join(here, 'tranche13.py')).read().split('# T13.0')[0]
src14 = open(os.path.join(here, 'tranche14.py')).read().split('rng = np.random.default_rng(14)')[0]
T13, T14 = {'__file__': os.path.join(here, 'tranche13.py')}, {'__file__': os.path.join(here, 'tranche14.py')}
exec(src13, T13); exec(src14, T14)
c7.MU = 0.0; I, Jx = c7.I, c7.Jx; out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'ACCEPT' if ok else 'DECLINE', ev))
# (i) the defined functional carries the rank term rank/7 (XXV: spectral + rank/7 + eta area + mu R); the code's constant
# 3/7 equals it only at rank 3. With rank/7 the rank-2 bound is 1/2 + 2/7 = 11/14 (ChatGPT), not 13/14 (my T13.1).
t = 2 * np.pi * np.arange(27) / 27; poly = np.column_stack([np.cos(t), np.sin(t), 0 * t]); Y = c7.norm(poly.ravel())
c7.MU = 1e-3; e_code = c7.energy(Y); c7.MU = 0.0
e_def = e_code - 3 / 7 + 2 / 7
rep('T15.1', "correction accepted: with the defined rank term rank/7, the regular 27-gon has E = 0.7981717461 < 13/14, so my 13/14 bound (T13.1) is withdrawn; 11/14 holds (tr G^2 >= 1/2 at rank 2, other terms >= 0); the code's constant 3/7 gives 0.9410288889 for the same polygon",
    abs(e_def - .7981717460725459) < 1e-10 and e_def < 13 / 14 and e_def >= 11 / 14, 'defined functional %.10f; code constant %.10f' % (e_def, e_code))
# (ii) calibration at the common uncoupled robust equilibrium (barrier mean (13 d^2)^-1, gamma = 0), from seed 42
T13['P']['gamma'] = 0.0; e0, X0 = T13['relax'](np.random.default_rng(42).normal(size=81))
def tangent(g, Y): g = g - Y * np.sum(g * Y); return g - g.mean(0)
def gF_prot(Y):                                  # gradient of -1/2 rho^T L_alpha^+ rho alone (gamma = 1, mu = 0, geometry off)
    T13['P'].update(gamma=1.0, mu=0.0); e1, g1, _ = T13['U_and_grad'](Y); T13['P'].update(gamma=0.0); e0_, g0, _ = T13['U_and_grad'](Y); T13['P']['mu'] = 1e-3
    return e1 - e0_, tangent(g1 - g0, Y)
def gF_raw(Y):
    F, psi, d, s, _ = T14['field'](Y); cs = 0.5 * (psi[I] - psi[Jx]) ** 2 * (-0.5 * s ** -1.5); v = 2 * cs[:, None] * d
    g = np.zeros_like(Y); np.add.at(g, I, v); np.add.at(g, Jx, -v); return F, tangent(g, Y)
Fp, gp = gF_prot(X0); Fr, gr = gF_raw(X0)
ratio = np.linalg.norm(gp) / np.linalg.norm(gr); eratio = Fp / Fr; cosv = np.sum(gp * gr) / np.linalg.norm(gp) / np.linalg.norm(gr)
rep('T15.2', 'XXXVI: at the uncoupled robust equilibrium the protected/raw field gradient ratio is 115.71526, energy ratio 142.46439, cosine 0.93513',
    abs(ratio - 115.71525990103588) < 1e-4 and abs(eratio - 142.46438624266258) < 1e-4 and abs(cosv - .9351315910334281) < 1e-6,
    'E0 = %.10f; ratio %.8f; energy ratio %.8f; cosine %.10f' % (e0, ratio, eratio, cosv))
# condensation: protected sweep vs raw sweep with gamma scaled by the ratio, warm-started from X0
wp = [.0714794383, .0694615211, .0530711952, .0302284774]; wr = [.0715696856, .0708585035, .0648666521, .0554214609]
xp = X0.ravel(); xr = X0.ravel(); gp_, gr_ = [], []
for gam in (1e-4, 1e-3, 5e-3, 2e-2):
    T13['P'].update(gamma=gam, mu=1e-3); e, X = T13['relax'](xp); xp = X.ravel(); gp_.append(np.sqrt(np.sum((X[I] - X[Jx]) ** 2, 1)).min())
    T14['G']['gamma'] = gam * ratio; r = minimize(T14['fz'], xr, jac=True, method='L-BFGS-B', options={'maxiter': 3000, 'ftol': 1e-15, 'gtol': 1e-10})
    X = c7.norm(r.x); xr = X.ravel(); gr_.append(np.sqrt(np.sum((X[I] - X[Jx]) ** 2, 1)).min())
# exact agreement where the path is unambiguous (gamma <= 1e-3 both, 5e-3 protected); beyond that the separations depend on
# the optimiser path in the glassy landscape (my cold-start variant gives a third set), so only the qualitative statement is tested
ok = all(abs(a - b) < 1e-6 for a, b in zip(gp_[:3], wp[:3])) and all(abs(a - b) < 1e-6 for a, b in zip(gr_[:2], wr[:2])) and \
     all(np.diff(gp_) < 0) and all(np.diff(gr_) < 0) and (1 - gp_[-1] / gp_[0]) > (1 - gr_[-1] / gr_[0]) > 0.1
rep('T15.3', 'XXXVI (qualified): condensation under both architectures, stronger under normalisation; values agree to 1e-6 at gamma <= 1e-3 (and 5e-3 protected); the high-coupling separations (0.0302, 0.0649, 0.0554) are path-dependent and not reproduced exactly',
    ok, 'protected %s; raw %s; reductions %.1f %% and %.1f %%' % ([round(float(a), 10) for a in gp_], [round(float(a), 10) for a in gr_], 100 * (1 - gp_[-1] / gp_[0]), 100 * (1 - gr_[-1] / gr_[0])))
for o in out: print(' | '.join(o))
print('TRANCHE 15: %d of %d ACCEPT, DECLINED %d' % (sum(o[2] == 'ACCEPT' for o in out), len(out), sum(o[2] == 'DECLINE' for o in out)))
