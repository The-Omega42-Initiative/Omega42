#!/usr/bin/env python3
"""Reproduce the headline Omega42 discoveries listed on the homepage and in site/assets/discoveries.json.

Python 3, standard library only, under a second. Each check prints PASS or FAIL with the computed value;
the script exits 1 if any check fails. Run: python3 verify_discoveries.py
"""
from math import gcd
import sys

FAILS = []
def check(did, name, ok, value):
    print('%s %-4s %s: %s' % ('PASS' if ok else 'FAIL', did, name, value))
    if not ok:
        FAILS.append(did)

def step(s, m):
    a, b = s
    return (b, (a + b) % m)

def orbit_lengths(m, f=step):
    seen, out = set(), []
    for a in range(m):
        for b in range(m):
            if (a, b) in seen:
                continue
            x, n = (a, b), 0
            while x not in seen:
                seen.add(x); x = f(x, m); n += 1
            out.append(n)
    return sorted(out, reverse=True)

def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

# D1  the 81 states of (Z/9)^2 under (a,b) -> (b,a+b) form five orbits: 24, 24, 24, 8, 1
L = orbit_lengths(9)
check('D1', 'orbit census mod 9', L == [24, 24, 24, 8, 1], L)

# D2  twelve steps send every state to its negative; the norm N = a^2+ab-b^2 changes sign at every step
def power(s, n, m):
    for _ in range(n):
        s = step(s, m)
    return s
half = all(power((a, b), 12, 9) == ((-a) % 9, (-b) % 9) for a in range(9) for b in range(9))
N = lambda a, b, m: (a * a + a * b - b * b) % m
anti = all(N(*step((a, b), 81), 81) == (-N(a, b, 81)) % 81 for a in range(81) for b in range(81))
check('D2', 'A^12 = -I mod 9 and N(Ax) = -N(x) mod 81', half and anti, (half, anti))

# D3  depth tower: modulo 3^k there are (3^k+1)/2 orbits, 3^(j-1) of length 8*3^(j-1) for j = 1..k
ok3 = True
for k in range(1, 5):
    m = 3 ** k
    L = orbit_lengths(m)
    want = sorted([1] + [8 * 3 ** (j - 1) for j in range(1, k + 1) for _ in range(3 ** (j - 1))], reverse=True)
    ok3 &= (L == want and len(L) == (m + 1) // 2)
check('D3', 'tower census for k = 1..4', ok3, 'orbits %s' % [(3 ** k + 1) // 2 for k in range(1, 5)])

# D4  reading the first coordinate at times 0 and t: fibres of size gcd(F_t, 3^k); exact recovery iff 4 does not divide t
ok4 = True
for k in (1, 2, 3):
    m = 3 ** k
    for t in range(1, 25):
        seen = {}
        for a in range(m):
            for b in range(m):
                key = (a, power((a, b), t, m)[0])
                seen[key] = seen.get(key, 0) + 1
        sizes = set(seen.values())
        ok4 &= sizes == {gcd(fib(t), m)} and ((sizes == {1}) == (t % 4 != 0))
check('D4', 'two-reading identifiability, k <= 3, t <= 24', ok4, 'fibre = gcd(F_t, 3^k)')

# D5  commutant dimension of the induced permutation: sum over ordered pairs of cycles of gcd(lengths) = (5*27^k+8)/13
ok5 = True; vals = []
for k in range(1, 5):
    L = orbit_lengths(3 ** k)
    d = sum(gcd(x, y) for x in L for y in L)
    vals.append(d); ok5 &= d == (5 * 27 ** k + 8) // 13
check('D5', 'commutant dimension (5*27^k+8)/13, k = 1..4', ok5, vals)

# D6  the c-collapse conjecture is false: p = 7, beta = 12, c = 7, depth 2 (mod 49)
def nonlin(s, m, beta=12, c=7):
    a, b = s
    return (b, (a + beta * b + c * b * b) % m)
def lin(s, m, beta=12):
    a, b = s
    return (b, (a + beta * b) % m)
n1, n0 = len(orbit_lengths(49, nonlin)), len(orbit_lengths(49, lin))
check('D6', 'c-collapse counterexample mod 49', (n1, n0) == (115, 409), '%d orbits nonlinear, %d linear' % (n1, n0))

print('ALL PASS' if not FAILS else 'FAILED: ' + ', '.join(FAILS))
sys.exit(1 if FAILS else 0)
