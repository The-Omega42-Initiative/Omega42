#!/usr/bin/env python3
"""CB-833: recompute ChatGPT OmegaPHYSICS III-G (ccc55579) and III-H (afd4328b)."""
import math, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
# III-G
q = lambda l: 8 * 3 ** (l - 1)
mins, nested_ok, tot, argmin1 = [], True, 0, True
for k in range(1, 8):
    Q = q(k); tot += Q; best = None; arg = None; bestn = None
    for d in range(1, Q):
        E = sum(1 for l in range(1, k + 1) if d % q(l)) / k
        bestn = E if bestn is None else min(bestn, E)
        C = sum(1 - math.cos(2 * math.pi * d / q(l)) for l in range(1, k + 1)) / (2 * k)
        if best is None or C < best - 1e-15: best, arg = C, d
    nested_ok &= abs(bestn - 1 / k) < 1e-12; mins.append(round(best, 10)); argmin1 &= arg == 1
    nested_ok &= best >= 0.1464466094 / k - 1e-12 and best <= math.pi ** 2 / (64 * k) * 9 / 8 + 1e-12
ref = [.1464466094, .08174184813, .05512878241, .04139946804, .03312427528, .02760399800, .02366061117]
check('III-G nested indicator gap 1/k; sparse cosine minima, bounds 0.1464/k <= gap <= (pi^2/64k)(9/8), argmin d = 1, 8744 differences',
      nested_ok and tot == 8744 and argmin1 and all(abs(a - b) < 1e-10 for a, b in zip(mins, ref)), (tot, mins))
# III-H
def code(a, b, m): return (a, b, (a + b) % m, (a + 2 * b) % m)
def dec(y, m):
    s = (y[2] - y[0] - y[1]) % m; t = (y[3] - y[0] - 2 * y[1]) % m
    u = s if t == s else 0; v = s if t == (2 * s) % m else 0
    return ((y[0] + u) % m, (y[1] + v) % m, s, t)
def inv(z, m):
    A, B, s, t = z; u = s if t == s else 0; v = s if t == (2 * s) % m else 0
    x = (A - u) % m; w = (B - v) % m; return (x, w, (x + w + s) % m, (x + 2 * w + t) % m)
counts = []; ok = True
for k in range(1, 5):
    m = 3 ** k; n = 0
    for a in range(m):
        for b in range(m):
            c = code(a, b, m)
            for pos in range(4):
                for e in range(1, m):
                    y = list(c); y[pos] = (y[pos] + e) % m; y = tuple(y); z = dec(y, m); n += 1
                    if z[:2] != (a, b) or inv(z, m) != y: ok = False
    counts.append(n)
# permutation on all m^4 and syndrome cardinality, k = 1, 2
perm_ok = True; card = []
for k in (1, 2):
    m = 3 ** k; seen = set()
    import itertools
    for y in itertools.product(range(m), repeat=4):
        z = dec(y, m); perm_ok &= inv(z, m) == y; seen.add(z)
    perm_ok &= len(seen) == m ** 4
    syn = {(0, 0)}
    for pos in range(4):
        for e in range(1, m):
            y = [0, 0, 0, 0]; y[pos] = e; z = dec(tuple(y), m); syn.add(z[2:])
    card.append(len(syn) == 4 * m - 3)
check('III-H decoder corrects every single error and is inverted exactly; counts 72, 2592, 75816, 2099520; permutation of all m^4 (k <= 2); 4m - 3 syndromes',
      ok and counts == [72, 2592, 75816, 2099520] and sum(counts) == 2178000 and perm_ok and all(card), counts)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
