#!/usr/bin/env python3
"""CB-844 (R51, R52): which interactions of two worlds are Hamiltonian, and what each keeps.
Kick after the native step: p1 += f1(b, d), p2 += f2(b, d) with positions b, d. Sum s = b + d, difference r = b - d.
K1 (any order, any place) a common kick (h, h) is a gradient iff h = g(s); with no self-interaction (h = 0 whenever b = 0 or d = 0) g = 0.
   So S0 (relative law) + S2 (no self-interaction) forbid every Hamiltonian coupling: the non-Hamiltonian character of e b d is forced
   by S0 and S2, not by the prime 3.
K2 Newton's third law: an opposite kick (h, -h) keeps the SUM motion on the native law and is a gradient iff h = g(r), V = G(b - d):
   a pair potential. Common-Hamiltonian couplings act on the common motion alone; third-law couplings act on the relative motion alone;
   e b d = (s^2 - r^2)/4 lets the relative motion drive the common one, which no gradient does.
K3 integrality at 3: h = c s^n (common) or c r^n (opposite) has V = c x^(n+1)/(n+1), 3-integral iff 3^v3(n+1) | c. Quadratic (n = 2) needs 3 | c;
   cubic (n = 3), V = c x^4/4, is integral for every c: the first integral unit-strength pair potential at 3 is QUARTIC.
K4 censuses mod 9 and 27 (visible = differs from no coupling): common cubic s^3 and opposite cubic r^3 are visible; weak quadratics are not.
K5 (R52) at the inert prime 7 the quadratic potentials (1/2)(b + d)^3/3 are 7-integral; the unit common quadratic kick is Hamiltonian and
   visible mod 7 and 49: the quadratic trilemma of §6.8 is a property of the prime 3."""
import sympy as sp, itertools, sys, numpy as np
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
b, d = sp.symbols('b d'); g = sp.Function('g')
sym = lambda f1, f2: sp.simplify(sp.diff(f1, d) - sp.diff(f2, b)) == 0
check('K1 common kick (g(b + d), g(b + d)) is a gradient for every g; g(b + d) = 0 at b = 0 forces g(d) = 0 for all d, so g = 0',
      sym(g(b + d), g(b + d)) and not sym(b * d, b * d))
check('K2 opposite kick (g(b - d), -g(b - d)) is a gradient for every g (pair potential G(b - d)); e b d = ((b + d)^2 - (b - d)^2)/4',
      sym(g(b - d), -g(b - d)) and sp.expand(((b + d) ** 2 - (b - d) ** 2) / 4 - b * d) == 0)
def v3(n):
    r = 0
    while n % 3 == 0: n //= 3; r += 1
    return r
integral_unit = {n: v3(n + 1) == 0 for n in range(1, 9)}
check('K3 V = c x^(n+1)/(n+1) is 3-integral for unit c exactly when 3 does not divide n + 1: n = %s; quadratic (n = 2) no, cubic (n = 3) yes' % [n for n, v in integral_unit.items() if v],
      not integral_unit[2] and integral_unit[3] and integral_unit[1])
def census(f, m):
    st = np.array(list(itertools.product(range(m), repeat=4)), dtype=np.int64); a_, b_, c_, d_ = st.T
    f1, f2 = f(b_, d_, m)
    img = ((b_ * m + (a_ + b_ + f1) % m) * m + d_) * m + (c_ + d_ + f2) % m
    assert len(np.unique(img)) == m ** 4
    seen = np.zeros(m ** 4, bool); cen = Counter()
    for s0 in range(m ** 4):
        if seen[s0]: continue
        x, l = s0, 0
        while not seen[x]: seen[x] = True; x = img[x]; l += 1
        cen[l] += 1
    return dict(sorted(cen.items()))
def primes(c):
    out = set()
    for L in c:
        x, q = L, 2
        while x > 1:
            while x % q == 0: out.add(q); x //= q
            q += 1
    return sorted(out)
cases = {
    'none': lambda B, D, m: (0 * B, 0 * B),
    'common cubic s^3': lambda B, D, m: (((B + D) ** 3) % m,) * 2,
    'opposite cubic r^3': lambda B, D, m: (((B - D) ** 3) % m, (-(B - D) ** 3) % m),
    'opposite quadratic weak 3r^2': lambda B, D, m: ((3 * (B - D) ** 2) % m, (-3 * (B - D) ** 2) % m),
    'common quadratic weak 3/2 s^2': lambda B, D, m: ((3 * pow(2, -1, m) * (B + D) ** 2) % m,) * 2,
    'e b d (non-Hamiltonian)': lambda B, D, m: ((B * D) % m,) * 2}
res = {}
for m in (9, 27):
    for name, f in cases.items():
        res[(name, m)] = census(f, m)
for name in cases: print('   %-30s mod 9: %d orbit sizes, primes %s | mod 27 primes %s' % (name, len(res[(name, 9)]), primes(res[(name, 9)]), primes(res[(name, 27)])))
ok = all(res[(n, m)] != res[('none', m)] for n in ('common cubic s^3', 'opposite cubic r^3') for m in (9, 27)) and all(res[(n, m)] == res[('none', m)] for n in ('opposite quadratic weak 3r^2', 'common quadratic weak 3/2 s^2') for m in (9, 27))
check('K4 integral unit-strength cubic kicks (common s^3, opposite r^3) are visible mod 9 and 27; integral weak quadratic kicks are invisible', ok)
r7 = {}
for m in (7, 49):
    r7[m] = (census(cases['none'], m), census(lambda B, D, mm: ((pow(2, -1, mm) * (B + D) ** 2) % mm,) * 2, m))
ok = all(r7[m][0] != r7[m][1] for m in (7, 49)) and pow(6, -1, 7) is not None
check('K5 (R52) at p = 7: V = (b + d)^3/6 is 7-integral, and the unit common quadratic kick (1/2)(b + d)^2 is visible mod 7 and 49: the quadratic trilemma belongs to the prime 3', ok, (primes(r7[7][1]), primes(r7[49][1])))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
