#!/usr/bin/env python3
"""CB-838 (R37): a selection principle for the coupling of two worlds. Consider couplings that add one common term h to the second
coordinate of both worlds, (a,b,c,d) -> (b, a+b+h, d, c+d+h), so the relative state still evolves by A exactly (P0108 6.1), with h a
quadratic form in the moving coordinates: h = alpha b^2 + beta b d + gamma d^2. Requirements: (S1) exchange symmetry of the worlds (b <-> d);
(S2) no self-interaction: h = 0 whenever either world is at rest (b = 0 or d = 0). Then h = beta b d: the coupling e b d of P0108 is the unique
one up to scale. Dropping S2 leaves h = alpha (b^2 + d^2) + beta b d, whose alpha part is each world's own anharmonic force (P0112 3.1).
Also checked: every such map is a bijection of W_k x W_k (k = 1, 2), for all alpha, beta, gamma."""
import sympy as sp, itertools, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
al, be, ga, b, d = sp.symbols('alpha beta gamma b d')
h = al * b ** 2 + be * b * d + ga * d ** 2
S1 = sp.solve(sp.Poly(sp.expand(h - h.subs({b: d, d: b}, simultaneous=True)), b, d).coeffs(), [al, be, ga], dict=True)
h1 = h.subs(S1[0]) if S1 else h
S2 = sp.solve(sp.Poly(sp.expand(h1.subs(d, 0)), b).coeffs() + sp.Poly(sp.expand(h1.subs(b, 0)), d).coeffs(), [al, be, ga], dict=True)
h2 = sp.simplify(h1.subs(S2[0]))
check('S1 + S2 force h = beta b d (the P0108 coupling, unique up to scale); S1 alone leaves alpha (b^2 + d^2) + beta b d', sp.expand(h2 - be * b * d) == 0 and sp.expand(h1 - (ga * (b ** 2 + d ** 2) + be * b * d)) == 0, (h1, h2))
ok = True
for m in (3, 9):
    for (A_, B_, C_) in itertools.product(range(3), repeat=3):
        img = set()
        for s in itertools.product(range(m), repeat=4):
            a_, b_, c_, d_ = s; hh = (A_ * b_ * b_ + B_ * b_ * d_ + C_ * d_ * d_) % m
            img.add((b_, (a_ + b_ + hh) % m, d_, (c_ + d_ + hh) % m))
        ok &= len(img) == m ** 4
check('S3 every common quadratic kick (alpha, beta, gamma in 0..2) is a bijection of W_k x W_k, k = 1, 2 (reversible for any h)', ok)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
