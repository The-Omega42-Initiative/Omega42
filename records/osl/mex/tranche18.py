"""MEX tranche 18 (Claude): independent check of ChatGPT's XLVI (proposed DZ-038, conditional linear oscillation spectrum)
with the independent code of up_claude_14/16 (equilibrium, quotient Hessian, native action U). Own velocity-Verlet test
with my own initial condition (XLVI's is not published), checked for second-order convergence and energy drift."""
import os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'up'))
import up_claude_14 as m
out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'ACCEPT' if ok else 'DECLINE', ev))
X = m.c12.native(1); m.P['rho'] = m.a; x = X.ravel()
for gam in (0.1, 1.0): m.P['gamma'] = gam; X = m.relax(x); x = X.ravel()
Q, K = m.hessQ(X); w, V = np.linalg.eigh(K); om = np.sqrt(w)
rep('T18.1', 'XLVI: all 74 quotient frequencies positive, range 0.15198748 to 1.6502148', w[0] > 0 and abs(om[0] - .15198748) < 2e-7 and abs(om[-1] - 1.6502148) < 2e-6,
    'omega min %.8f max %.7f' % (om[0], om[-1]))
R = m.c11.coherence(X)[2]; g3 = m.c11.g3
def U(dx):
    d = dx.reshape(27, 3); o = np.zeros_like(d); o[g3] = d @ R.T; return o.ravel()
Ut = Q.T @ np.column_stack([U(e) for e in np.eye(81)]) @ Q
orth = np.linalg.norm(Ut.T @ Ut - np.eye(74)); o13 = np.linalg.norm(np.linalg.matrix_power(Ut, 13) - np.eye(74)); comm = np.linalg.norm(Ut @ K - K @ Ut) / np.linalg.norm(K)
dims = [int(round(np.trace(sum((1 if j == 0 else 2 * np.cos(2 * np.pi * j * n / 13)) * np.linalg.matrix_power(Ut, n) for n in range(13)) / 13))) for j in range(7)]
rep('T18.2', 'XLVI: U orthogonal on the quotient, U^13 = I, [U, K] small, family dimensions 4, 10, 12, 12, 12, 12, 12', orth < 1e-12 and o13 < 1e-12 and comm < 1e-7 and dims == [4, 10, 12, 12, 12, 12, 12],
    'orthogonality %.1e, order-13 residual %.1e, commutator %.1e, dims %s' % (orth, o13, comm, dims))
rng = np.random.default_rng(18); q0 = rng.normal(size=74) * 1e-3; v0 = rng.normal(size=74) * 1e-3; T = 10.0
c0, s0 = V.T @ q0, V.T @ v0; exact = V @ (c0 * np.cos(om * T) + s0 / om * np.sin(om * T)); E0 = 0.5 * v0 @ v0 + 0.5 * q0 @ K @ q0
errs, drifts = [], []
for dt in (0.02, 0.01, 0.005):
    q, v = q0.copy(), v0.copy(); a = -K @ q; dmax = 0
    for _ in range(int(round(T / dt))):
        v += 0.5 * dt * a; q += dt * v; a = -K @ q; v += 0.5 * dt * a
        dmax = max(dmax, abs(0.5 * v @ v + 0.5 * q @ K @ q - E0) / E0)
    errs.append(np.linalg.norm(q - exact) / np.linalg.norm(exact)); drifts.append(dmax)
ratios = [errs[0] / errs[1], errs[1] / errs[2]]
rep('T18.3', 'XLVI: velocity Verlet is second order (error ratio ~4 per halving) with bounded energy drift (my own initial condition)', all(3.6 < r < 4.4 for r in ratios) and all(3.6 < drifts[k] / drifts[k + 1] < 4.4 for k in range(2)),
    'errors %s, ratios %s, max drift %s' % (['%.3e' % e for e in errs], ['%.3f' % r for r in ratios], ['%.3e' % d for d in drifts]))
Kn = K - (w[0] + 0.02310019303) * np.outer(V[:, 0], V[:, 0])
rep('T18.4', 'XLVI negative control: flipping the smallest stiffness eigenvalue to -0.02310019303 is detected', np.linalg.eigvalsh(Kn)[0] < 0 and abs(np.linalg.eigvalsh(Kn)[0] + .02310019303) < 1e-9, 'flipped eigenvalue %.11f' % np.linalg.eigvalsh(Kn)[0])
for o in out: print(' | '.join(o))
print('TRANCHE 18: %d of %d ACCEPT, DECLINED %d' % (sum(o[2] == 'ACCEPT' for o in out), len(out), sum(o[2] == 'DECLINE' for o in out)))
