#!/usr/bin/env python3
"""CB-844: the quadratic trilemma of P0108 §6.8 does not survive beyond quadratic order: a quintic potential escapes it.
Mod 3, s^4 = s^2 as functions (Fermat), so the common kick h = s^4 (potential V = s^5/5, 3-integral) agrees with the unit quadratic kick s^2 at
depth 1 but is Hamiltonian with an integral potential. Census mod 9 and 27 for h = s^2/2 (unit, non-integral potential), h = s^4 (integral),
h = s^3 (integral), e b d (non-Hamiltonian), and the opposite (third-law) analogues r^2/2 and r^4; primes created."""
import itertools, sys, numpy as np
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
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
inv2 = lambda m: pow(2, -1, m)
cases = {'none': lambda B, D, m: (0 * B,) * 2,
         'common s^2/2 (non-integral V)': lambda B, D, m: ((inv2(m) * (B + D) ** 2) % m,) * 2,
         'common s^4 (V = s^5/5, integral)': lambda B, D, m: (((B + D) ** 4) % m,) * 2,
         'common s^3 (V = s^4/4, integral)': lambda B, D, m: (((B + D) ** 3) % m,) * 2,
         'e b d (non-Hamiltonian)': lambda B, D, m: ((B * D) % m,) * 2,
         'opposite r^2/2 (non-integral V)': lambda B, D, m: ((inv2(m) * (B - D) ** 2) % m, (-inv2(m) * (B - D) ** 2) % m),
         'opposite r^4 (V = r^5/5, integral)': lambda B, D, m: (((B - D) ** 4) % m, (-(B - D) ** 4) % m)}
R = {}
for name, f in cases.items():
    for m in (3, 9, 27):
        R[(name, m)] = census(f, m)
    print('   %-36s visible mod 9/27: %s/%s  primes mod 9: %s  mod 27: %s' % (name, R[(name, 9)] != R[('none', 9)], R[(name, 27)] != R[('none', 27)], primes(R[(name, 9)]), primes(R[(name, 27)])))
same1 = R[('common s^2/2 (non-integral V)', 3)] == census(lambda B, D, m: (((B + D) ** 2 * 2) % m,) * 2, 3)
check('E1 mod 3, s^4 = s^2 as functions: the common kicks s^4 and s^2 have the same census mod 3', R[('common s^4 (V = s^5/5, integral)', 3)] == census(lambda B, D, m: (((B + D) ** 2) % m,) * 2, 3))
check('E2 h = s^4 is common, Hamiltonian with the 3-integral potential s^5/5, and visible mod 9 and 27: the trilemma of §6.8 holds for quadratic polynomial couplings only',
      R[('common s^4 (V = s^5/5, integral)', 9)] != R[('none', 9)] and R[('common s^4 (V = s^5/5, integral)', 27)] != R[('none', 27)])
newp = {n: [p for p in primes(R[(n, 27)]) if p not in (2, 3)] for n in cases}
check('E3 (a first guess, "only the non-Hamiltonian e b d creates a new prime", is FALSE): the integral Hamiltonian kicks s^4 (common) and r^4 (opposite, a pair potential r^5/5) also create the prime 5; the cubic s^3, equal to the linear s as a function mod 3, creates none',
      newp['common s^4 (V = s^5/5, integral)'] == [5] and newp['opposite r^4 (V = r^5/5, integral)'] == [5] and newp['common s^3 (V = s^4/4, integral)'] == [], newp)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
