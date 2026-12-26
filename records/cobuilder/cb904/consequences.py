"""CB-904: consequences of the revised N2 and the remaining priorities, computed.
C1 (selection audit, D) under N1, revised N2 (the law is integral and area-preserving at both places), N3, N4 and N5, the
   admissible degrees are the even r (N4: v^r not affine mod 3 exactly for even r); the minimal one is r = 2; its coupling has a
   single class mod 9. The degrees readmitted by the revision are r = 2 mod 6 (2, 8, 14, ...); vacuum traces 3 - r.
C2 (depth tower, D) for r = 2 the map F(u, v) = (v, u + v + 2 eps v^2) is a bijection of (Z/3^k)^2 for k = 1..4 (inverse
   u = w - v - 2 eps v^2), a 3-adic isometry (unit Jacobian determinant -1), and the cycle lengths lift by orders of affine maps of F_3^2 (the CB-876
   lift law) from depth k to k + 1; cycle censuses compared with r = 4. The potential's 1/3 plays no part in the tower.
C3 (action and quantization, D) F has det DF = -1 for every r: it is anti-symplectic, so a variational (generating-function)
   form belongs to F^2. For r = 2 the generating potential eps v^3/3 has a denominator 3, so a phase quantization
   exp(2 pi i S / 3^k) is not defined on (Z/3^k)^2, while the permutation (Koopman) quantization of F is unitary at every depth
   (F is a bijection). Checked: the permutation matrix of F mod 3^k is unitary for k = 1..3.
C4 (normal-form energy, D) near the r = 2 vacuum the Birkhoff action |eta|^2 is invariant to third order (eta' = lambda eta
   (1 + i beta |eta|^2) + O(4), |lambda| = 1, beta real), so the local conserved quantity is the normal-form action, not a
   polynomial energy.
C5 (centre of mass, D) adding one native solution to both worlds maps solutions to solutions (the kick depends on the
   separation only): the growing collective motion is a symmetry orbit, so stability is posed modulo it. At the 3-adic place
   the collective motion is periodic with period 8 3^(k-1) (bounded); at the real place it grows like phi^n.
C6 (matter and radiation, D + X) a decorated chain whose every cell holds the r-vacuum dipole: linearized two-step monodromy of
   each Laplacian mode mu is [[1, 1], [1 - (r/2) mu, 2 - (r/2) mu]], trace 3 - (r/2) mu, elliptic iff 1 < (r/2) mu < 5.
   As mu -> 0 (long waves) the trace tends to 3: long-wavelength modes are hyperbolic for every r. Checked against the full
   Jacobians for r = 2 and r = 4 on 12 cells; band census.
"""
import itertools, math, numpy as np, sympy as sp
from collections import Counter
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
# C1
def affine_mod3(r): return all(((pow(a, r, 3) - (pow(1, r, 3) * a)) % 3) == 0 for a in range(3)) or all((pow(a, r, 3) - a * (pow(1, r, 3) - pow(0, r, 3)) - pow(0, r, 3)) % 3 == 0 for a in range(3))
adm = [r for r in range(2, 21) if not affine_mod3(r)]
classes = {r: len({frozenset((u * pow(2, (r - 1) * j, 9)) % 9 for j in range(6)) for u in (1, 2, 4, 5, 7, 8)}) for r in adm}
old = [r for r in adm if (r + 1) % 3 != 0]; readm = [r for r in adm if (r + 1) % 3 == 0]
ok = adm == list(range(2, 21, 2)) and min(adm) == 2 and classes[2] == 1 and readm == [2, 8, 14, 20] and old[0] == 4
check('C1 admissible degrees (N4) %s; previously admitted (3-integral potential) %s; readmitted %s; minimal 2 with %d coupling class; vacuum traces %s' % (adm[:6], old[:4], readm, classes[2], {r: 3 - r for r in readm}), ok)
# C2
def census(r, eps, m):
    seen = set(); lens = Counter()
    for a in range(m):
        for b in range(m):
            if (a, b) in seen: continue
            n = 0; z = (a, b)
            while True:
                seen.add(z); z = (z[1], (z[0] + z[1] + 2 * eps * pow(z[1], r, m)) % m); n += 1
                if z == (a, b): break
            lens[n] += 1
    return lens
ok = True; cen = {}
for r, eps in ((2, 5), (4, 5)):   # eps = 1/2 mod 3^k is 5 mod 9 etc.; use eps = (3^k + 1)/2 per modulus below
    rows = []
    for k in (1, 2, 3, 4):
        m = 3 ** k; e = (m + 1) // 2   # e = 1/2 mod m
        L = census(r, e, m); rows.append(dict(sorted(L.items())))
        ok &= sum(l * c for l, c in L.items()) == m * m   # bijection: every state lies on a cycle
    cen[r] = rows
for r in (2, 4): print('   r = %d, eps = 1/2: cycle censuses mod 3, 9, 27, 81: %s' % (r, cen[r]))
# lifting factors from depth k to k + 1 for r = 2
def cycles(r, e, m):
    seen = {}; out = []
    for a in range(m):
        for b in range(m):
            if (a, b) in seen: continue
            cyc = []; z = (a, b)
            while z not in seen:
                seen[z] = len(out); cyc.append(z); z = (z[1], (z[0] + z[1] + 2 * e * pow(z[1], r, m)) % m)
            out.append(cyc)
    return out, seen
fac = set()
for k in (1, 2, 3):
    m = 3 ** k; M = 3 * m
    cl, _ = cycles(2, (m + 1) // 2, m); ch, _ = cycles(2, (M + 1) // 2, M)
    lowlen = {}
    for c_ in cl:
        for z in c_: lowlen[z] = len(c_)
    for c_ in ch:
        z = c_[0]; fac.add(len(c_) // lowlen[(z[0] % m, z[1] % m)])
import itertools as it
agl = set()
for a, b, c, d, t1, t2 in it.product(range(3), repeat=6):
    if (a * d - b * c) % 3 == 0: continue
    z = (0, 0); seen = []
    # order of the affine map y -> My + t on F_3^2 = lcm of its cycle lengths
    from math import lcm
    L = 1
    for y0 in it.product(range(3), repeat=2):
        y = y0; n = 0
        while True:
            y = ((a * y[0] + b * y[1] + t1) % 3, (c * y[0] + d * y[1] + t2) % 3); n += 1
            if y == y0: break
        L = lcm(L, n)
    agl.add(L)
check('C2 r = 2 is a bijection at depths 1..4 (every state on a cycle); lifting factors from depth k to k + 1: %s, all among the orders %s of affine maps of F_3^2 (the CB-876 lift law)' % (sorted(fac), sorted(agl)), ok and fac <= agl)
# C3
ok = True
for k in (1, 2, 3):
    m = 3 ** k; e = (m + 1) // 2; n = m * m
    Pm = np.zeros((n, n))
    for a in range(m):
        for b in range(m):
            z2 = (b, (a + b + 2 * e * b * b) % m); Pm[z2[0] * m + z2[1], a * m + b] = 1
    ok &= np.allclose(Pm.T @ Pm, np.eye(n))
x = sp.symbols('x'); G = sp.Rational(1, 2) * x ** 3 / 3   # eps v^3 / 3 with eps = 1/2 (potential of the kick 2 eps v^2 / 2 ... per world)
ok &= sp.Poly(sp.integrate(2 * sp.Rational(1, 2) * x ** 2, x), x).LC().q % 3 == 0
check('C3 permutation quantization of F (r = 2) is unitary mod 3, 9, 27; the generating potential has a denominator divisible by 3 (no phase quantization on Z/3^k)', ok)
# C4: invariance of |eta|^2 to third order follows from the normal form (CB-904 birkhoff.py: c21/lambda = -2 sqrt(3) i, purely imaginary)
lam = sp.Rational(1, 2) + sp.sqrt(3) * sp.I / 2; beta = -2 * sp.sqrt(3); e_, eb = sp.symbols('e eb')
new = lam * e_ * (1 + sp.I * beta * e_ * eb); newb = sp.conjugate(lam) * eb * (1 - sp.I * beta * e_ * eb)
act = sp.expand(new * newb - e_ * eb)
act3 = sum(t for t in act.as_ordered_terms() if sp.Poly(t, e_, eb).total_degree() <= 3)
check('C4 the normal-form action |eta|^2 is invariant to third order near the r = 2 vacuum', sp.simplify(act3) == 0, 'change = %s (degree 4 and above only)' % sp.factor(act))
# C5
from fractions import Fraction as Fr
ok = True; rr = np.random.default_rng(5)
def pair_step(X, Y, eps, r):
    h = eps * (X[1] - Y[1]) ** r
    return (X[1], X[0] + X[1] + h), (Y[1], Y[0] + Y[1] - h)
for _ in range(20):
    X = (Fr(int(rr.integers(-3, 4))), Fr(int(rr.integers(-3, 4)))); Y = (Fr(int(rr.integers(-3, 4))), Fr(int(rr.integers(-3, 4))))
    Nn = (Fr(int(rr.integers(-3, 4))), Fr(int(rr.integers(-3, 4))))
    A_, B_ = X, Y; C_, D_ = (X[0] + Nn[0], X[1] + Nn[1]), (Y[0] + Nn[0], Y[1] + Nn[1]); Nv = Nn
    for n in range(8):
        A_, B_ = pair_step(A_, B_, Fr(1, 2), 2); C_, D_ = pair_step(C_, D_, Fr(1, 2), 2); Nv = (Nv[1], Nv[0] + Nv[1])
        ok &= C_ == (A_[0] + Nv[0], A_[1] + Nv[1]) and D_ == (B_[0] + Nv[0], B_[1] + Nv[1])
per = []
for k in (1, 2, 3, 4):
    m = 3 ** k; Mx = np.array([[1, 0], [0, 1]]); n = 0
    while True:
        Mx = (Mx @ np.array([[0, 1], [1, 1]])) % m; n += 1
        if (Mx == np.eye(2, dtype=int)).all(): break
    per.append(n)
ok &= per == [8 * 3 ** (k - 1) for k in (1, 2, 3, 4)]
check('C5 adding a native solution to both worlds maps solutions to solutions (20 random cases, 8 steps, exact); 3-adic period of the collective motion %s' % per, ok)
# C6
def chain(N):
    idx = {}
    for c in range(N): idx[('X', c)] = len(idx); idx[('Y', c)] = len(idx)
    for c in range(N): idx[('Z', c)] = len(idx)
    E = []
    for c in range(N):
        for g in ((c - 1) % N, c): E.append((idx[('X', c)], idx[('Z', g)])); E.append((idx[('Z', g)], idx[('Y', c)]))
    return idx, E
ok = True; bands = {}
for r in (2, 4):
    N = 12; idx, E = chain(N); n = len(idx)
    w = 0.5; s = -(1 / (2 * w)) ** (1 / (r - 1)) if r % 2 == 0 else None   # vacuum 2 w s^(r-1) = -1
    b = np.zeros(n)
    for c in range(N): b[idx[('X', c)]] = s; b[idx[('Y', c)]] = -s
    def H(bb):
        Hm = np.zeros((n, n))
        for i, j in E:
            g = w * r * (bb[i] - bb[j]) ** (r - 1); Hm[i, i] += g; Hm[j, j] += g; Hm[i, j] -= g; Hm[j, i] -= g
        return Hm
    def Jm(bb): return np.block([[np.zeros((n, n)), np.eye(n)], [np.eye(n), np.eye(n) + H(bb)]])
    Mon = Jm(np.zeros(n)) @ Jm(b)
    Lap = np.zeros((n, n))
    for i, j in E: Lap[i, i] += 1; Lap[j, j] += 1; Lap[i, j] -= 1; Lap[j, i] -= 1
    ok &= np.allclose(H(b), -(r / 2) * Lap)
    mus = np.linalg.eigvalsh(Lap); pred = []
    for mu in mus:
        Mm = np.array([[1, 1], [1 - (r / 2) * mu, 2 - (r / 2) * mu]]); pred += list(np.linalg.eigvals(Mm))
    got = np.linalg.eigvals(Mon)
    ok &= np.allclose(np.sort_complex(np.round(np.array(pred), 8)), np.sort_complex(np.round(got, 8)), atol=1e-6)
    ell = sum(1 for mu in mus if 1 < (r / 2) * mu < 5); hyp = len(mus) - ell
    bands[r] = (round(float(min(mus)), 3), round(float(max(mus)), 3), ell, hyp)
check('C6 dipole crystal: per-mode trace 3 - (r/2) mu matches the full monodromy (r = 2, 4; 12 cells); (min mu, max mu, elliptic modes, hyperbolic modes): %s; mu -> 0 gives trace 3 (hyperbolic) for every r' % bands, ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
