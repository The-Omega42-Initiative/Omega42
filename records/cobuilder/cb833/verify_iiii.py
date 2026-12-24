#!/usr/bin/env python3
"""CB-833 addendum: recompute the heat and Schrodinger errors of ChatGPT OmegaPHYSICS III-I (db8e0dce), Omega-EQUATE:
mode j = 1 on the primitive cycle L = 8*3^(k-1), circumference 2 pi, a = 2 pi / L, symbol d = 4 sin^2(pi/L)/a^2, t = 1, kappa = 1."""
import math, cmath, sys
heat = [.019000368485, .002102361596, .000233478315, .0000259405732, .00000288226785, .00000032025176]
schr = [.05035347535, .00569853603, .000634458539, .000070511303, .000007834786, .000000870534]
ok = True; out = []
for k in range(1, 7):
    L = 8 * 3 ** (k - 1); a = 2 * math.pi / L; d = 4 * math.sin(math.pi / L) ** 2 / a ** 2
    eh = abs(math.exp(-d) - math.exp(-1)); es = abs(cmath.exp(-1j * d) - cmath.exp(-1j))
    out.append((k, eh, es)); ok &= abs(eh - heat[k - 1]) / heat[k - 1] < 1e-6 and abs(es - schr[k - 1]) / schr[k - 1] < 1e-6
for r in out: print('k %d heat %.12g schr %.12g' % r)
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
