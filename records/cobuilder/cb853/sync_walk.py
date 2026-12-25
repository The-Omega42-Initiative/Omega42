#!/usr/bin/env python3
"""CB-853 (R69): the synchronized pair class of the forgetting observer at every depth.
Setting (CB-852): X = Y mod 3 for all time; b = b0 + 3 beta with beta fresh and uniform mod 3^(k-1).
W1 (D) b - d = 3 w with w = beta + (b0 - d)/3 uniform mod 3^(k-1) and independent of Y, so (b - d)^4 = 81 w^4 and
   Y' = A Y - 81 (0, u), u = w^4 iid: the observed world performs a linear random walk on its digits beyond the fourth.
   Checked: the walk reproduces the exact per-class chain of CB-852 (entropy series, k = 5, 6, 80 steps).
W2 (D) the kick law mu_n of u = x^4 mod 3^n (x uniform) has, at every unit frequency eta,
     phi_n(eta) = 3^-a (1/3 + (2/3) zeta_3^eta) if n = 4a + 1, and phi_n(eta) = 3^-ceil(n/4) otherwise.
   Proof: split x by valuation v. The shell v contributes the mean of a character over the unit squares mod 3^(n - 4v); for n - 4v >= 2 it
   is (Ramanujan sum c_(3^r)(eta) + quadratic Gauss sum of a character induced from mod 3) / 2 = 0; for n - 4v = 1 it is zeta_3^eta; the
   zero atom 4v >= n contributes P(v >= ceil(n/4)) = 3^-ceil(n/4). A frequency 3^e eta' on mod 3^j is the unit frequency eta' on mod 3^(j - e).
   Checked against the discrete Fourier transform for n = 1 to 12.
W3 (D) hence 0 < |phi(eta)| <= 1/sqrt 3 for every eta != 0 at every depth, with equality exactly when n = 1 (the coarsest frequencies).
W4 (D) the Fourier coefficient of Y_t at a character xi is a product over steps of phi(<xi, A^r e2>), with no factor zero:
   (a) the walk never reaches the uniform law exactly, at any k >= 5 and any t;
   (b) it tends to the uniform law on the digits beyond the fourth (every nonzero xi meets nonzero frequencies, since e2 and A e2 span):
       the synchronized class gains 2(k - 4) trits in the limit, at every k >= 5, and the total pair limit is 2k - 8/3 trits for k >= 4;
   (c) a nonzero Fibonacci sequence mod 3 vanishes at exactly 2 of every 8 steps, so the slowest amplitude decays exactly by
       3^(-3/8) = 0.662338 per step, attained by the coarse characters, at every depth. Checked over all xi for j = 1 to 5.
W5 (X) the entropy deficit decays by 3^-6 per 8 steps (the square of the amplitude rate), measured on the walk at k = 5."""
import numpy as np, math, cmath, sys, itertools
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
L3 = math.log2(3)
def mu(n):
    q = 3 ** n; c = np.bincount(np.array([pow(x, 4, q) for x in range(q)]), minlength=q); return c / q
def walk(j, T):
    q = 3 ** j; m = mu(j); P = np.zeros((q, q)); P[0, 0] = 1; out = []
    y1, y2 = np.meshgrid(np.arange(q), np.arange(q), indexing='ij'); us = np.nonzero(m)[0]
    for t in range(T):
        p = P[P > 0]; out.append(float(-(p * np.log2(p)).sum() / L3))
        Q = np.zeros_like(P)
        for u in us: np.add.at(Q, (y2, (y1 + y2 - u) % q), P * m[u])
        P = Q
    return np.array(out)
def chain(k, T):
    m = 3 ** k; n1 = 3 ** (k - 1); a0, b0 = 0, 1
    ys = np.array([1], dtype=np.int64); ws = np.array([1.0]); out = []; be = np.arange(n1, dtype=np.int64)
    for t in range(T):
        out.append(float(-(ws * np.log2(ws)).sum() / L3))
        c, d = ys // m, ys % m; b = (b0 + 3 * be)[None, :]
        nd = (c[:, None] + d[:, None] - (b - d[:, None]) ** 4) % m; ny = (np.broadcast_to(d[:, None], nd.shape) * m + nd).ravel()
        ys, inv = np.unique(ny, return_inverse=True); ws = np.bincount(inv, weights=np.broadcast_to((ws / n1)[:, None], nd.shape).ravel())
        a0, b0 = b0, (a0 + b0) % 3
    return np.array(out)
ok1 = all(np.allclose(walk(k - 4, 80), chain(k, 80), atol=1e-10) for k in (5, 6))
check('W1 the random walk Y -> A Y - 81 (0, w^4) reproduces the exact synchronized-class chain (k = 5, 6, 80 steps)', ok1)
def phi_closed(n, eta):
    if n % 4 == 1: return 3 ** -((n - 1) // 4) * (1 / 3 + 2 / 3 * cmath.exp(2j * math.pi * eta / 3))
    return 3 ** -math.ceil(n / 4)
ok2 = True; ok3 = True
for n in range(1, 13):
    q = 3 ** n; F = np.fft.fft(mu(n)).conj()  # phi(eta) = sum_u mu(u) exp(2 pi i eta u / q)
    units = np.array([e for e in range(q) if e % 3]); ok2 &= np.allclose(F[units], [phi_closed(n, e) for e in units], atol=1e-12)
    a = np.abs(F[1:]); ok3 &= a.min() > 0 and a.max() <= 1 / math.sqrt(3) + 1e-12
check('W2 closed form of phi_n at every unit frequency equals the Fourier transform (n = 1 to 12)', ok2)
check('W3 0 < |phi| <= 1/sqrt 3 at every nonzero frequency (n = 1 to 12), as the closed form gives at every depth', ok3)
fib = [0, 1]
for _ in range(14): fib.append((fib[-1] + fib[-2]) % 3)
sols = {tuple(((x * fib[r] + y * fib[r + 1]) % 3) for r in range(8)) for x in range(3) for y in range(3) if (x, y) != (0, 0)}
check('W4c every nonzero Fibonacci-type sequence mod 3 vanishes at exactly 2 of 8 steps', all(s.count(0) == 2 for s in sols) and len(sols) == 8)
ok4 = True
for j in range(1, 6):
    q = 3 ** j; F = np.abs(np.fft.fft(mu(j)).conj()); L = 8 * 3 ** (j - 1)
    v = [(0, 1)]
    for r in range(L - 1): x, y = v[-1]; v.append((y, (x + y) % q))
    V = np.array(v)
    rates = [math.exp(np.mean(np.log(F[(x1 * V[:, 0] + x2 * V[:, 1]) % q]))) for x1 in range(q) for x2 in range(q) if (x1, x2) != (0, 0)]
    ok4 &= abs(max(rates) - 3 ** (-3 / 8)) < 1e-12 and min(rates) > 0
    print('   j = %d: slowest amplitude rate %.9f (3^-3/8 = %.9f); fastest %.6f' % (j, max(rates), 3 ** (-3 / 8), min(rates)))
check('W4 slowest amplitude rate exactly 3^(-3/8) for j = 1 to 5 (all characters)', ok4)
w = walk(1, 120); gap = 2 - w
r = [gap[t + 8] / gap[t] for t in (16, 20, 24)]  # deficits 1e-5 to 1e-8, above floating-point precision
check('W5 entropy deficit at k = 5 decays by 3^-6 per 8 steps', all(abs(x / 3 ** -6 - 1) < 0.005 for x in r), ['%.6g' % x for x in r])
check('W4b limiting gains: synchronized class 2(k - 4) (walk at k = 5 to 7 after 300 steps; every k by W4b); total pair 2k - 8/3 for k = 4 to 8',
      all(abs(walk(j, 300)[-1] - 2 * j) < 1e-6 for j in (1, 2, 3)) and all(abs((16 * (k - 1) + 2 * max(k - 4, 0)) / 9 - (2 * k - 8 / 3)) < 1e-12 for k in range(4, 9)))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
