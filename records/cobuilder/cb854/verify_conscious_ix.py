#!/usr/bin/env python3
"""CB-854: recompute ChatGPT ΩCONSCIOUS IX (938deb13, P0108 v1.30 §10.14), R72: the entropy deficit of the synchronized pair walk.
Claim: with t = 4q + r, D_t = C_r 3^(-3t/4) + o(3^(-3t/4)) trits, C_r = (4 + 2r) 3^(-r/4) / ln 3 (C_0..C_3 = 3.6409569065, 4.1497934812,
4.2042149002, 3.9931406391); the eight conductor-3 squared amplitudes sum to 2 (4 + 2r) 3^(-t + q).
X1 the coarse squared-amplitude sum (exact rationals from the evolved law) equals 2 (4 + 2r) 3^(-t + q) for t = 1 to 40 (j = 1 and 2).
X2 the scaled deficit D_t 3^(3t/4) / C_r tends to 1 (60-digit arithmetic, j = 1 to t = 60, j = 2 to t = 48).
X3 the four constants. X4 every non-coarse character decays at most at rate 3^(-3/4) per step (j = 2, 3).
X5 ChatGPT's W5 values H_10, H_20. X6 ChatGPT's value t = 20, scaled deficit 3.6409578."""
import math, sys, itertools
from fractions import Fraction as Fr
import mpmath
mpmath.mp.dps = 60
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def mu(j):
    q = 3 ** j; c = [0] * q
    for x in range(q): c[pow(x, 4, q)] += 1
    return {u: Fr(v, q) for u, v in enumerate(c) if v}
def evolve(j, T):
    q = 3 ** j; m = mu(j); P = {(0, 0): Fr(1)}; out = [P]
    for t in range(T):
        Q = {}
        for (y1, y2), w in P.items():
            for u, pu in m.items():
                key = (y2, (y1 + y2 - u) % q); Q[key] = Q.get(key, 0) + w * pu
        P = Q; out.append(P)
    return out
C = [(4 + 2 * r) * 3 ** (-r / 4) / math.log(3) for r in range(4)]
check('X3 C_0..C_3 = 3.6409569065, 4.1497934812, 4.2042149002, 3.9931406391',
      all(abs(c - w) < 5e-11 for c, w in zip(C, (3.6409569065, 4.1497934812, 4.2042149002, 3.9931406391))), ['%.10f' % c for c in C])
def coarse_sq(P, q):
    # squared amplitudes of the eight characters of conductor 3: xi = (q/3) (x1, x2), (x1, x2) != (0, 0) mod 3
    tot = 0
    for x1, x2 in itertools.product(range(3), repeat=2):
        if (x1, x2) == (0, 0): continue
        s = mpmath.mpc(0)
        for (y1, y2), w in P.items(): s += mpmath.mpf(w.numerator) / w.denominator * mpmath.expjpi(2 * mpmath.mpf(x1 * y1 + x2 * y2) / 3)
        tot += abs(s) ** 2
    return tot
def deficit(P, q):
    Hm = -sum(mpmath.mpf(w.numerator) / w.denominator * mpmath.log(mpmath.mpf(w.numerator) / w.denominator, 3) for w in P.values() if w)
    return 2 * mpmath.log(q, 3) - Hm
ok1 = True; ok2 = True; R = {}
for j, T in ((1, 60), (2, 48)):
    q = 3 ** j; L = evolve(j, T)
    for t in range(1, T + 1):
        qq, r = divmod(t, 4)
        if t <= 40: ok1 &= abs(coarse_sq(L[t], q) - 2 * (4 + 2 * r) * mpmath.mpf(3) ** (-t + qq)) < mpmath.mpf(10) ** -40
        R[(j, t)] = deficit(L[t], q) * mpmath.mpf(3) ** (mpmath.mpf(3) * t / 4) / C[r]
    print('   j = %d: scaled deficit / C_r at t = %s: %s' % (j, [T - 12, T - 8, T - 4, T - 3, T - 2, T - 1, T], [mpmath.nstr(R[(j, t)], 10) for t in (T - 12, T - 8, T - 4, T - 3, T - 2, T - 1, T)]))
    errs = [abs(R[(j, t)] - 1) for t in range(T - 7, T + 1)]
    ok2 &= max(errs) < (1e-5 if j == 1 else 1e-3) and max(abs(R[(j, t)] - 1) for t in range(T - 3, T + 1)) < max(abs(R[(j, t)] - 1) for t in range(T - 23, T - 19))
check('X1 the eight coarse squared amplitudes sum exactly to 2 (4 + 2r) 3^(-t + q), t = 1 to 40, j = 1 and 2', ok1)
check('X2 the scaled deficit tends to C_r in each of the four phases (j = 1 to t = 60, j = 2 to t = 48)', ok2)
ok4 = True
for j in (2, 3):
    q = 3 ** j; m = mu(j); F = {}
    for eta in range(q): F[eta] = abs(sum(float(p) * complex(math.cos(2 * math.pi * eta * u / q), math.sin(2 * math.pi * eta * u / q)) for u, p in m.items()))
    Lp = 8 * 3 ** (j - 1); v = [(0, 1)]
    for _ in range(Lp - 1): a, b = v[-1]; v.append((b, (a + b) % q))
    worst = 0
    for x1, x2 in itertools.product(range(q), repeat=2):
        if x1 % (q // 3) == 0 and x2 % (q // 3) == 0: continue  # coarse characters and the trivial one
        rate = math.exp(sum(math.log(max(F[(x1 * a + x2 * b) % q], 1e-300)) for a, b in v) / Lp); worst = max(worst, rate)
    ok4 &= worst <= 3 ** (-3 / 4) + 1e-12
    print('   j = %d: slowest non-coarse rate %.9f (3^-3/4 = %.9f)' % (j, worst, 3 ** (-3 / 4)))
check('X4 every non-coarse character decays at least as fast as 3^(-3/4) per step (j = 2, 3)', ok4)
L1 = evolve(1, 20)
H = lambda P: -sum(float(w) * math.log(float(w), 3) for w in P.values())
check('X5 ChatGPT W5: H_10 = 1.9989093577058556, H_20 = 1.9999997462553907', abs(H(L1[10]) - 1.9989093577058556) < 1e-13 and abs(H(L1[20]) - 1.9999997462553907) < 1e-13)
check('X6 scaled deficit at t = 20 (j = 1) is 3.6409578', abs(R[(1, 20)] * C[0] - mpmath.mpf('3.6409578')) < 5e-7, mpmath.nstr(R[(1, 20)] * C[0], 10))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
