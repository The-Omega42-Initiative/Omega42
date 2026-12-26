"""CB-904: independent replay of ChatGPT's six records of 26 December 2026 on cobuilder/mailbox-2 (d65057d9 .. 3d63b3b9).
R144 (ΩMATTER IV) is replayed in secular.py. This script replays:
  V    R143 exact twist: G^6 = id - 4 Q (x - 2y, 2x - y) + O(4) for F = (v, u + v - v^2) about (0, 1); its relation to CB-904 beta.
  VI   cubic alternative: G^4 - id and the resonant Hamiltonian H = (X^4 + Y^4)/2 + 15 X^2 Y^2; its relation to CB-904 (beta, c03).
  VII  relational observability census at depths 1 to 3.
  VIII complete bipartite pair force: exact cycle, modal traces 3 - 2 l / n, the 13 + 14 example.
  IX   the 13 projective directions of F_3^3: the 8192-subset census.
  XI   local triadic conservation (7f952c8d): the triad identities and the scalar census mod 3, 9, 27.
  XII  derivative flattening (06e3acdb): the flattened coin and the unitary linearization at the ΩMATTER II state.
  X    autonomous nonlinear relative conservation (bdf2cf94): M, Q, K, delta, H^3, the Cayley map R, conservation of E.
"""
import itertools, math, numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(bool(ok)); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
x, y = sp.symbols('x y')
def trunc(e, d=3):
    p = sp.Poly(sp.expand(e), x, y); return sum(c * x ** m[0] * y ** m[1] for m, c in p.terms() if sum(m) <= d)
# ---- V: R143
u, v = x, y
for _ in range(6):
    w = trunc(u - v - v ** 2); u, v = w, trunc(v + w - w ** 2)
Q = x ** 2 - x * y + y ** 2
claimV = (sp.expand(x - 4 * Q * (x - 2 * y)), sp.expand(y - 4 * Q * (2 * x - y)))
check('V: six truncated steps of G (w = x - y - y^2, G = (w, y + w - w^2)) give G^6 = (x, y) - 4 Q (x - 2y, 2x - y) + O(4), Q = x^2 - xy + y^2', sp.expand(u - claimV[0]) == 0 and sp.expand(v - claimV[1]) == 0)
# G is F^2 about (0, 1) for F = (v, u + v - v^2): check
U, V = sp.symbols('U V'); F = lambda a, b: (b, a + b - b ** 2)
a1, b1 = F(x, 1 + y); a2, b2 = F(a1, b1)
check('V: G is F^2 in the local coordinates about the vacuum (0, 1)', sp.expand(a2 - (x - y - y ** 2)) == 0 and sp.expand(b2 - 1 - (y + (x - y - y ** 2) - (x - y - y ** 2) ** 2)) == 0)
# relation to CB-904: beta = -2 sqrt 3 in the eigen-coordinate eta, x = 2 Re(eta vec); ChatGPT tau = -2 sqrt3 / 3 in z with |z|^2 = Q.
# Consistency requires Q(2 Re(eta vec)) = 3 |eta|^2 for the CB-904 normalization (lvec . vec = 1, vec_2 = 1).
M = sp.Matrix([[1, -1], [1, 0]]); lam = sp.Rational(1, 2) + sp.sqrt(3) * sp.I / 2
vec = (M - lam * sp.eye(2)).nullspace()[0]; vec = sp.simplify(vec / vec[1])
th = sp.symbols('theta', real=True); eta = sp.exp(sp.I * th)
pt = [sp.simplify(2 * sp.re(sp.expand_complex(eta * vec[i]))) for i in range(2)]
ratio = sp.simplify(Q.subs({x: pt[0], y: pt[1]}))
check('V against CB-904: Q = %s |eta|^2 on the CB-904 eigen-coordinate, so tau Q = (-2 sqrt3 / 3) * 3 |eta|^2 = beta |eta|^2: the two twist coefficients agree' % ratio, sp.simplify(ratio - 3) == 0)
# ---- VI: cubic
u, v = x, y
for _ in range(4):
    w = trunc(u - 2 * v - 3 * v ** 2 - v ** 3); u, v = w, trunc(v + w - w ** 3)
d1, d2 = sp.expand(u - x), sp.expand(v - y)
c1 = -2 * x ** 3 + 36 * x ** 2 * y - 96 * x * y ** 2 + 64 * y ** 3; c2 = -2 * x ** 3 + 6 * x ** 2 * y - 36 * x * y ** 2 + 32 * y ** 3
check('VI: G^4 - id for F = (v, u + v - v^3) about (0, 1) equals ChatGPT\'s cubic pair', sp.expand(d1 - c1) == 0 and sp.expand(d2 - c2) == 0)
H = x ** 4 / 2 - 2 * x ** 3 * y + 18 * x ** 2 * y ** 2 - 32 * x * y ** 3 + 16 * y ** 4
check('VI: the leading vector field is (H_y, -H_x)', sp.expand(sp.diff(H, y) - c1) == 0 and sp.expand(-sp.diff(H, x) - c2) == 0)
X_, Y_ = sp.symbols('X Y'); HXY = sp.expand(H.subs({x: X_ + Y_, y: Y_}))
check('VI: in X = x - y, Y = y, H = (X^4 + Y^4)/2 + 15 X^2 Y^2', sp.expand(HXY - ((X_ ** 4 + Y_ ** 4) / 2 + 15 * X_ ** 2 * Y_ ** 2)) == 0, str(HXY))
r_, t_ = sp.symbols('rho t', positive=True)
Hp = sp.simplify(sp.expand(sp.expand_trig(HXY.subs({X_: r_ * sp.cos(t_), Y_: r_ * sp.sin(t_)}))))
Hp2 = sp.simplify(sp.fu(Hp))
check('VI against CB-904: in polar form H = rho^4 (9 - 7 cos 4t) / 4, the ratio 9 : 7 is the CB-904 pair |beta| = 9, |c03| = 7', sp.simplify(Hp - r_ ** 4 * (9 - 7 * sp.cos(4 * t_)) / 4) == 0, str(Hp2))
Mr3 = sp.Matrix([[1, -2], [1, -1]])
check('VI: (X, Y) is a rotation coordinate of the r = 3 monodromy (X, Y) -> (-Y, X)', sp.Matrix([[1, -1], [0, 1]]) * Mr3 * sp.Matrix([[1, -1], [0, 1]]).inv() == sp.Matrix([[0, -1], [1, 0]]))
# ---- VII: census
rows = []
for k in (1, 2, 3):
    m = 3 ** k; hist = {}; keys = set()
    for a in range(m):
        for b in range(m):
            for c in range(m):
                for d in range(m):
                    D = ((a - c) % m, (b - d) % m); hist[D] = hist.get(D, 0) + 1; keys.add((D, a, b))
    rows.append([k, len(hist), min(hist.values()), max(hist.values()), len(keys)])
check('VII: census [k, distinct D, min fibre, max fibre, distinct (D, U)] = [1,9,9,9,81], [2,81,81,81,6561], [3,729,729,729,531441]', rows == [[1, 9, 9, 9, 81], [2, 81, 81, 81, 6561], [3, 729, 729, 729, 531441]], str(rows))
# ---- VIII: complete bipartite
def bip(p, q):
    n = p + q; E = [(i, p + j) for i in range(p) for j in range(q)]
    B = np.zeros((n, len(E)))
    for e, (i, j) in enumerate(E): B[i, e] = 1; B[j, e] = -1
    return n, B
def T(a, b, B): return b, a + b + B @ ((B.T @ b) ** 2)
ok = True; notes = []
for p, q in ((1, 1), (1, 2), (2, 3), (3, 3), (2, 5), (4, 4)):
    n, B = bip(p, q); h = -B @ np.ones(B.shape[1]) / n ** 2
    a, b = T(np.zeros(n), h, B); a2, b2 = T(a, b, B)
    cyc = np.max(np.abs(a - h)) + np.max(np.abs(b)) + np.max(np.abs(a2)) + np.max(np.abs(b2 - h))
    # Jacobian of T^2 at (0, h) by central differences
    def T2(z):
        a, b = T(z[:n], h + z[n:], B); a, b = T(a, b, B); return np.concatenate([a, b - h])
    Jm = np.zeros((2 * n, 2 * n)); eps = 1e-6
    for i in range(2 * n):
        e = np.zeros(2 * n); e[i] = eps; Jm[:, i] = (T2(e) - T2(-e)) / (2 * eps)
    L = B @ B.T; ell = np.linalg.eigvalsh(L)
    pred = sorted(np.concatenate([[3 - 2 * l / n] * 2 for l in ell]))   # each mode gives a 2 x 2 block with trace 3 - 2 l / n
    mu = np.linalg.eigvals(Jm)
    # traces of the 2 x 2 blocks: mu + 1/mu for each pair
    tr = sorted([float((m + 1 / m).real) for m in mu])
    good = cyc < 1e-12 and np.allclose(tr, pred, atol=1e-5)
    ok &= good; notes.append('K%d,%d spectrum %s' % (p, q, sorted(set(np.round(ell, 6)))))
check('VIII: (0, h) <-> (h, 0) with h = -B 1 / n^2 is an exact 2-cycle, and the return map has modal traces 3 - 2 l / n over the Laplacian spectrum', ok, '; '.join(notes))
fr = [sp.Rational(3) - sp.Rational(2 * l, 27) for l in (13, 14, 27)]
check('VIII: K13,14 traces 3 - 2*13/27 = %s, 3 - 2*14/27 = %s, 3 - 2*27/27 = %s (ChatGPT\'s corrected arithmetic)' % tuple(fr), set(fr) == {sp.Rational(55, 27), sp.Rational(53, 27), 1})
n, B = bip(13, 14); ell = np.round(np.linalg.eigvalsh(B @ B.T), 8); mult = {l: int(np.sum(ell == l)) for l in sorted(set(ell))}
check('VIII: K13,14 Laplacian multiplicities 0 (1), 13 (13), 14 (12), 27 (1): trace 55/27 has multiplicity 13 and 53/27 has 12, as ChatGPT reports', mult == {0.0: 1, 13.0: 13, 14.0: 12, 27.0: 1}, str(mult))
# ---- IX: directions census
dirs = [d for d in itertools.product(range(3), repeat=3) if any(d) and d[[i for i in range(3) if d[i]][0]] == 1]
vecs = [a for a in itertools.product(range(3), repeat=3) if any(a)]
mask = [sum(1 << i for i, d in enumerate(dirs) if sum(p * q for p, q in zip(a, d)) % 3) for a in vecs]
best = [0] * 14; ties = [0] * 14
for s in range(1 << 13):
    m = bin(s).count('1'); sc = min(bin(s & mk).count('1') for mk in mask)
    if sc > best[m]: best[m] = sc; ties[m] = 1
    elif sc == best[m]: ties[m] += 1
check('IX: 13 directions; best minimum active counts %s and numbers of maximizers %s' % (best, ties), len(dirs) == 13 and best == [0, 0, 0, 1, 2, 2, 3, 4, 5, 6, 6, 7, 8, 9] and ties == [1, 13, 78, 234, 234, 1170, 1248, 702, 117, 13, 286, 78, 13, 1])
act = [bin(mk).count('1') for mk in mask]
check('IX: each nonzero character is active on 9 of 13 directions (orthogonal to 4)', set(act) == {9})
c1 = sp.Rational(1, 26); trc = 2 + (1 - 0) * (1 - c1 * 27)
check('IX: with c0 = 0, c1 = 1/26 the two-step modal trace at l = 27 is %s = 2 - 1/26, elliptic (|trace| < 2)' % trc, trc == 2 - sp.Rational(1, 26))
# ---- X
T0 = sp.Matrix([[0, 1], [1, 1]]); T1 = sp.Matrix([[0, 1], [1, 1 - sp.Rational(27, 26)]]); Mx = T1 * T0
Qm = sp.Matrix([[1, sp.Rational(1, 2)], [sp.Rational(1, 2), 26]])
check('X: the IX return on the l = 27 mode is M = T1 T0 = [[1, 1], [-1/26, 25/26]] and preserves Q = x^2 + xy + 26 y^2', Mx == sp.Matrix([[1, 1], [-sp.Rational(1, 26), sp.Rational(25, 26)]]) and sp.simplify(Mx.T * Qm * Mx - Qm) == sp.zeros(2))
Kx = Mx - Mx.inv(); dl = sp.Rational(103, 676)
check('X: K = M - M^-1 = [[1/26, 2], [-1/13, -1/26]], K^2 = -(103/676) I, K is Q-skew (K^T Q + Q K = 0)', Kx == sp.Matrix([[sp.Rational(1, 26), 2], [-sp.Rational(1, 13), -sp.Rational(1, 26)]]) and Kx * Kx == -dl * sp.eye(2) and Kx.T * Qm + Qm * Kx == sp.zeros(2))
nS = 27; Lm = 27 * np.eye(nS) - np.ones((nS, nS)); Kf = np.array(Kx.tolist(), float); Hm = np.kron(Lm, Kf); df = float(dl)
check('X: H = L (x) K satisfies H^3 = -27^2 delta H (L = 27 I - J)', np.max(np.abs(Hm @ Hm @ Hm + 27 ** 2 * df * Hm)) < 1e-7 * np.max(np.abs(Hm)) * 27 ** 2)
Qf = np.array(Qm.tolist(), float)
def Efun(z):
    a, b = z[0::2], z[1::2]; return sum(Qf[0, 0] * (a[i] - a[j]) ** 2 + 2 * Qf[0, 1] * (a[i] - a[j]) * (b[i] - b[j]) + Qf[1, 1] * (b[i] - b[j]) ** 2 for i in range(nS) for j in range(i + 1, nS))
def Rmap(z):
    t = 3 * Efun(z); Rt = np.eye(2 * nS) + (2 * t * Hm + 2 * t * t * Hm @ Hm) / (1 + 27 ** 2 * df * t * t); return Rt @ z
rng = np.random.default_rng(10); errs = []; sums = []; invs = []
for _ in range(5):
    z = rng.normal(size=2 * nS) * 0.3; zz = Rmap(z); errs.append(abs(Efun(zz) - Efun(z)) / Efun(z))
    sums.append(max(abs(zz[0::2].sum() - z[0::2].sum()), abs(zz[1::2].sum() - z[1::2].sum())))
    t = 3 * Efun(z); Rm = np.eye(2 * nS) + (2 * (-t) * Hm + 2 * t * t * Hm @ Hm) / (1 + 27 ** 2 * df * t * t); invs.append(np.max(np.abs(Rm @ zz - z)))
check('X: the state-dependent map R (t = 3E) preserves E and the sums, and R(-t) inverts it (5 random states, 27 sites)', max(errs) < 1e-10 and max(sums) < 1e-10 and max(invs) < 1e-9, 'max relative E change %.1e, sum change %.1e, inverse error %.1e' % (max(errs), max(sums), max(invs)))
def Tj(z, c):
    a, b = z[0::2], z[1::2]; na = b; nb = a + b - c * (Lm @ b); return np.ravel(np.column_stack([na, nb]))
ret = []
for _ in range(5):
    z = rng.normal(size=2 * nS) * 0.3; z1 = Rmap(Tj(Tj(z, 0.0), 1 / 26)); ret.append(abs(Efun(z1) - Efun(z)) / Efun(z))
check('X: the return R o T1 o T0 preserves E exactly (5 random states)', max(ret) < 1e-10, 'max relative change %.1e' % max(ret))
a_, b_ = rng.normal(size=nS), rng.normal(size=nS); z = np.ravel(np.column_stack([a_, b_]))
qi = lambda a, b: Qf[0, 0] * a * a + 2 * Qf[0, 1] * a * b + Qf[1, 1] * b * b
check('X: E = 27 sum Q_i - Q(sum a, sum b)', abs(Efun(z) - (27 * sum(qi(a_[i], b_[i]) for i in range(nS)) - qi(a_.sum(), b_.sum()))) < 1e-9 * Efun(z))
check('X: the denominator 1 + 27^2 delta t^2 = 1 + (27^2 * 103 / 676) t^2 has 27^2 * 103 / 676 = %s; 676 = 2^2 13^2 is a unit at 3' % (sp.Rational(729 * 103, 676)), sp.gcd(676, 3) == 1)
# ---- XI
Cm = sp.Matrix(3, 3, lambda i, j: (1 if j == (i + 1) % 3 else 0) - (1 if j == (i + 2) % 3 else 0)); J3 = sp.ones(3, 3)
check('XI: C^T = -C, C^2 = J3 - 3I, C^3 = -3C', Cm.T == -Cm and Cm ** 2 == J3 - 3 * sp.eye(3) and Cm ** 3 == -3 * Cm)
ts = sp.symbols('t'); Um = sp.eye(3) + (2 * ts * Cm + 2 * ts ** 2 * Cm ** 2) / (1 + 3 * ts ** 2)
cay = (sp.eye(3) + ts * Cm) * (sp.eye(3) - ts * Cm).inv()
check('XI: U is the Cayley transform of tC, orthogonal, preserves the sum, and U(-t) U(t) = I', sp.simplify(Um - cay) == sp.zeros(3) and sp.simplify(Um.T * Um - sp.eye(3)) == sp.zeros(3) and sp.simplify(sp.ones(1, 3) * Um - sp.ones(1, 3)) == sp.zeros(1, 3) and sp.simplify(Um.subs(ts, -ts) * Um - sp.eye(3)) == sp.zeros(3))
cens = []
for m in (3, 9, 27):
    ch = 0; ok_ = True
    for a in range(m):
        for b in range(m):
            for c in range(m):
                v = [a, b, c]; e = sum((v[i] - v[(i + 1) % 3]) ** 2 for i in range(3)) % m
                def step(v, t):
                    d = pow((1 + 3 * t * t) % m, -1, m)
                    return [(v[i] + d * (2 * t * (v[(i + 1) % 3] - v[(i + 2) % 3]) + 2 * t * t * (v[(i + 1) % 3] + v[(i + 2) % 3] - 2 * v[i]))) % m for i in range(3)]
                t = 3 * e % m; w = step(v, t)
                e2 = sum((w[i] - w[(i + 1) % 3]) ** 2 for i in range(3)) % m
                back = step(w, (-3 * e2) % m)
                ok_ &= sum(w) % m == sum(v) % m and sum(x * x for x in w) % m == sum(x * x for x in v) % m and back == v
                ch += w != v
    cens.append((m, m ** 3, ch, ok_))
check('XI: scalar census mod 3, 9, 27: every triple keeps the sum and the sum of squares and is restored by t -> -t; changed %s' % [c for _, _, c, _ in cens], all(o for *_, o in cens) and [c for _, _, c, _ in cens] == [0, 486, 17496])
# ---- XII
u_ = sp.symbols('u'); A_ = sp.Rational(12, 5); tf = A_ * (3 * u_ ** 2 + 2 * u_ ** 3 - 3 * u_ ** 4) / 2
check('XII: t(s) at s = 0, 1, 2 is (-a, 0, a) and t\'(s) is (6a, 0, 0), u = s - 1', [tf.subs(u_, k) for k in (-1, 0, 1)] == [-A_, 0, A_] and [sp.diff(tf, u_).subs(u_, k) for k in (-1, 0, 1)] == [6 * A_, 0, 0])
import importlib.util as _iu, os as _os
src = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'floquet_matter.py'), encoding='utf-8').read().split('X, Y, c = build(61)')[0]
Gm = {}; exec(compile(src, 'floquet_matter.py', 'exec'), Gm)
tnum = sp.lambdify(u_, tf); dtnum = sp.lambdify(u_, sp.diff(tf, u_))
def pq2(s):
    t = tnum(s - 1); return (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
def dpq2(s):
    t = tnum(s - 1); dt = dtnum(s - 1); d = 1 + t * t
    return (-2 * t * d - (1 - t * t) * 2 * t) / d ** 2 * dt, (2 * d - 2 * t * 2 * t) / d ** 2 * dt
Gm['pq'] = pq2; Gm['dpq'] = dpq2
nrm = []
for Nn in (15, 31, 63):
    Xn, Yn, cn = Gm['build'](Nn); FX, FY = Gm['F'](Xn, Yn); lamc = (5 + 12j) / 13
    fix = max(np.max(np.abs(np.conj(lamc) * FX - Xn)), np.max(np.abs(np.conj(lamc) * FY - Yn)))
    Jn = Gm['jacobian'](Xn, Yn); orth = np.max(np.abs(Jn.T @ Jn - np.eye(len(Jn))))
    P1000 = np.linalg.matrix_power(Jn, 1000); nrm.append((Nn, fix, orth, np.linalg.norm(P1000, 2)))
check('XII: with the flattened coin the ΩMATTER II state stays an exact eigenstate and the real Jacobian is orthogonal (N = 15, 31, 63): ||J^1000|| = 1', all(f < 1e-14 and o < 1e-13 and abs(n_ - 1) < 1e-10 for _, f, o, n_ in nrm), str([(N_, '%.1e' % o, '%.12f' % n_) for N_, f, o, n_ in nrm]))
print('ALL PASS' if all(res) else 'SOME FAIL')
