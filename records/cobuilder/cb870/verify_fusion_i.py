#!/usr/bin/env python3
"""CB-870: recompute ChatGPT ΩFUSION I (bf319293).
U1 G = <phi, 2> is free of rank 2: the norm of phi^a 2^b is (-1)^a 4^b, so phi^a 2^b = 1 forces a = b = 0 (checked |a|, |b| <= 30 at the
   real embedding: no exact coincidences of a log phi + b log 2 = 0).
U2 joint density: for every primitive address u mod 9 (72 units of Z[phi]/9) and every real scale interval [x, 1.01 x] (twelve x from 10^-3
   to 10^3), some phi^a 2^b (searched |a| <= 20000, |b| <= 2400; the largest needed are reported) has residue u mod 9 and real value in the interval.
U3 the absolute norm phi^a 2^b times its conjugate is (-1)^a 4^b: discrete, so the two real embeddings cannot be prescribed independently.
U4 a homogeneous response of degree d satisfies f(2x) = 2^d f(x); the doubling orbits on primitive states are free of length 2 3^(k - 1),
   leaving 4 3^(k - 1) representatives of the 8 9^(k - 1) primitive states (k = 1 to 4)."""
import math, itertools, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
phi = (1 + 5 ** 0.5) / 2; lp, l2 = math.log(phi), math.log(2)
check('U1 no a log phi + b log 2 = 0 with (a, b) != 0, |a|, |b| <= 30 (free rank 2, by the norm)', all(abs(a * lp + b * l2) > 1e-9 for a in range(-30, 31) for b in range(-30, 31) if (a, b) != (0, 0)))
m = 9
def mul(x, y): return ((x[0] * y[0] + x[1] * y[1]) % m, (x[0] * y[1] + x[1] * y[0] + x[1] * y[1]) % m)
P = 24; V = 6
phipow = [(1, 0)]
for _ in range(P - 1): phipow.append(mul(phipow[-1], (0, 1)))
two = [(pow(2, b, m), 0) for b in range(V)]
units = {x for x in itertools.product(range(m), repeat=2) if x[0] % 3 or x[1] % 3}
ok2 = True; worst = 0; worst_a = [0]
for u in units:
    for x in [10 ** (e / 2) for e in range(-6, 7) if e]:
        lo, hi = math.log(x), math.log(1.01 * x); found = False
        for a0 in range(P):
            for b0 in range(V):
                if mul(phipow[a0], two[b0]) != u: continue
                for b in sorted(range(b0 - 400 * V, b0 + 400 * V + 1, V), key=abs):
                    # choose a = a0 + P t with a log phi + b log 2 in [lo, hi]
                    t_lo = math.ceil((lo - b * l2 - a0 * lp) / (P * lp)); t_hi = math.floor((hi - b * l2 - a0 * lp) / (P * lp))
                    if t_lo <= t_hi and abs(a0 + P * t_lo) <= 20000: found = True; worst = max(worst, abs(b)); worst_a[0] = max(worst_a[0], abs(a0 + P * t_lo)); break
                if found: break
            if found: break
        ok2 &= found
check('U2 every address mod 9 meets every scale interval [x, 1.01x] (searched |b| <= 2400, |a| <= 20000)', ok2, 'largest exponents needed: |a| %d, |b| %d' % (worst_a[0], worst))
check('U3 the absolute norm of phi^a 2^b is (-1)^a 4^b (checked |a|, |b| <= 8 with the conjugate psi = -1/phi)',
      all(abs(phi ** a * 2 ** b * ((-1 / phi) ** a) * 2 ** b - (-1) ** a * 4 ** b) < 1e-6 * 4 ** abs(b) + 1e-9 for a in range(-8, 9) for b in range(-8, 9)))
ok4 = True
for k in range(1, 5):
    mm = 3 ** k; prim = [x for x in itertools.product(range(mm), repeat=2) if x[0] % 3 or x[1] % 3]; seen = set(); orbits = 0
    for x in prim:
        if x in seen: continue
        orb = set(); y = x
        while y not in orb: orb.add(y); y = (2 * y[0] % mm, 2 * y[1] % mm)
        ok4 &= len(orb) == 2 * 3 ** (k - 1); seen |= orb; orbits += 1
    ok4 &= orbits == 4 * 3 ** (k - 1)
check('U4 doubling orbits on primitive states are free of length 2 3^(k - 1); 4 3^(k - 1) representatives (k = 1 to 4)', ok4)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
