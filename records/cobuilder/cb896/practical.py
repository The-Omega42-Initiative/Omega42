"""CB-896: the native geometry applied to five practical problems, each measured against the conventional method.
X1 check digits. 10-digit identifiers; every single-digit substitution and every adjacent transposition, exhaustively over
   20000 random identifiers. Schemes: casting out nines (the digital root: vortex mathematics), a Fibonacci-weighted sum
   mod 9 (weights F_{i+1} mod 9), the Luhn scheme (mod 10), ISBN-10 (weights 10..1 mod 11).
X2 Fibonacci hashing. Keys 0..n-1 to frac(k a) on the circle: largest/smallest gap (three-gap theorem) and worst bucket load
   for m = 1024 buckets, a = 1/phi against 1/sqrt 2, pi - 3, 0.3 and 2^-10 multiples; a random hash as the control.
X3 golden-section search. Evaluations needed to locate the minimum of unimodal functions to 1e-8 on [0, 1]: golden section
   (one new evaluation per step, factor 1/phi), ternary search (two per step, factor 2/3), dichotomous search (two per step,
   factor about 1/2). Fibonacci search with a fixed budget as the optimum.
X4 predictability of Fibonacci-type generators. The native generator mod 3^k and an additive lagged Fibonacci generator
   x_n = x_{n-5} + x_{n-17} mod 2^16: the number of outputs after which every later output is predicted exactly, by solving
   the linear recurrence from the outputs alone.
X5 phyllotaxis. Vogel spiral, point n at angle n theta, radius sqrt n, 2000 points: smallest nearest-neighbor distance for the
   golden angle 2 pi / phi^2 against nearby angles and a scan of 4000 angles (the scan step, 0.045 deg, misses the narrow golden optimum).
"""
import math, random, itertools
import numpy as np
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
phi = (1 + 5 ** .5) / 2
rng = random.Random(42)
# X1
def fibw(n):
    a, b = 1, 1; w = []
    for _ in range(n): w.append(a % 9); a, b = b, a + b
    return w
W9 = fibw(10)
def chk_root(d): return sum(d) % 9
def chk_fib(d): return sum(w * x for w, x in zip(W9, d)) % 9
def luhn_ok(d):
    s = 0
    for i, x in enumerate(reversed(d)):
        if i % 2 == 1:
            x *= 2
            if x > 9: x -= 9
        s += x
    return s % 10
def isbn(d): return sum((10 - i) * x for i, x in enumerate(d)) % 11
schemes = {'casting out nines': chk_root, 'Fibonacci-weighted mod 9': chk_fib, 'Luhn mod 10': luhn_ok, 'ISBN-10 mod 11': isbn}
stats = {k: [0, 0, 0, 0] for k in schemes}   # subst detected, subst total, transp detected, transp total
for _ in range(20000):
    d = [rng.randrange(10) for _ in range(10)]
    base = {k: f(d) for k, f in schemes.items()}
    for i in range(10):
        for x in range(10):
            if x == d[i]: continue
            e = d[:]; e[i] = x
            for k, f in schemes.items():
                stats[k][1] += 1; stats[k][0] += f(e) != base[k]
    for i in range(9):
        if d[i] == d[i + 1]: continue
        e = d[:]; e[i], e[i + 1] = e[i + 1], e[i]
        for k, f in schemes.items():
            stats[k][3] += 1; stats[k][2] += f(e) != base[k]
rates = {k: (round(100 * s[0] / s[1], 2), round(100 * s[2] / s[3], 2)) for k, s in stats.items()}
for k, v in rates.items(): print('   %-26s substitutions %6.2f %%  transpositions %6.2f %%' % (k, *v))
ok = rates['ISBN-10 mod 11'] == (100.0, 100.0) and rates['casting out nines'][1] == 0.0 and rates['Fibonacci-weighted mod 9'][1] > 80
check('X1 check digits (20000 identifiers, all single errors)', ok, 'weights mod 9: %s' % W9)
# X2
def gaps(a, n):
    p = np.sort((np.arange(n) * a) % 1.0); g = np.diff(np.concatenate([p, [p[0] + 1]]))
    if g.min() <= 1e-12: return math.inf, len(np.unique(np.round(g, 9)))
    return g.max() / g.min(), len(np.unique(np.round(g, 9)))
def load(a, n, m=1024):
    if a is None: b = np.array([rng.randrange(m) for _ in range(n)])
    else: b = np.floor(((np.arange(n) * a) % 1.0) * m).astype(int)
    return np.bincount(b, minlength=m).max()
mult = {'1/phi': 1 / phi, '1/sqrt 2': 2 ** -.5, 'pi - 3': math.pi - 3, '0.3': 0.3, '0.3 + 1e-6': 0.3 + 1e-6}
out = {}
for k, a in mult.items():
    worst = max(gaps(a, n)[0] for n in range(10, 3000, 7))
    out[k] = (round(worst, 3), max(load(a, n) for n in (1024, 2048, 4096)))
rand_load = max(load(None, n) for n in (1024, 2048, 4096))
for k, v in out.items(): print('   %-12s worst gap ratio %10.3f   worst bucket load %d (n = 1024, 2048, 4096; ideal 1, 2, 4)' % (k, *v))
print('   random hash worst bucket load %d' % rand_load)
three = all(gaps(1 / phi, n)[1] <= 3 for n in range(10, 3000, 7))
print('   three gap lengths for 1/phi at every n tested: %s' % three)
ok = three and out['1/phi'][0] <= phi ** 2 + 1e-6 and out['1/phi'][0] == min(v[0] for v in out.values()) and out['1/phi'][1] <= rand_load
check('X2 Fibonacci hashing: at most three gap lengths; the golden multiplier has the smallest worst gap ratio (<= phi^2) and beats the random hash', ok, 'golden %.3f vs phi^2 %.3f' % (out['1/phi'][0], phi ** 2))
# X3
funcs = [lambda x: (x - 0.3141592) ** 2, lambda x: abs(x - 0.7777) + 0.1 * (x - 0.7777) ** 2, lambda x: -math.sin(math.pi * x ** 1.3), lambda x: math.cosh(4 * (x - 0.123))]
def golden(f, tol=1e-8):
    a, b = 0.0, 1.0; r = 1 / phi; c = b - r * (b - a); d = a + r * (b - a); fc, fd = f(c), f(d); n = 2
    while b - a > tol:
        if fc < fd: b, d, fd = d, c, fc; c = b - r * (b - a); fc = f(c)
        else: a, c, fc = c, d, fd; d = a + r * (b - a); fd = f(d)
        n += 1
    return n
def ternary(f, tol=1e-8):
    a, b = 0.0, 1.0; n = 0
    while b - a > tol:
        c, d = a + (b - a) / 3, b - (b - a) / 3; n += 2
        if f(c) < f(d): b = d
        else: a = c
    return n
def dichot(f, tol=1e-8, dl=1e-10):
    a, b = 0.0, 1.0; n = 0
    while b - a > tol:
        m_ = (a + b) / 2; n += 2
        if f(m_ - dl) < f(m_ + dl): b = m_ + dl
        else: a = m_ - dl
    return n
ev = [(golden(f), ternary(f), dichot(f)) for f in funcs]
fib = [0, 1]   # fib[i] = F_i
while fib[-1] < 1e8: fib.append(fib[-1] + fib[-2])
fib_budget = len(fib) - 2   # N evaluations reduce the interval by F_(N+1): smallest N with F_(N+1) >= 1e8
print('   evaluations (golden, ternary, dichotomous): %s; Fibonacci search budget for 1e-8: %d' % (ev, fib_budget))
ok = all(g < t for g, t, d_ in ev) and all(abs(g - fib_budget) <= 2 for g, t, d_ in ev)
check('X3 golden-section search needs fewer evaluations than ternary search on all four functions; within 2 of the Fibonacci optimum', ok)
# X4
def solve_rec_mod(seq, order, m):
    """find coefficients c with seq[t] = sum c_j seq[t-j] mod m by brute force over small order (mod 3^k)"""
    for c in itertools.product(range(m), repeat=order):
        if all(seq[t] == sum(c[j] * seq[t - 1 - j] for j in range(order)) % m for t in range(order, len(seq))): return c
    return None
m = 27; s = [5, 11]
while len(s) < 200: s.append((s[-1] + s[-2]) % m)
need_known = 2   # reference: the law is known, the state is two outputs
need_unknown = None
for n in range(3, 12):
    c = solve_rec_mod(s[:n], 2, m)
    if c is None: continue
    pred = s[:n]
    while len(pred) < 200: pred.append((c[0] * pred[-1] + c[1] * pred[-2]) % m)
    if pred == s: need_unknown = n; break
# lagged Fibonacci mod 2^16, lags (5, 17): state = 17 outputs, prediction exact from then on
M = 1 << 16; st = [rng.randrange(M) for _ in range(17)]; out_ = st[:]
while len(out_) < 5000: out_.append((out_[-5] + out_[-17]) % M)
pred = out_[:17]
while len(pred) < 5000: pred.append((pred[-5] + pred[-17]) % M)
lag_ok = pred == out_
# without knowing the lags: search lag pairs (j, k) with k <= 24 from 60 outputs
found = [(j, k) for k in range(2, 25) for j in range(1, k) if all(out_[t] == (out_[t - j] + out_[t - k]) % M for t in range(k, 60))]
ok = need_unknown == 4 and lag_ok and found == [(5, 17)]
check('X4 native generator mod 27: predicted from 2 outputs with the law, %s without; lagged Fibonacci (5, 17) mod 2^16 predicted exactly from 17 outputs, lags found from 60' % need_unknown, ok, str(found))
# X5
from scipy.spatial import cKDTree
def mind(theta, n=2000):
    k = np.arange(1, n + 1); r = np.sqrt(k); p = np.c_[r * np.cos(k * theta), r * np.sin(k * theta)]
    d, _ = cKDTree(p).query(p, 2); return d[:, 1].min()
ga = 2 * math.pi / phi ** 2
tests = {'golden 137.508 deg': ga, '137.3 deg': math.radians(137.3), '137.6 deg': math.radians(137.6), '135 deg': math.radians(135), '90 deg': math.pi / 2, '1/sqrt 2 turn': 2 * math.pi * 2 ** -.5}
md = {k: round(mind(t), 4) for k, t in tests.items()}
scan = [(mind(t), t) for t in np.linspace(0.05, math.pi, 4000)]
best = max(scan)
print('   smallest neighbor distance: %s; best of 4000 scanned angles %.4f at %.3f deg' % (md, best[0], math.degrees(best[1])))
ok = md['golden 137.508 deg'] == max(md.values()) and best[0] < md['golden 137.508 deg']
check('X5 phyllotaxis: the golden angle gives the largest smallest neighbor distance among the named angles and exceeds every one of the 4000 scanned angles (its optimum is narrower than the scan step)', ok, 'best scan at %.3f deg' % math.degrees(best[1]))
print('ALL PASS' if all(res) else 'SOME FAIL')
