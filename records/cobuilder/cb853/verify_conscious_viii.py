#!/usr/bin/env python3
"""CB-853: recompute ChatGPT ΩCONSCIOUS VIII (61be43ee, P0108 v1.28 §10.13). Readings of the native scalar sequence from a seed (a, b):
x0 = a, x1 = b, x2 = a + b, x3 = a + 2b. Hypothesis class: x_(t+2) = c x_t + d x_(t+1) over Z/3^k with c a unit (reversible).
I1 four readings: brute-force count of compatible (c, d) for every seed at m = 3, 9, 27, 81 (7380 seeds): 1 for primitive seeds;
   3^(2v) for seeds of valuation v < k; 2 3^(2k - 1) for the zero seed. Census: unique 8, 72, 648, 5832; ambiguous 1, 9, 81, 729.
I2 the determinant of [[a, b], [b, a + b]] is N = a^2 + ab - b^2, a unit exactly on primitive seeds.
I3 three readings: at least 2m/3 candidates for every primitive seed.
I4 seed (2, 5): unique at every depth. I5 the rival c = 1 + 3^j, d = 1 produces the same readings mod 3^j and differs mod 3^(j+1)."""
import numpy as np, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
ok1 = ok2 = ok3 = ok4 = True; census = []; seeds = 0
for k, m in enumerate((3, 9, 27, 81), 1):
    C, D = np.meshgrid(np.arange(m), np.arange(m), indexing='ij'); unit = (C % 3 != 0)
    uniq = amb = 0
    for a in range(m):
        for b in range(m):
            seeds += 1; x = [a, b, (a + b) % m, (a + 2 * b) % m]
            e1 = (C * x[0] + D * x[1] - x[2]) % m == 0; e2 = (C * x[1] + D * x[2] - x[3]) % m == 0
            n4 = int((e1 & e2 & unit).sum()); n3 = int((e1 & unit).sum())
            prim = a % 3 or b % 3
            v = next((i for i in range(k) if a % 3 ** (i + 1) or b % 3 ** (i + 1)), k)
            want = 1 if prim else (3 ** (2 * v) if v < k else 2 * 3 ** (2 * k - 1))
            ok1 &= n4 == want and (n4 > 1 or bool(e1[1, 1] and e2[1, 1]))
            if v < k: ok1 &= bool((e1 & e2)[~unit].sum() == 0)  # every compatible pair has c a unit
            ok2 &= ((a * a + a * b - b * b) % 3 != 0) == bool(prim)
            if prim: ok3 &= 3 * n3 >= 2 * m; uniq += 1
            else: amb += 1
    census.append((uniq, amb))
    x = [2 % m, 5 % m, 7 % m, 12 % m]
    ok4 &= int((((C * x[0] + D * x[1] - x[2]) % m == 0) & ((C * x[1] + D * x[2] - x[3]) % m == 0) & unit).sum()) == 1
check('I1 four readings: 1, 3^(2v), 2 3^(2k - 1) compatible reversible pairs; for v < k every compatible pair has c a unit (%d seeds)' % seeds, ok1 and seeds == 7380)
check('I1b census unique / ambiguous: (8, 1), (72, 9), (648, 81), (5832, 729)', census == [(8, 1), (72, 9), (648, 81), (5832, 729)], census)
check('I2 N = a^2 + ab - b^2 is a unit exactly on primitive seeds', ok2)
check('I3 three readings leave at least 2m/3 candidates on every primitive seed', ok3)
check('I4 seed (2, 5) identified uniquely at m = 3, 9, 27, 81', ok4)
ok5 = True
for j in range(1, 5):
    M = 3 ** (j + 2); c = 1 + 3 ** j
    def seq(cc, n=12, a=2, b=5):
        s = [a, b]
        for _ in range(n): s.append((cc * s[-2] + s[-1]) % M)
        return s
    s1, s2 = seq(1), seq(c)
    ok5 &= all((p - q) % 3 ** j == 0 for p, q in zip(s1, s2)) and any((p - q) % 3 ** (j + 1) for p, q in zip(s1, s2))
check('I5 the rival c = 1 + 3^j agrees with the native law through depth j and differs at depth j + 1 (j = 1 to 4)', ok5)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
