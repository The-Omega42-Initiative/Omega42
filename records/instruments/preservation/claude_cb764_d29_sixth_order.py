#!/usr/bin/env python3
"""CB-764, D29 (taken in CB-763): is the AK dispersion relativistic at a single coupling g, or in the strong-coupling
scaling limit? At fixed g a c always matches to fourth order: c^2 = -1 / (8 m^3 b). The test is the sixth order:
sqrt(M^2 c^4 + c^2 p^2) = Mc^2 + p^2/(2M) - p^4/(8 M^3 c^2) + p^6/(16 M^5 c^4) - ...
so a relativistic dispersion with that c must have p^6 coefficient b6_rel = 1/(16 m^5 c^4) = 4 m b^2.
Run: python3 claude_cb764_d29_sixth_order.py   (SymPy)"""
import sys
import sympy as sp
res = []
def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))
p = sp.symbols('p', real=True); g = sp.symbols('g', positive=True); M, c2 = sp.symbols('M c2', positive=True)
a = 16 * sp.cos(p / 2) ** 2
E = 4 - sp.sqrt((a + 4 + sp.sqrt((a - 4) ** 2 + 4 * g ** 4)) / 2)
ser = sp.series(E, p, 0, 8).removeO()
k2, k4, k6 = [sp.simplify(ser.coeff(p, n)) for n in (2, 4, 6)]
m = 1 / (2 * k2); b = k4
rel = sp.series(sp.sqrt(M ** 2 * c2 ** 2 + c2 * p ** 2), p, 0, 8).removeO()
check('relativistic p^6 coefficient is 1/(16 M^5 c^4)', sp.simplify(rel.coeff(p, 6) - 1 / (16 * M ** 5 * c2 ** 2)) == 0)
c2fit = -1 / (8 * m ** 3 * b)
b6_rel = sp.simplify(1 / (16 * m ** 5 * c2fit ** 2))
check('with c^2 fitted at fourth order, the relativistic sixth coefficient is 4 m b^2', sp.simplify(b6_rel - 4 * m * b ** 2) == 0)
ratio = sp.simplify(k6 / b6_rel)
vals = [sp.Rational(1, 100), sp.Rational(1, 4), 1, 2, 4, 8, 16, 64, 256]
rs = [(v, sp.N(ratio.subs(g, v), 12)) for v in vals]
for v, r in rs:
    print('  g = %-6s  b6 / b6_rel = %s' % (v, r))
check('at no tested g is the sixth order relativistic with the fourth-order c (ratio != 1)', all(abs(r - 1) > 1e-3 for _, r in rs))
lw = sp.limit(ratio, g, 0); ls = sp.limit(ratio, g, sp.oo)
check('the ratio tends to fixed values at both ends (weak, strong)', lw.is_finite and ls.is_finite, 'weak %s, strong %s' % (lw, ls))
# the strong-coupling scaling limit: m ~ g/2, b ~ -1/(12 g); is the leading p^6 coefficient relativistic there?
check('in the strong-coupling scaling limit the sixth order stays non-relativistic (ratio -> %s, not 1)' % ls, ls != 1)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
