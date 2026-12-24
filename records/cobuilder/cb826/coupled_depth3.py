#!/usr/bin/env python3
"""CB-826: two Fibonacci worlds coupled by h = eps*b*d, census modulo 27 (531 441 states). Standard library."""
import itertools, sys
from math import gcd
def census(m, eps):
    seen = bytearray(m ** 4); out = {}
    enc = lambda a, b, c, d: ((a * m + b) * m + c) * m + d
    for s in itertools.product(range(m), repeat=4):
        i = enc(*s)
        if seen[i]: continue
        x, n = s, 0
        while not seen[enc(*x)]:
            seen[enc(*x)] = 1; a, b, c, d = x; h = eps * b * d
            x = (b, (a + b + h) % m, d, (c + d + h) % m); n += 1
        out[n] = out.get(n, 0) + 1
    return dict(sorted(out.items()))
L27 = [1, 8] + [24] * 3 + [72] * 9
print('uncoupled orbit count mod 27 (sum of gcd over orbit pairs):', sum(gcd(x, y) for x in L27 for y in L27))
for eps in (0, 3, 9, 1):
    c = census(27, eps); print('eps = %d: %d orbits; %s' % (eps, sum(c.values()), c)); sys.stdout.flush()
