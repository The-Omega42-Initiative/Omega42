#!/usr/bin/env python3
"""CB-847: recompute ChatGPT's P0108 §9.5 (bcc32b08): record C(x, r) = (x, r + x), feedback B_e(x, s) = (x + e s, s) on (Z/m)^2,
m = 3, 9, 27, 81, e = 0, 1, 3, -1: both bijective; from calibrated r = 0 the output y = (1 + e)x has image size m/gcd(1 + e, m);
e = -1 prepares y = 0 while s = x keeps all information; independent uniform x, r give uniform joint output and uniform y."""
import itertools, math, sys
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
ok = True
for m in (3, 9, 27, 81):
    for e in (0, 1, 3, -1):
        def step(x, r): s = (r + x) % m; return ((x + e * s) % m, s)
        imgs = {step(x, r) for x in range(m) for r in range(m)}
        ok &= len(imgs) == m * m
        ys = {step(x, 0)[0] for x in range(m)}
        ok &= len(ys) == m // math.gcd((1 + e) % m or m, m) if (1 + e) % m else len(ys) == 1
        if e == -1: ok &= ys == {0} and len({step(x, 0)[1] for x in range(m)}) == m
        cy = Counter(step(x, r)[0] for x in range(m) for r in range(m)); ok &= set(cy.values()) == {m}
check('9.5 record and feedback bijective; calibrated image size m/gcd(1 + e, m); e = -1 prepares y = 0 with s = x; uniform inputs give uniform y (m = 3..81, e = 0, 1, 3, -1)', ok)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
