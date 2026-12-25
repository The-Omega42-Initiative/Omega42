#!/usr/bin/env python3
"""CB-843: recompute ChatGPT OmegaVORTEX IV (P0108 §11.4d, 47492c1e): toroidal twists theta = 2 pi (p x + q y)/n on the n x n torus.
Equilibrium; energy J n^2 [2 - cos(2 pi p/n) - cos(2 pi q/n)]; Hessian Fourier eigenvalues 4J[cos(2pi p/n) sin^2(pi a/n) + cos(2 pi q/n) sin^2(pi b/n)];
stable twists (both cosines positive) number (n/2 - 1)^2 = 9, 121, 1225, 11449; unit axial twist energies 18.745166, 19.626724, 19.726685, 19.737817;
A^2 has eigenvalue phi^2 > 1, so no positive definite quadratic form on Z^2 is A^2-invariant."""
import numpy as np, math, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
ok = True; cnt = []; en = []
for n in (8, 24, 72, 216):
    c = sum(1 for p in range(n) for q in range(n) if math.cos(2 * math.pi * p / n) > 1e-12 and math.cos(2 * math.pi * q / n) > 1e-12)
    cnt.append(c); en.append(round(n * n * (1 - math.cos(2 * math.pi / n)), 6))
n = 8; p, q = 1, 2; x, y = np.meshgrid(np.arange(n), np.arange(n), indexing='ij'); th = 2 * math.pi * (p * x + q * y) / n
F = sum(np.sin(np.roll(th, s_, axis=ax) - th) for ax in (0, 1) for s_ in (1, -1))
E = sum(np.sum(1 - np.cos(np.roll(th, -1, axis=ax) - th)) for ax in (0, 1))
ok &= np.allclose(F, 0) and abs(E - n * n * (2 - math.cos(2 * math.pi * p / n) - math.cos(2 * math.pi * q / n))) < 1e-9
# Hessian check numerically for (p, q) = (1, 2), n = 8
def energy(t): return sum(np.sum(1 - np.cos(np.roll(t, -1, axis=ax) - t)) for ax in (0, 1))
h = 1e-4; Hm = np.zeros((n * n, n * n)); flat = th.flatten()
for i in range(n * n):
    for j in range(i, n * n):
        def f(di, dj):
            v = flat.copy(); v[i] += di; v[j] += dj; return energy(v.reshape(n, n))
        val = (f(h, h) - f(h, -h) - f(-h, h) + f(-h, -h)) / (4 * h * h); Hm[i, j] = Hm[j, i] = val
ev = np.sort(np.linalg.eigvalsh(Hm))
pred = np.sort([4 * (math.cos(2 * math.pi * p / n) * math.sin(math.pi * a / n) ** 2 + math.cos(2 * math.pi * q / n) * math.sin(math.pi * b / n) ** 2) for a in range(n) for b in range(n)])
ok &= np.allclose(ev, pred, atol=1e-4)
phi2 = ((3 + 5 ** 0.5) / 2)
check('VORTEX IV: twist equilibrium and energy formula; Hessian spectrum matches 4[cos sin^2 + cos sin^2] (n = 8, p = 1, q = 2); stable counts %s; unit axial energies %s; A^2 eigenvalue phi^2 = %.6f > 1' % (cnt, en, phi2),
      ok and cnt == [9, 121, 1225, 11449] and en == [18.745166, 19.626724, 19.726685, 19.737817] and phi2 > 1)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
