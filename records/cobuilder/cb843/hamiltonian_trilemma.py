#!/usr/bin/env python3
"""CB-843 (R49, R37): which couplings of two worlds are Hamiltonian, and what that costs at the prime 3.
Write one step as the native step followed by a kick of the momenta by a force f(q) of the positions, q = (b, d) after the step.
H1 a kick (q, p) -> (q, p + f(q)) is symplectic iff the Jacobian of f is symmetric, i.e. f = grad V. The P0108 kick f = (e b d, e b d)
   has Jacobian [[e d, e b], [e d, e b]]: not symmetric, so T_e is not Hamiltonian and has no Weil (Egorov) quantization.
H2 a common kick f = (h, h) is a gradient iff h depends on b + d only; at quadratic order h = (beta/2)(b + d)^2, V = beta (b + d)^3 / 6.
H3 V has 3-integral coefficients iff 3 | beta: an integral Hamiltonian common quadratic kick is weak.
H4 weak quadratic kicks are invisible: census of h = (3/2)(b + d)^2 equals the uncoupled census mod 9 and mod 27; the unit version
   h = (1/2)(b + d)^2 (potential not 3-integral) is visible.
H5 a Hamiltonian kick with unit strength must be non-common: V = b^2 d gives f = (2 b d, b^2); it breaks the relative law (P0108 6.1).
H6 one world: V = c q^3 gives the force 3 c q^2, always weak; mod 3, (sum c_i q_i)^3 = sum c_i^3 q_i^3 (Frobenius), so the forces that are
   weak are those whose potential is, mod 3, a cube of linear forms.
H7 the only quantum counterpart of T_e is its permutation unitary on the m^4 states; its spectrum contains primitive fifth roots of unity
   (mod 3: cycles of length 5 and 40), so the factor 5 is visible in that spectrum."""
import sympy as sp, itertools, sys, numpy as np
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
b, d, e, be = sp.symbols('b d epsilon beta')
Jf = sp.Matrix([[sp.diff(e * b * d, b), sp.diff(e * b * d, d)], [sp.diff(e * b * d, b), sp.diff(e * b * d, d)]])
check('H1 Jacobian of the P0108 kick (e b d, e b d) is %s: not symmetric, so the kick is not symplectic' % Jf.tolist(), Jf != Jf.T)
al, ga = sp.symbols('alpha gamma'); h = al * b ** 2 + be * b * d + ga * d ** 2
sol = sp.solve(sp.Poly(sp.expand(sp.diff(h, d) - sp.diff(h, b)), b, d).coeffs(), [al, ga], dict=True)[0]
hh = sp.factor(h.subs(sol)); V = sp.integrate(hh, b)
V = V + sp.integrate(sp.expand(hh - sp.diff(V, d)), d)
check('H2 common kick (h, h) is a gradient iff dh/dd = dh/db; quadratic solution h = %s, potential V = %s' % (hh, sp.factor(V)),
      sp.expand(hh - be * (b + d) ** 2 / 2) == 0 and sp.expand(sp.diff(V, b) - hh) == 0 and sp.expand(sp.diff(V, d) - hh) == 0)
coeffs = sp.Poly(sp.expand(V), b, d).coeffs()
check('H3 coefficients of V are beta/6, beta/2, beta/2, beta/6: 3-integral iff 3 | beta', set(coeffs) == {be / 6, be / 2})
def census(hfun, m):
    st = np.array(list(itertools.product(range(m), repeat=4)), dtype=np.int64); a_, b_, c_, d_ = st.T
    f1, f2 = hfun(b_, d_, m)
    img = ((b_ * m + (a_ + b_ + f1) % m) * m + d_) * m + (c_ + d_ + f2) % m
    seen = np.zeros(m ** 4, bool); cen = Counter()
    for s in range(m ** 4):
        if seen[s]: continue
        x, l = s, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        cen[l] += 1
    return dict(sorted(cen.items()))
free = lambda B, D, m: (0 * B, 0 * B)
def common(beta):
    return lambda B, D, m: ((beta * pow(2, -1, m) * (B + D) ** 2) % m,) * 2
ok = True; res = {}
for m in (9, 27):
    c0 = census(free, m); cw = census(common(3), m); cu = census(common(1), m)
    res[m] = (len(c0), len(cu)); ok &= cw == c0 and cu != c0
check('H4 the integral (weak) Hamiltonian kick h = (3/2)(b + d)^2 has the uncoupled census mod 9 and 27; the unit kick h = (1/2)(b + d)^2, whose potential is not 3-integral, does not', ok, res)
nonc = lambda B, D, m: ((2 * B * D) % m, (B * B) % m)
m = 9; st = list(itertools.product(range(m), repeat=4)); broke = False
for (a_, b_, c_, d_) in st[:2000]:
    f1, f2 = 2 * b_ * d_ % m, b_ * b_ % m
    x1 = (b_, (a_ + b_ + f1) % m); x2 = (d_, (c_ + d_ + f2) % m)
    dl = ((a_ - c_) % m, (b_ - d_) % m); dl2 = ((x1[0] - x2[0]) % m, (x1[1] - x2[1]) % m)
    if dl2 != (dl[1], (dl[0] + dl[1]) % m): broke = True; break
check('H5 V = b^2 d gives the Hamiltonian unit kick (2bd, b^2), which breaks the relative law (the difference no longer evolves by A)', broke)
q_, cc, c1, c2, q1, q2 = sp.symbols('q cc c1 c2 q1 q2')
frob = sp.Poly(sp.expand((c1 * q1 + c2 * q2) ** 3 - (c1 ** 3 * q1 ** 3 + c2 ** 3 * q2 ** 3)), q1, q2, c1, c2).coeffs()
check('H6 one world: d/dq (c q^3) = 3 c q^2 (always weak); (c1 q1 + c2 q2)^3 - c1^3 q1^3 - c2^3 q2^3 has all coefficients divisible by 3 (%s)' % frob,
      sp.expand(sp.diff(cc * q_ ** 3, q_) - 3 * cc * q_ ** 2) == 0 and all(int(x) % 3 == 0 for x in frob))
cT = census(lambda B, D, m: ((B * D) % m,) * 2, 3)
check('H7 permutation unitary of T_1 on 81 states: cycles %s, so its spectrum contains the primitive fifth roots of unity' % cT, any(L % 5 == 0 for L in cT))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
