#!/usr/bin/env python3
"""CB-843: recompute ChatGPT OmegaVORTEX III (P0108 §11.4c, 935e9c06): winding-one twist on a cycle of n = 8*3^(k-1) rotors.
E0/J = n(1 - cos(2 pi/n)); boundary energy B/J = 2 + (n - 1)(1 - cos(pi/(n - 1))); margins B - E0; n = 8: E0 = 8 - 4 sqrt 2; 3E0 < 2 for n >= 72.
Also a direct check that the twist is an equilibrium (sine forces cancel) and a brute-force check of the boundary minimum for n = 8."""
import math, sys, numpy as np
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
ref = {8: 0.3500721742, 24: 1.3964430721, 72: 1.7955111797, 216: 1.9315733777}
ok = True; out = {}
for n in (8, 24, 72, 216):
    E0 = n * (1 - math.cos(2 * math.pi / n)); B = 2 + (n - 1) * (1 - math.cos(math.pi / (n - 1)))
    th = 2 * math.pi * np.arange(n) / n
    force = np.sin(np.roll(th, -1) - th) + np.sin(np.roll(th, 1) - th)
    ok &= abs(B - E0 - ref[n]) < 1e-9 and np.allclose(force, 0); out[n] = (round(E0, 10), round(B, 10))
ok &= abs(8 * (1 - math.cos(math.pi / 4)) - (8 - 4 * math.sqrt(2))) < 1e-12 and all(3 * (n * (1 - math.cos(2 * math.pi / n))) < 2 for n in (72, 216))
# boundary: one edge at +pi, the other n-1 differences (principal) summing to pi or 3pi; minimum of sum (1 - cos) by random search for n = 8
rng = np.random.default_rng(0); n = 8; best = 1e9
for _ in range(200000):
    x = rng.uniform(-math.pi, math.pi, n - 1); x = x - x.mean() + math.pi / (n - 1)   # sum pi
    if np.all(np.abs(x) < math.pi): best = min(best, 2 + np.sum(1 - np.cos(x)))
check('VORTEX III: twist is an equilibrium; E0, B and margins as reported for n = 8, 24, 72, 216; n = 8: E0 = 8 - 4 sqrt 2; 3E0 < 2 for n >= 72; random search on the boundary (n = 8) finds nothing below B',
      ok and best >= 2 + 7 * (1 - math.cos(math.pi / 7)) - 1e-9, out)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
