#!/usr/bin/env python3
"""The exact mathematics behind 3, 6 and 9 in Omega42 (three-six-nine.html).
Python 3, standard library only, under a second. Exits 1 if any statement fails."""
import sys
bad = []
def check(tid, text, ok, value):
    print('%s %s %s: %s' % ('PASS' if ok else 'FAIL', tid, text, value))
    if not ok: bad.append(tid)

dr = lambda n: 1 + (n - 1) % 9                     # digital root of a positive integer
F = [0, 1]
while len(F) < 2000: F.append(F[-1] + F[-2])

# T1 a positive integer has digital root 3, 6 or 9 exactly when it is a multiple of 3
check('T1', 'dr(n) in {3,6,9} iff 3 | n, n <= 10^5', all((dr(n) in (3, 6, 9)) == (n % 3 == 0) for n in range(1, 100001)), 'holds')

# T2 every fourth Fibonacci number, and only those, has digital root 3, 6 or 9
check('T2', 'dr(F_n) in {3,6,9} iff 4 | n, 1 <= n < 2000', all((dr(F[n]) in (3, 6, 9)) == (n % 4 == 0) for n in range(1, 2000)), [dr(F[n]) for n in range(4, 49, 4)])

# T3 the digital roots of the Fibonacci numbers repeat every 24 terms
roots = [dr(F[n]) for n in range(1, 25)]
check('T3', 'digital roots of F_1..F_24 repeat with period 24', all(dr(F[n]) == dr(F[n + 24]) for n in range(1, 1900)), roots)

# T4 doubling modulo 9: 1 -> 2 -> 4 -> 8 -> 7 -> 5 -> 1, 3 <-> 6, 9 (= 0) fixed
cyc, x = [], 1
while True:
    cyc.append(x); x = 2 * x % 9
    if x == 1: break
check('T4', 'doubling mod 9 on 1: hexad; 3 <-> 6; 0 fixed', cyc == [1, 2, 4, 8, 7, 5] and 2 * 3 % 9 == 6 and 2 * 6 % 9 == 3 and 0 == 0, cyc)

# T5 at every depth the Fibonacci period is four times the doubling period: 8*3^(k-1) against 2*3^(k-1)
def order(step, start, m):
    x, n = step(start, m), 1
    while x != start: x, n = step(x, m), n + 1
    return n
fib = lambda s, m: (s[1], (s[0] + s[1]) % m)
dbl = lambda s, m: (2 * s) % m
per = [(order(dbl, 1, 3 ** k), order(fib, (0, 1), 3 ** k)) for k in range(1, 6)]
check('T5', 'doubling and Fibonacci periods mod 3^k, k = 1..5; ratio 4', all(f == 4 * d for d, f in per), per)

# T6 the Wheel: the eight states whose coordinates are both 3, 6 or 9 (not both 9) form one Fibonacci orbit
wheel = {(a, b) for a in (0, 3, 6) for b in (0, 3, 6)} - {(0, 0)}
s, orb = (0, 3), []
while s not in orb: orb.append(s); s = fib(s, 9)
check('T6', 'the 3-6-9 states form one orbit of length 8 (the Wheel)', set(orb) == wheel and len(orb) == 8, orb)

# T7 the 3-6-9 positions of Fibonacci are exactly the blind reading times: first coordinates at times 0 and t
#    determine the state mod 9 iff F_t is not a multiple of 3, i.e. iff dr(F_t) is not 3, 6 or 9
def recovers(t, m=9):
    seen = set()
    for a in range(m):
        for b in range(m):
            x = (a, b)
            for _ in range(t): x = fib(x, m)
            seen.add((a, x[0]))
    return len(seen) == m * m
check('T7', 'two readings recover the state iff dr(F_t) not in {3,6,9}, t = 1..48', all(recovers(t) == (dr(F[t]) not in (3, 6, 9)) for t in range(1, 49)), 'holds')

# Tables of "Beyond the Mystery of 3, 6 and 9" (beyond-369.html)
def lengths(m, pair):
    states = {(a, b) for a in range(m) for b in range(m)} if pair else set(range(m)); out = []
    while states:
        x = next(iter(states)); n = 0
        while x in states:
            states.remove(x); x = (x[1], (x[0] + x[1]) % m) if pair else 2 * x % m; n += 1
        out.append(n)
    return sorted(out)
check('T8', 'doubling cycles mod 9 and Fibonacci cycles mod 9', (lengths(9, False), lengths(9, True)) == ([1, 2, 6], [1, 8, 24, 24, 24]), (lengths(9, False), lengths(9, True)))
split = [(3 ** k, sum(1 for x in range(3 ** k) if x % 3 == 0), sum(1 for x in range(3 ** k) if x % 3)) for k in range(1, 7)]
check('T9', 'multiples of 3 and units mod 3^k, k = 1..6', all(n == 3 ** (k - 1) and u == 2 * 3 ** (k - 1) for k, (m, n, u) in enumerate(split, 1)), split)
tower = []
for k in range(1, 7):
    L = lengths(3 ** k, True); D = lengths(3 ** k, False)
    tower.append((3 ** k, 9 ** k, len(L), max(L), max(D)))
check('T10', 'Fibonacci tower mod 3^k, k = 1..6: states, cycles, max period; doubling max period', tower == [(3, 9, 2, 8, 2), (9, 81, 5, 24, 6), (27, 729, 14, 72, 18), (81, 6561, 41, 216, 54), (243, 59049, 122, 648, 162), (729, 531441, 365, 1944, 486)], tower)
def factor(n):
    f, p = {}, 2
    while n > 1:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    return f
sig = {9: {3: 2}, 24: {2: 3, 3: 1}, 27: {3: 3}, 42: {2: 1, 3: 1, 7: 1}, 81: {3: 4}, 144: {2: 4, 3: 2}, 216: {2: 3, 3: 3}, 702: {2: 1, 3: 3, 13: 1}, 729: {3: 6}}
roots = {9: 9, 24: 6, 27: 9, 42: 6, 81: 9, 144: 9, 216: 9, 702: 9, 729: 9}
check('T11', 'structural-signature table: digital roots and factorizations; 702 = 27 * 26', all(dr(n) == roots[n] and factor(n) == sig[n] for n in sig) and 27 * 26 == 702, 'holds')
w = [(3, 3)]
while len(w) < 9: w.append(fib(w[-1], 9))
check('T12', 'the Wheel in the order printed in the article (9 written as 0)', w == [(3, 3), (3, 6), (6, 0), (0, 6), (6, 6), (6, 3), (3, 0), (0, 3), (3, 3)] and fib((0, 0), 9) == (0, 0), w)

print('ALL PASS' if not bad else 'FAILED: %s' % bad); sys.exit(1 if bad else 0)
