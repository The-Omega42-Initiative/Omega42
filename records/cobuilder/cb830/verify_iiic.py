#!/usr/bin/env python3
"""CB-830: recompute ChatGPT OmegaPHYSICS III-C (539df263): first-register blindness delta*a_t = 0 mod d iff t = 1 mod 4*3^(k-r-1)."""
import sys
def v3(n):
    r = 0
    while n % 3 == 0: n //= 3; r += 1
    return r
tot, counts, bad = 0, [], 0
for k in range(1, 6):
    d = 3 ** k; L = 8 * 3 ** (k - 1); a, b = 1, 0; c = 0
    for t in range(L):
        for delta in range(1, d):
            m = d // 3 ** v3(delta)
            per = 4 * m // 3 if m > 1 else None
            blind = (delta * a) % d == 0
            pred = (t % per == 1 % per) if per else True
            c += 1; bad += blind != pred
        a, b = b, (a + b) % d            # A(a,b) = (b, a+b)
    counts.append(c); tot += c
print('counts', counts, 'total', tot, 'mismatches', bad)
ok = counts == [16, 192, 1872, 17280, 156816] and tot == 176176 and bad == 0
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
