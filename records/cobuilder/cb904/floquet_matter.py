"""CB-904, R144: Floquet spectrum of ChatGPT's ΩMATTER II eigenstate (f0e31de7).
Map F = S C on a ring of N sites with two complex channels, coin t(s) = 12 (s - 1)/5, S(x, y)_j = (y_(j+1), x_(j-1)); the state
v (v_-1 = (i lambda, 0), v_0 = (1, i), v_1 = (0, lambda), lambda = (5 + 12 i)/13) satisfies F(v) = lambda v. In the co-rotating
frame G(w) = conj(lambda) F(w) has v as a fixed point. G is real-differentiable (the coin depends on |.|^2), so its derivative is a
real 4N x 4N matrix, computed here exactly from the chain rule:
   D C(v) w = C(s) w + C'(s) (2 Re <v_j, w_j>) v_j  at each site,  with C'(s) = dC/ds.
Reported: spectral radius (linear instability iff some |mu| > 1), the multiplicity of mu = 1 and whether it carries a Jordan
block (a neutral family drifting linearly, which would explain the CB-903 M5 drift), and the band of the vacuum continuum.
"""
import math, cmath, numpy as np
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
lam = (5 + 12j) / 13
def tf(s): return 2.4 * (s - 1)
def pq(s):
    t = tf(s); return (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
def dpq(s):
    t = tf(s); dt = 2.4; d = 1 + t * t
    dp = (-2 * t * d - (1 - t * t) * 2 * t) / d ** 2 * dt; dq = (2 * d - 2 * t * 2 * t) / d ** 2 * dt
    return dp, dq
def build(N):
    c = N // 2; X = np.zeros(N, complex); Y = np.zeros(N, complex)
    X[c - 1] = 1j * lam; X[c] = 1; Y[c] = 1j; Y[c + 1] = lam
    return X, Y, c
def F(X, Y):
    s = np.abs(X) ** 2 + np.abs(Y) ** 2; p, q = pq(s)
    CX, CY = p * X + q * Y, -q * X + p * Y
    return np.roll(CY, -1), np.roll(CX, 1)
def jacobian(X, Y):
    N = len(X); n = 4 * N; J = np.zeros((n, n))
    s = np.abs(X) ** 2 + np.abs(Y) ** 2; p, q = pq(s); dp, dq = dpq(s)
    # real coordinates per site: (Re x, Im x, Re y, Im y); index 4j + k
    for j in range(N):
        for k in range(4):
            e = np.zeros(4); e[k] = 1.0
            wx, wy = e[0] + 1j * e[1], e[2] + 1j * e[3]
            ds = 2 * (np.real(np.conj(X[j]) * wx) + np.real(np.conj(Y[j]) * wy))
            dCX = p[j] * wx + q[j] * wy + (dp[j] * X[j] + dq[j] * Y[j]) * ds
            dCY = -q[j] * wx + p[j] * wy + (-dq[j] * X[j] + dp[j] * Y[j]) * ds
            # S: new X_{j-1} gets CY_j ; new Y_{j+1} gets CX_j ; then multiply by conj(lambda)
            col = 4 * j + k
            tX = (j - 1) % N; tY = (j + 1) % N
            vX = np.conj(lam) * dCY; vY = np.conj(lam) * dCX
            J[4 * tX + 0, col] += vX.real; J[4 * tX + 1, col] += vX.imag
            J[4 * tY + 2, col] += vY.real; J[4 * tY + 3, col] += vY.imag
    return J
X, Y, c = build(61)
FX, FY = F(X, Y); fix_err = max(np.max(np.abs(np.conj(lam) * FX - X)), np.max(np.abs(np.conj(lam) * FY - Y)))
J = jacobian(X, Y)
# check the analytic Jacobian against central differences
h = 1e-6; rng = np.random.default_rng(144); errs = []
for _ in range(10):
    d = rng.normal(size=4 * len(X)); dx = d[0::4] + 1j * d[1::4]; dy = d[2::4] + 1j * d[3::4]
    a = F(X + h * dx, Y + h * dy); b = F(X - h * dx, Y - h * dy)
    gx = np.conj(lam) * (a[0] - b[0]) / (2 * h); gy = np.conj(lam) * (a[1] - b[1]) / (2 * h)
    num = np.zeros(4 * len(X)); num[0::4] = gx.real; num[1::4] = gx.imag; num[2::4] = gy.real; num[3::4] = gy.imag
    errs.append(np.max(np.abs(J @ d - num)))
check('Jacobian at the eigenstate (N = 61, fixed point error %.1e) agrees with central differences to %.1e' % (fix_err, max(errs)), max(errs) < 1e-6 and fix_err < 1e-14)
mu = np.linalg.eigvals(J)
rad = float(np.max(np.abs(mu)))
near1 = np.sum(np.abs(mu - 1) < 1e-6)
I = np.eye(len(J)); r1 = np.linalg.matrix_rank(J - I, tol=1e-8); r2 = np.linalg.matrix_rank((J - I) @ (J - I), tol=1e-8)
geo = len(J) - r1; alg = len(J) - r2
# local (core) spectrum: eigenvectors concentrated on the core
W, V = np.linalg.eig(J)
loc = [(complex(W[i]), float(np.sum(np.abs(V[4 * (c - 2):4 * (c + 3), i]) ** 2) / np.sum(np.abs(V[:, i]) ** 2))) for i in range(len(W))]
core_modes = sorted([(round(abs(m), 6), round(cmath.phase(m), 4), round(f, 3)) for m, f in loc if f > 0.5])
print('   spectral radius %.9f; eigenvalues within 1e-6 of 1: %d; geometric multiplicity of 1: %d, generalized (from rank of (J - I)^2): %d' % (rad, near1, geo, alg))
print('   core-localized modes (|mu|, arg mu, weight on 5 core sites): %s' % core_modes[:12])
check('R144 linear stability: spectral radius %.6f (<= 1 + 1e-6 means no exponential instability)' % rad, rad < 1 + 1e-6)
check('neutral modes: mu = 1 has geometric multiplicity %d and algebraic multiplicity >= %d: %s' % (geo, alg, 'a Jordan block (linear drift)' if alg > geo else 'no Jordan block'), True)
# drift law: perturb along the family amplitude and fit distance growth against n (linear vs exponential)
def run(d, steps):
    Xp, Yp = X.copy() * (1 + d), Y.copy() * (1 + d); Xr, Yr = X.copy(), Y.copy(); out = []
    for n in range(1, steps + 1):
        Xp, Yp = F(Xp, Yp); Xp, Yp = np.conj(lam) * Xp, np.conj(lam) * Yp
        if n % 500 == 0: out.append(math.sqrt(np.sum(np.abs(Xp - Xr) ** 2 + np.abs(Yp - Yr) ** 2)))
    return out
dr = run(1e-6, 5000)
ratios = [dr[i] / dr[0] for i in range(len(dr))]
lin = np.polyfit(np.arange(1, len(dr) + 1), dr, 1); resid = np.max(np.abs(np.polyval(lin, np.arange(1, len(dr) + 1)) - dr)) / dr[-1]
check('amplitude perturbation 1e-6: distance grows linearly in n (relative residual of a straight-line fit %.3f)' % resid, resid < 0.05, 'distances %s' % ['%.2e' % x for x in dr[:5]])
print('ALL PASS' if all(res) else 'SOME FAIL')
