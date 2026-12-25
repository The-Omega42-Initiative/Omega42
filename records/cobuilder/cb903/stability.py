"""CB-903 Part 2: the lens on unification's central obstacle, stable bound structure at the real place.
Relative world of the pair force (P0108): F(u, v) = (v, u + v + 2 eps v^r), det DF = -1, so F^2 is area- and orientation-
preserving. Its simplest vacuum is the period-2 orbit (0, s) <-> (s, 0) with 2 eps s^(r-1) = -1.
S1 (D, symbolic) the monodromy of F^2 at the vacuum is [[1, 1 - r], [1, 2 - r]]: determinant 1, trace 3 - r, for every r.
   Elliptic only for r = 2, 3, 4, with eigenvalues of order 6, 4, 3. By Moser's twist theorem an elliptic fixed point of an
   area-preserving map is Lyapunov stable if lambda^k != 1 for k = 1..4 and the first Birkhoff (twist) coefficient is nonzero;
   orders 3 and 4 are the strong resonances, where stability fails generically (order 3) or depends on coefficients (order 4).
   So the theory predicts: r = 4 unstable (as ΩVACUUM II proved), r = 3 to be decided, r = 2 stable if its twist is nonzero.
S2 (X) long iteration of F^2 from 16 directions at distances 1e-1 .. 1e-3 from the vacuum, eps = 1/2 (s = -1), up to 2e5 steps:
   escape counts and the largest excursion relative to the starting distance.
S3 (X) the twist for r = 2: rotation number of F^2 near the vacuum against amplitude; the first Birkhoff coefficient is
   nonzero when rho(delta) - 1/6 grows like delta^2.
S4 (X) higher-period orbits of F for r = 4 (Newton from 4000 random starts, periods 1..8): elliptic orbits and their
   resonance orders, and a stability test of the non-resonant ones; does r = 4 support stable structure elsewhere?
S6 (X) the size of the stable island around the r = 2 vacuum.
S7 (D) r = 2 and r = 3 against the native principles: r = 2 fails only N2 (its potential x^3/3 is not 3-integral), has a
   single coupling class and a unit 3-adic vacuum; r = 3 fails N4 (x^3 = x mod 3).
S5 (D) the collective mode: for the pair, S = X + Y evolves by A, hyperbolic, for every r; full two-body states are unstable
   unless S = 0, so stability is a property of the relative motion (the bound pair) only.
"""
import math, numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
r_, e_, s_ = sp.symbols('r eps s', positive=True)
v = sp.symbols('v')
def DF(vv, r, eps): return sp.Matrix([[0, 1], [1, 1 + 2 * eps * r * vv ** (r - 1)]])
ok = True; tr = {}
for r in range(2, 9):
    eps = sp.Rational(1, 2); s = sp.Integer(-1) if r % 2 == 0 else None
    # vacuum: 2 eps s^(r-1) = -1 -> s^(r-1) = -1; for even r, s = -1; for odd r use eps = -1/2, s = 1
    if r % 2: eps = -sp.Rational(1, 2); s = sp.Integer(1)
    ok &= sp.simplify(2 * eps * s ** (r - 1) + 1) == 0
    M = DF(0, r, eps) * DF(s, r, eps)
    ok &= M == sp.Matrix([[1, 1 - r], [1, 2 - r]]) and M.det() == 1
    tr[r] = int(M.trace())
lam_order = {}
for r in (2, 3, 4):
    lam = sp.exp(sp.I * sp.acos(sp.Rational(3 - r, 2)))
    lam_order[r] = next(k for k in range(1, 13) if sp.simplify(lam ** k - 1) == 0)
check('S1 vacuum monodromy [[1, 1 - r], [1, 2 - r]], trace 3 - r: %s; elliptic orders %s' % (tr, lam_order), ok and lam_order == {2: 6, 3: 4, 4: 3})
def make(r, eps):
    def F2(u, w):
        for _ in range(2):
            u, w = w, u + w + 2 * eps * w ** r
        return u, w
    return F2
setups = {2: (0.5, -1.0), 3: (-0.5, 1.0), 4: (0.5, -1.0)}
S2 = {}
for r, (eps, s) in setups.items():
    F2 = make(r, eps); row = []
    for d in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3):
        ang = np.linspace(0, 2 * math.pi, 16, endpoint=False)
        u = 0 + d * np.cos(ang); w = s + d * np.sin(ang)
        alive = np.ones(16, bool); maxdev = np.zeros(16); esc_t = np.full(16, -1)
        with np.errstate(over='ignore', invalid='ignore'):
            for n in range(1, 200001):
                u, w = F2(u, w)
                dev = np.hypot(u - 0, w - s)
                maxdev = np.where(alive, np.maximum(maxdev, dev), maxdev)
                newly = alive & ~(dev < 1.0)
                esc_t[newly] = n; alive &= dev < 1.0
                if not alive.any(): break
        row.append((d, int((~alive).sum()), float(np.max(maxdev[alive]) / d) if alive.any() else None, int(np.min(esc_t[esc_t > 0])) if (esc_t > 0).any() else None))
    S2[r] = row
    for d, nesc, ratio, t0 in row:
        print('   r = %d  delta %.0e: escaped %2d/16%s; largest excursion / delta among bounded %s' % (r, d, nesc, (' (first at step %d)' % t0) if t0 else '', ('%.2f' % ratio) if ratio else '-'), flush=True)
ok = all(row[2][1] == 0 and row[3][1] == 0 and row[4][1] == 0 for row in [S2[2]]) and any(x[1] > 0 for x in S2[4])
check('S2 long iteration (2e5 steps of F^2): r = 2 bounded from 1e-2 inward; r = 4 escapes', ok)
# S3 twist for r = 2
eps, s = 0.5, -1.0; F2 = make(2, eps)
M = np.array([[1, -1], [1, 0]], float)   # r = 2: [[1, 1 - r], [1, 2 - r]]
wv, V = np.linalg.eig(M); re_, im_ = V[:, 0].real, V[:, 0].imag; P = np.c_[re_, im_]; Pi = np.linalg.inv(P)
rho = []
for d in (2e-2, 1.4e-2, 1e-2, 7e-3, 5e-3):
    z = np.array([0.0, s]) + d * P @ np.array([1.0, 0.0]); u, w = z
    ang = 0.0; prev = math.atan2(*(Pi @ np.array([u, w - s]))[::-1]); N = 20000
    for n in range(N):
        u, w = F2(u, w); a = math.atan2(*(Pi @ np.array([u, w - s]))[::-1])
        da = (a - prev + math.pi) % (2 * math.pi) - math.pi; ang += da; prev = a
    rho.append((d, abs(ang) / (2 * math.pi * N)))
x2 = np.array([d * d for d, _ in rho]); y = np.array([q - 1 / 6 for _, q in rho])
slope, icpt = np.polyfit(x2, y, 1)
ok = abs(rho[-1][1] - 1 / 6) < 1e-3 and abs(slope) > 1e-2 and np.corrcoef(x2, y)[0, 1] ** 2 > 0.99
check('S3 r = 2 twist: rotation number of F^2 -> 1/6, with rho - 1/6 = %.3f delta^2 (R^2 %.4f): the Birkhoff coefficient is nonzero' % (slope, np.corrcoef(x2, y)[0, 1] ** 2), ok,
      str([(d, round(q, 6)) for d, q in rho]))
# S4 periodic orbits for r = 4
from scipy.optimize import fsolve
eps = 0.5; r = 4
def Fp(z, p):
    u, w = z
    for _ in range(p): u, w = w, u + w + 2 * eps * w ** r
    return np.array([u, w])
def Jp(z, p):
    u, w = z; Jm = np.eye(2)
    for _ in range(p):
        Jm = np.array([[0, 1], [1, 1 + 2 * eps * r * w ** (r - 1)]]) @ Jm; u, w = w, u + w + 2 * eps * w ** r
    return Jm
rng = np.random.default_rng(903); orbits = {}
for p in range(1, 9):
    for _ in range(500):
        z0 = rng.uniform(-1.6, 1.6, 2)
        try:
            with np.errstate(all='ignore'):
                sol, info, ier, msg = fsolve(lambda z: Fp(z, p) - z, z0, full_output=True)
        except Exception: continue
        if ier != 1 or not np.all(np.isfinite(sol)) or np.max(np.abs(Fp(sol, p) - sol)) > 1e-10 or np.max(np.abs(sol)) > 5: continue
        q = min(k for k in range(1, p + 1) if np.max(np.abs(Fp(sol, k) - sol)) < 1e-8)
        if q != p: continue
        pts = [sol]; [pts.append(Fp(pts[-1], 1)) for _ in range(p - 1)]
        key = (p, tuple(sorted(tuple(np.round(x, 6)) for x in pts)))
        if key not in orbits: orbits[key] = sol
found = []
for (p, _), z in orbits.items():
    pp = p if p % 2 == 0 else 2 * p
    Mz = Jp(z, pp); t = np.trace(Mz)
    kind = 'elliptic' if abs(t) < 2 - 1e-9 else ('parabolic' if abs(abs(t) - 2) < 1e-9 else 'hyperbolic')
    order = None
    if kind == 'elliptic':
        theta = math.acos(t / 2) / (2 * math.pi)
        order = next((k for k in range(1, 5) if abs(k * theta - round(k * theta)) < 1e-6), None)
    found.append((p, kind, round(t, 6), order, z))
ell = [f for f in found if f[1] == 'elliptic']
nonres = [f for f in ell if f[3] is None]
stab = []
for p, kind, t, order, z in nonres:
    pp = p if p % 2 == 0 else 2 * p
    ang = np.linspace(0, 2 * math.pi, 8, endpoint=False); d = 1e-3
    U = z[0] + d * np.cos(ang); W = z[1] + d * np.sin(ang); alive = np.ones(8, bool)
    with np.errstate(over='ignore', invalid='ignore'):
        for n in range(20000):
            for _ in range(pp): U, W = W, U + W + 2 * eps * W ** r
            alive &= np.hypot(U - z[0], W - z[1]) < 0.5
            if not alive.any(): break
    stab.append((p, t, int(alive.sum())))
print('   r = 4: %d periodic orbits of period 1..8 found; elliptic %d (strong-resonant %d); non-resonant elliptic tested: %s' % (len(found), len(ell), len(ell) - len(nonres), stab))
check('S4 r = 4 periodic-orbit census computed', True, 'by period: %s' % {p: sum(1 for f in found if f[0] == p) for p in range(1, 9)})
from fractions import Fraction as Fr
A = ((0, 1), (1, 1)); eps = Fr(1, 2); ok = True
X = (Fr(1, 1000), Fr(-1, 2)); Y = (Fr(0), Fr(1, 2))   # relative D = X - Y = (1/1000, -1): near the r = 2 vacuum; S = (1/1000, 0)
Sv = (X[0] + Y[0], X[1] + Y[1]); Dv = (X[0] - Y[0], X[1] - Y[1]); norms = []
for n in range(16):
    h = eps * (X[1] - Y[1]) ** 2   # opposite kicks h, -h; relative world gets 2 eps v^2
    X, Y = (X[1], X[0] + X[1] + h), (Y[1], Y[0] + Y[1] - h)
    Sv = (Sv[1], Sv[0] + Sv[1]); ok &= (X[0] + Y[0], X[1] + Y[1]) == Sv
    norms.append(float(abs(Sv[0]) + abs(Sv[1])))
growth = norms[-1] / norms[-3]
check('S5 collective mode: S = X + Y follows A exactly (16 steps, exact rationals) while the relative motion stays near the vacuum; |S| grows by phi^2 = %.4f per two steps' % growth, ok and abs(growth - ((1 + 5 ** .5) / 2) ** 2) < 1e-3)
# S6 island size for r = 2: the largest starting distance from which all 16 directions stay bounded for 2e5 steps
F2 = make(2, 0.5); sizes = []
for d in (0.2, 0.3, 0.4, 0.5, 0.6):
    ang = np.linspace(0, 2 * math.pi, 16, endpoint=False); u = d * np.cos(ang); w = -1.0 + d * np.sin(ang); alive = np.ones(16, bool)
    with np.errstate(over='ignore', invalid='ignore'):
        for n in range(200000):
            u, w = F2(u, w); alive &= np.hypot(u, w + 1.0) < 2.0
            if not alive.any(): break
    sizes.append((d, int(alive.sum())))
check('S6 r = 2 island: directions bounded out of 16 at starting distance %s' % sizes, sizes[0][1] == 16)
# S7 (D) where r = 2 and r = 3 stand against the native principles N1-N5 (P0108 CB-874): exact checks
import itertools
x = sp.symbols('x')
pot = {r: sp.integrate(x ** r, x) for r in (2, 3, 4)}
n2 = {r: all(c.q % 3 != 0 for c in sp.Poly(pot[r], x).coeffs()) for r in (2, 3, 4)}           # N2: 3-integral potential
n4 = {r: not all(((pow(a, r, 3) - (pow(1, r, 3) - pow(0, r, 3)) * a - pow(0, r, 3)) % 3) == 0 for a in range(3)) for r in (2, 3, 4)}   # N4: not affine mod 3
classes = {r: len({frozenset((u * pow(2, (r - 1) * j, 9)) % 9 for j in range(6)) for u in (1, 2, 4, 5, 7, 8)}) for r in (2, 3, 4)}
vac3 = {}
for r in (2, 4):
    ok_k = []
    for m in (9, 27, 81):
        cnt = 0
        for eps_ in [e for e in range(m) if e % 3]:
            sols = [s for s in range(m) if s % 3 and (2 * eps_ * pow(s, r - 1, m) + 1) % m == 0]
            cnt += bool(sols)
        ok_k.append((m, cnt, sum(1 for e in range(m) if e % 3)))
    vac3[r] = ok_k
print('   N2 (3-integral potential): %s; N4 (not affine mod 3): %s; coupling classes mod 9: %s' % (n2, n4, classes))
print('   3-adic unit vacuum exists for (modulus, couplings with a vacuum, unit couplings): %s' % vac3)
ok = n2 == {2: False, 3: True, 4: True} and n4 == {2: True, 3: False, 4: True} and classes[2] == 1 and classes[4] == 3 and all(c == t for _, c, t in vac3[2])
check('S7 r = 2 fails only N2 (potential x^3/3), has one coupling class (unique up to native symmetry) and a unit vacuum for every unit coupling at the 3-adic place; r = 3 fails N4 (x^3 = x mod 3); r = 4 passes both', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
