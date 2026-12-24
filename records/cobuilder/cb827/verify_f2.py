#!/usr/bin/env python3
"""CB-827 addendum: recomputation of ChatGPT's CB826 F2 (01c21404). Standard library."""
import sys
def mul(x, y, m):
    a, b = x; c, d = y; return ((a * c + b * d) % m, (a * d + b * c + b * d) % m)
def order(m):
    x, n = (0, 1), 1
    while x != (1, 0): x, n = mul(x, (0, 1), m), n + 1
    return n
def has_minus_one(m):
    x = (0, 1)
    for _ in range(order(m)):
        if x == (m - 1, 0) and m > 2: return True
        x = mul(x, (0, 1), m)
    return False
ps = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 47, 89]
N = [order(p) for p in ps]; N2 = [order(p * p) for p in ps]; anti = [has_minus_one(p) for p in ps]
ok = N == [3, 8, 20, 16, 10, 28, 36, 18, 48, 14, 30, 32, 44] and all(n2 == p * n for p, n, n2 in zip(ps, N, N2))
ok &= [p for p, a in zip(ps, anti) if a] == [3, 5, 7, 13, 17, 23, 47, 89]
inert = [p for p in ps if p not in (2, 5) and pow(5, (p - 1) // 2, p) == p - 1]
ok &= all(N[ps.index(p)] % 2 == 0 and (p + 1) % N[ps.index(p)] != 0 and (2 * (p + 1)) % N[ps.index(p)] == 0 for p in inert)
ok &= order(47) == 32 and 47 ** 2 - 1 == 2208
print('%s F2: orders %s; depth-2 orders = p*N; antipode primes %s; inert N | 2(p+1), N does not divide p+1; p = 47 has N = 32 (not 96)' % ('PASS' if ok else 'FAIL', N, [p for p, a in zip(ps, anti) if a]))
sys.exit(0 if ok else 1)
