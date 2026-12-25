"""CB-903: recompute ChatGPT ΩMATTER (918f81c2) and ΩMATTER II (f0e31de7), and test the stability of the exact eigenstate.
M1 (ΩMATTER D1) flip-flop chain with constant coin C = [[p, q], [-q, p]]: the Bloch matrix U(k) = [[-q e^ik, p e^ik],
   [p e^-ik, q e^-ik]] has eigenvalues on the unit circle with sin(theta) = -q sin k; q = 0 gives flat bands +-1.
M2 (ΩMATTER D2) in the gap |sin theta| > |q0|, k = +-pi/2 + i kappa with cosh kappa = |sin theta / q0| solves the dispersion.
M3 (ΩMATTER II D1, D2, exact, sympy) coin t(s) = 12 (s - 1)/5; vacuum p0 = -119/169, q0 = -120/169; the state
   v_-1 = (i lambda, 0), v_0 = (1, i), v_1 = (0, lambda), lambda = (5 + 12 i)/13 satisfies F(v) = lambda v exactly, F = S C,
   S(x, y)_j = (y_(j+1), x_(j-1)); total E = 4; |Im lambda| = 12/13 > |q0| = 120/169 (in the gap).
M4 (ΩMATTER II D3) the family t = a(s - 1): lambda^2 = (1 + i a)^2/(1 + a^2) at the center, in the gap iff a^2 > 3 (checked for 400 a).
M5 (CB-903, X) stability of the eigenstate: on a 201-site ring, perturb v by relative noise 1e-6 .. 1e-2 on sites -3..3 and
   iterate 20000 steps; fraction of E remaining on sites -1..1, distance from the co-rotating orbit lambda^n v, and the same
   distance up to a global phase (the orbit's own symmetry).
"""
import math, cmath, numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
ok = True
for q in np.linspace(-1, 1, 21):
    p = math.sqrt(1 - q * q)
    for k in np.linspace(-math.pi, math.pi, 41):
        U = np.array([[-q * cmath.exp(1j * k), p * cmath.exp(1j * k)], [p * cmath.exp(-1j * k), q * cmath.exp(-1j * k)]])
        for lam in np.linalg.eigvals(U):
            ok &= abs(abs(lam) - 1) < 1e-12 and abs(lam ** 2 + 2j * q * math.sin(k) * lam - 1) < 1e-12
            ok &= abs(lam.imag + q * math.sin(k)) < 1e-9
check('M1 Bloch eigenvalues on the unit circle with sin theta = -q sin k (861 (q, k) pairs)', ok)
ok = True; q0 = 0.4
for th in np.linspace(math.asin(q0) + 0.01, math.pi / 2, 20):
    kap = math.acosh(abs(math.sin(th) / q0))
    lam = cmath.exp(1j * th)
    # sin k must equal -sin(theta)/q0; k = -pi/2 + i kappa gives -cosh kappa, k = +pi/2 + i kappa gives +cosh kappa
    ok &= any(abs(lam ** 2 + 2j * q0 * cmath.sin(sg * math.pi / 2 + 1j * kap) * lam - 1) < 1e-9 for sg in (1, -1))
    ok &= abs(lam ** 2 + 2j * (-q0) * cmath.sin(math.pi / 2 + 1j * kap) * lam - 1) < 1e-9   # for q0 < 0 the + sign works
check('M2 evanescent modes in the gap: cosh kappa = |sin theta / q0| solves the dispersion', ok)
I = sp.I; lam = (5 + 12 * I) / 13
def tfun(s): return sp.Rational(12, 5) * (s - 1)
def coin(x, y):
    s = sp.simplify(abs(x) ** 2 + abs(y) ** 2); t = tfun(s); p = (1 - t * t) / (1 + t * t); q = 2 * t / (1 + t * t)
    return sp.simplify(p * x + q * y), sp.simplify(-q * x + p * y)
L = 9; c = 4
v = [(0, 0)] * L; v[c - 1] = (I * lam, 0); v[c] = (1, I); v[c + 1] = (0, lam)
Cv = [coin(*xy) for xy in v]
Fv = [(Cv[(j + 1) % L][1], Cv[(j - 1) % L][0]) for j in range(L)]
ok = all(sp.simplify(Fv[j][0] - lam * v[j][0]) == 0 and sp.simplify(Fv[j][1] - lam * v[j][1]) == 0 for j in range(L))
t0 = tfun(0); p0 = (1 - t0 ** 2) / (1 + t0 ** 2); q0s = 2 * t0 / (1 + t0 ** 2)
Etot = sum(sp.simplify(abs(x) ** 2 + abs(y) ** 2) for x, y in v)
ok &= p0 == sp.Rational(-119, 169) and q0s == sp.Rational(-120, 169) and Etot == 4 and sp.im(lam) > abs(q0s)
check('M3 exact eigenstate F(v) = lambda v (sympy), vacuum p0 = %s, q0 = %s, E = %s, |Im lambda| = 12/13 > |q0|' % (p0, q0s, Etot), ok)
ok = True
for a in np.linspace(-6, 6, 400):
    if abs(a) < 1e-9: continue
    lam_a = (1 + 1j * a) / math.sqrt(1 + a * a); t = a; p = (1 - t * t) / (1 + t * t); q = 2 * t / (1 + t * t)
    ok &= abs((p + 1j * q) - lam_a ** 2) < 1e-12
    q0a = 2 * (-a) / (1 + a * a); gap = abs(lam_a.imag) > abs(q0a)
    ok &= gap == (a * a > 3)
check('M4 family t = a(s - 1): center phase lambda^2, gap iff a^2 > 3', ok)
# M5 stability, floating point, complex channels
def coin_np(X, Y):
    s = np.abs(X) ** 2 + np.abs(Y) ** 2; t = 2.4 * (s - 1); p = (1 - t * t) / (1 + t * t); q = 2 * t / (1 + t * t)
    return p * X + q * Y, -q * X + p * Y
def Fnp(X, Y):
    CX, CY = coin_np(X, Y); return np.roll(CY, -1), np.roll(CX, 1)
N = 201; c = 100; lamc = (5 + 12j) / 13
X0 = np.zeros(N, complex); Y0 = np.zeros(N, complex)
X0[c - 1] = 1j * lamc; X0[c] = 1; Y0[c] = 1j; Y0[c + 1] = lamc
X, Y = Fnp(X0, Y0); exact_err = max(np.max(np.abs(X - lamc * X0)), np.max(np.abs(Y - lamc * Y0)))
rng = np.random.default_rng(903); rows = []
for d in (0.0, 1e-6, 1e-4, 1e-2):
    X = X0.copy(); Y = Y0.copy()
    sl = slice(c - 3, c + 4)
    X[sl] += d * (rng.normal(size=7) + 1j * rng.normal(size=7)); Y[sl] += d * (rng.normal(size=7) + 1j * rng.normal(size=7))
    E0 = np.sum(np.abs(X) ** 2 + np.abs(Y) ** 2); core = []; dist = []; odist = []
    Xr, Yr = X0.copy(), Y0.copy()
    for n in range(1, 20001):
        X, Y = Fnp(X, Y); Xr, Yr = lamc * Xr, lamc * Yr
        if n in (10, 100, 1000, 3000, 20000):
            core.append(float(np.sum(np.abs(X[c - 1:c + 2]) ** 2 + np.abs(Y[c - 1:c + 2]) ** 2) / E0))
            dist.append(float(math.sqrt(np.sum(np.abs(X - Xr) ** 2 + np.abs(Y - Yr) ** 2))))
            ov = np.vdot(np.r_[Xr, Yr], np.r_[X, Y]); ph = ov / abs(ov) if abs(ov) > 0 else 1   # best global phase
            odist.append(float(math.sqrt(np.sum(np.abs(X - ph * Xr) ** 2 + np.abs(Y - ph * Yr) ** 2))))
    Ef = np.sum(np.abs(X) ** 2 + np.abs(Y) ** 2)
    rows.append((d, core, dist, odist, float(abs(Ef - E0))))
    print('   noise %.0e: core fraction at steps 10, 100, 1000, 3000, 20000: %s; distance from lambda^n v: %s; up to a global phase: %s; |E drift| %.1e' % (d, [round(x, 5) for x in core], ['%.1e' % x for x in dist], ['%.1e' % x for x in odist], abs(Ef - E0)), flush=True)
check('M5 stability test computed (one float step reproduces the eigenstate to %.1e)' % exact_err, exact_err < 1e-12)
print('ALL PASS' if all(res) else 'SOME FAIL')
