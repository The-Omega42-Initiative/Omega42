"""CB-905: the finite-time bound of ChatGPT ΩMATTER XIII (aee93597), checked in its algebra, its hypotheses and its scaling.
B1 algebra: if e(n+1) <= e(n) + C e(n)^k and e(0) = eps, then e(n) <= 2 eps for every n <= 1/(2^k C eps^(k-1)) (bootstrap:
   while e <= 2 eps each step adds at most C (2 eps)^k). Checked exactly for k = 2, 3 by iterating the worst case.
B2 hypotheses for the septic coin: the coin C(s) has zero first and second derivatives at the occupied intensities s = 1, 2
   (Hermite conditions), so on occupied sites the change of the coin is O(ds^3); on vacuum sites v = 0 and the coin's change
   multiplies w, which is O(|w|^3). With the linearization unitary (XII), the remainder is O(|w|^3): k = 3. Checked symbolically.
B3 scaling, from CB-904 xiii_replay.txt (seed 42, 10 000 steps): the excess of the maximum distance over eps grows as eps^k at
   fixed n, with exponent >= 3 for the septic coin and >= 2 for the quartic coin (k = 2).
This checks the bound's form and its scaling, not its constant C. It is a finite-time statement and gives no infinite-time
(orbital) stability; that remains R147.
"""
import math, re, os, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(bool(ok)); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
ok = True
for k in (2, 3):
    for C, eps in ((1.0, 0.01), (5.0, 0.002), (0.3, 0.05)):
        N = int(1 / (2 ** k * C * eps ** (k - 1))); e = eps; mx = e
        for n in range(N): e = e + C * e ** k; mx = max(mx, e)
        ok &= mx <= 2 * eps + 1e-15
check('B1 the bootstrap: worst case e(n+1) = e(n) + C e(n)^k stays within 2 eps for n <= 1/(2^k C eps^(k-1)) (k = 2, 3; three (C, eps) each)', ok)
s = sp.symbols('s'); a = sp.Rational(12, 5)
P7 = (15 * s ** 7 - 105 * s ** 6 + 273 * s ** 5 - 315 * s ** 4 + 140 * s ** 3) / 8 - 1
t = a * P7; p = (1 - t ** 2) / (1 + t ** 2); q = 2 * t / (1 + t ** 2)
d1 = [sp.simplify(sp.diff(f, s).subs(s, k)) for f in (p, q) for k in (1, 2)]
d2 = [sp.simplify(sp.diff(f, s, 2).subs(s, k)) for f in (p, q) for k in (1, 2)]
check('B2 the septic coin: p(s), q(s) have zero first and second derivatives at the occupied intensities s = 1, 2', all(x == 0 for x in d1 + d2), 'third derivatives at s = 2: %s' % [sp.nsimplify(sp.diff(f, s, 3).subs(s, 2)) for f in (p, q)])
txt = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cb904', 'xiii_replay.txt'), encoding='utf-8').read()
got = {(int(o), float(e)): float(m) for o, e, m in re.findall(r'coin (\d), eps ([0-9.]+): max distance ([0-9.e-]+)', txt)}
ex = lambda o: math.log10((got[(o, 0.01)] - 0.01) / (got[(o, 0.001)] - 0.001))
check('B3 scaling of the excess between eps = 0.001 and 0.01: exponent %.2f for the septic coin (>= 3) and %.2f for the quartic (>= 2)' % (ex(3), ex(2)), ex(3) >= 3 and ex(2) >= 2)
print('ALL PASS' if all(res) else 'SOME FAIL')
