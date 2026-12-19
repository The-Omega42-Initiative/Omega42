#!/usr/bin/env python3
"""CB-763: independent check of ChatGPT's common-energy architecture and Fibonacci-Lorentz momentum-coordinate
obstructions (2026-12-19_chatgpt_common_energy_architecture.md, 2026-12-19_chatgpt_fibonacci_lorentz_coordinate.md).
The quartic coefficient is derived symbolically (SymPy series), not by finite differences.
AK dimer dispersion (the records): E(p) = 4 - sqrt((a + 4 + sqrt((a - 4)^2 + 4 g^4)) / 2), a = 16 cos^2(p/2).
Also: the rigorous front bound that corrects CB-759's "Lieb-Robinson speed" wording.
Run: python3 claude_cb763_check.py   (SymPy, NumPy)"""
import sys
import sympy as sp

res = []


def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))


p, g, q, C, al = sp.symbols('p g q C alpha', real=True)
c2 = sp.symbols('c2', positive=True)   # c^2 > 0 for the expansion; the matching below then shows no positive value fits
gpos = sp.symbols('g', positive=True)
a = 16 * sp.cos(p / 2) ** 2
E = 4 - sp.sqrt((a + 4 + sp.sqrt((a - 4) ** 2 + 4 * gpos ** 4)) / 2)
ser = sp.series(E, p, 0, 6).removeO()
E0 = sp.simplify(ser.coeff(p, 0)); c2coef = sp.simplify(ser.coeff(p, 2)); b_sym = sp.simplify(ser.coeff(p, 4))
s = sp.sqrt(144 + 4 * gpos ** 4); x = sp.sqrt((20 + s) / 2); u = 1 + 12 / s
m = x / (2 * u)
b_claim = -u / (12 * x) - 8 * gpos ** 4 / (x * s ** 3) + u ** 2 / (2 * x ** 3)
check('E0 = 4 - x', sp.simplify(E0 - (4 - x)) == 0)
check('the p^2 coefficient is 1/(2 m*), m* = x / (2 (1 + 12/s))', sp.simplify(c2coef - 1 / (2 * m)) == 0)
vals = [sp.Rational(1, 4), 1, 2, 4, 8, 16, 32, sp.Rational(1, 100)]
diffs = [abs(sp.N((b_sym - b_claim).subs(gpos, v), 30)) for v in vals]
check('the quartic coefficient b equals ChatGPT\'s closed form (symbolic series, eight g, 30 digits)', max(diffs) < 1e-25, 'max |diff| %.1e' % max(diffs))
# limits
lim_w_m = sp.limit(m, gpos, 0); lim_w_b = sp.limit(b_claim, gpos, 0)
lim_s_mb = sp.limit(m * b_claim, gpos, sp.oo); lim_s_m_over_g = sp.limit(m / gpos, gpos, sp.oo)
check('weak coupling: m* -> 1, b -> -1/96', lim_w_m == 1 and lim_w_b == sp.Rational(-1, 96), 'm %s, b %s' % (lim_w_m, lim_w_b))
check('strong coupling: m* ~ g/2 and m* b -> -1/24', lim_s_m_over_g == sp.Rational(1, 2) and lim_s_mb == sp.Rational(-1, 24), 'm/g %s, m b %s' % (lim_s_m_over_g, lim_s_mb))
# inferred c^2 with alpha = 0: c^2 = -1 / (8 m^3 b)
c2inf = -1 / (8 * m ** 3 * b_claim)
check('with the plain momentum, the inferred c^2 = -1/(8 m^3 b) runs from 12 (weak) to 12/g^2 (strong)',
      sp.limit(c2inf, gpos, 0) == 12 and sp.limit(c2inf * gpos ** 2, gpos, sp.oo) == 12)
# relativistic matching with a universal odd coordinate P = p + alpha p^3
M = sp.symbols('M', positive=True)
Erel = sp.sqrt(M ** 2 * c2 ** 2 + c2 * (p + al * p ** 3) ** 2)
sr = sp.series(Erel, p, 0, 6).removeO()
check('sqrt(M^2 c^4 + c^2 P^2), P = p + alpha p^3, has p^4 coefficient alpha/M - 1/(8 M^3 c^2)',
      sp.simplify(sr.coeff(p, 4) - (al / M - 1 / (8 * M ** 3 * c2))) == 0 and sp.simplify(sr.coeff(p, 2) - 1 / (2 * M)) == 0)
# matching m b = alpha - 1/(8 m^2 c^2) for all g: strong limit forces alpha = -1/24, weak then forces c^2 = -4
alpha_forced = lim_s_mb                                  # since 1/(8 m^2 c^2) -> 0 as m -> infinity
c2r = sp.symbols('c2r', real=True)
c2_forced = sp.solve(sp.Eq(lim_w_m * lim_w_b, alpha_forced - 1 / (8 * lim_w_m ** 2 * c2r)), c2r)
check('a universal coordinate: strong coupling forces alpha = -1/24, then weak coupling forces c^2 = -4 < 0 (no positive c^2)',
      alpha_forced == sp.Rational(-1, 24) and c2_forced == [-4], 'c^2 = %s' % c2_forced)
# the offset theorem: H(q) = (1 - q)(H + C) has rest source Q = E0 + C; Q / m* -> -2 at strong coupling for every fixed C
Q = (4 - x) + C
check('rest source Q = E0 + C (Hellmann-Feynman of (1 - q)(H + C))', sp.simplify(-sp.diff((1 - q) * ((4 - x) + C), q) - Q) == 0)
check('for every fixed offset C, Q/m* -> -2 at strong coupling: no positive common c^2 with Q = c^2 m*',
      sp.limit(Q / m, gpos, sp.oo) == -2 and sp.limit(Q, gpos, 0) == C)
# ---- the CB-759 correction ChatGPT asked for: a rigorous front bound, beside the operational threshold ----
# q_r(t) = lambda sum_m (-1)^m [(L+mu^2)^m J]_r t^(2m+2)/(2m+2)!, the terms with m < r vanish, and |[(L+mu^2)^m J]_r| <= K^m
# with K = ||L + mu^2|| <= 12 + mu^2 (J a unit point source). Hence, rigorously,
#   |q_r(t)| <= lambda sum_(m>=r) K^m t^(2m+2)/(2m+2)! <= (lambda/K) (sqrt(K) t)^(2r+2)/(2r+2)! cosh(sqrt(K) t),
# which is negligible while sqrt(K) t << (2r+2)/e: a front no faster than e sqrt(K)/2.
import numpy as np, math
mu, lam = 0.4, 1.0; K = 12 + mu ** 2; n = 48
k = 2 * np.pi * np.fft.fftfreq(n); kx, ky, kz = np.meshgrid(k, k, k, indexing='ij')
w2 = 4 * (np.sin(kx / 2) ** 2 + np.sin(ky / 2) ** 2 + np.sin(kz / 2) ** 2) + mu ** 2; w = np.sqrt(w2)
Jk = np.ones_like(w2)        # the Fourier transform of a unit point source at the origin
ok = True; worst = 0.0
for t in (1.0, 2.0, 3.0, 5.0):
    qt = lam * np.fft.ifftn(Jk * (1 - np.cos(w * t)) / w2).real
    for r in (4, 6, 8, 12):
        bound = lam / K * (math.sqrt(K) * t) ** (2 * r + 2) / math.factorial(2 * r + 2) * math.cosh(math.sqrt(K) * t)
        ok &= abs(qt[r, 0, 0]) <= bound + 1e-15
        if bound > 0: worst = max(worst, abs(qt[r, 0, 0]) / bound)
check('CB-759 correction: the computed response never exceeds the rigorous series bound (r = 4..12, t = 1..5)', ok, 'largest ratio %.3e' % worst)
check('the rigorous front speed bound e sqrt(K)/2 = %.3f lies above the operational threshold speed 1.44 of CB-759' % (math.e * math.sqrt(K) / 2),
      math.e * math.sqrt(K) / 2 > 1.44)

print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
