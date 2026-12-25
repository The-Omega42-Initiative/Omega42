#!/usr/bin/env python3
"""CB-849: recompute ChatGPT ΩCONSCIOUS II (67ae3c94), section 10.7 of P0108 v1.18.
V1 coarse record I(X ; Y mod 3), X at full resolution, Y = (0, 1), X uniform on W: maxima and first zeros.
V2 calibrated ensemble, X uniform on 3W: maxima, revival times, first positive-time zero.
V3 calibrated coarse record I(X ; Y mod 3) is identically 0.
V4 primitivity filter: kick (a, b) -> (b, a + b + u); survival fraction over u for b unit and b divisible by 3.
V5 a unit-group-invariant function on R_k depends only on the valuation (orbit count of the unit group equals k + 1)."""
import math, sys
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def step(x, kind, m):
    a, b, c, d = x
    h1 = h2 = {'weak': 3 * b * d, 'unit': b * d}.get(kind, 0)
    if kind == 'pair': h1 = (b - d) ** 4; h2 = -h1
    return (b, (a + b + h1) % m, d, (c + d + h2) % m)
def H(c, n): return -sum(v / n * math.log2(v / n) for v in c.values())
def run(kind, m, T, pts, yred):
    n = len(pts); out = []; full = pts
    for t in range(T):
        cx = Counter(p[:2] for p in pts); cy = Counter(yred(p[2:]) for p in pts); cxy = Counter((p[:2], yred(p[2:])) for p in pts)
        out.append(H(cx, n) + H(cy, n) - H(cxy, n)); pts = [step(p, kind, m) for p in pts]
    return out
ident = lambda y: y; mod3 = lambda y: (y[0] % 3, y[1] % 3)
R = {}
for m in (9, 27):
    U = [(a, b, 0, 1) for a in range(m) for b in range(m)]
    C = [(a, b, 0, 1) for a in range(0, m, 3) for b in range(0, m, 3)]
    for k in ('weak', 'unit', 'pair'):
        T = 1500 if m == 27 else 500
        co = run(k, m, 200, U, mod3)
        z = [t for t in range(1, 200) if abs(co[t]) < 1e-9]
        ca = run(k, m, T, C, ident)
        zc = [t for t in range(1, T) if abs(ca[t]) < 1e-9]
        rev = [t for t in range(1, T) if [step for step in [0]] and False]
        # revival: first t > 0 at which the calibrated ensemble returns to the start state set
        pts = C[:]; S0 = set(C); r = None
        for t in range(1, T):
            pts = [step(p, k, m) for p in pts]
            if pts == C: r = t; break
        cc = run(k, m, 200, C, mod3)
        R[(k, m)] = (max(co), z[:1], max(ca), r, zc[:1], max(cc))
        print('   m %2d %-4s coarse I(X;Ymod3): max %.6f first zero %s | calibrated: max %.6f revival %s first zero %s | calibrated coarse max %.2g' % ((m, k) + R[(k, m)]))
check('V1 ChatGPT coarse values: weak 0; unit 2.564406 / 2.679124, first zero 39; pair 3.169925, first zero 40',
      R[('weak', 9)][0] < 1e-9 and R[('weak', 27)][0] < 1e-9 and abs(R[('unit', 9)][0] - 2.564406) < 1e-6 and abs(R[('unit', 27)][0] - 2.679124) < 1e-6
      and R[('unit', 9)][1] == [39] == R[('unit', 27)][1] and all(abs(R[('pair', m)][0] - 3.169925) < 1e-6 and R[('pair', m)][1] == [40] for m in (9, 27)))
want = {('weak', 9): (0, 24, 1), ('weak', 27): (3.169925, 72, 7), ('unit', 9): (3.169925, 96, 31), ('unit', 27): (6.339850, 288, 95), ('pair', 9): (3.169925, 120, 13), ('pair', 27): (6.339850, 360, 59)}
check('V2 ChatGPT calibrated maxima, revivals and first zeros', all(abs(R[key][2] - w[0]) < 1e-6 and R[key][3] == w[1] and R[key][4] == [w[2]] for key, w in want.items()))
check('V3 calibrated coarse record identically 0', all(R[key][5] < 1e-9 for key in R))
m = 27; prim = lambda a, b: a % 3 or b % 3
s_unit = [sum(1 for u in range(m) if prim(b, a + b + u)) / m for a in range(m) for b in range(m) if prim(a, b) and b % 3]
s_div = [sum(1 for u in range(m) if prim(b, a + b + u)) / m for a in range(m) for b in range(m) if prim(a, b) and b % 3 == 0]
check('V4 kick survival 1 for b a unit and 2/3 for b divisible by 3', set(s_unit) == {1.0} and all(abs(x - 2 / 3) < 1e-12 for x in s_div))
for k in (1, 2, 3):
    m = 3 ** k; mul = lambda x, y: ((x[0] * y[0] + x[1] * y[1]) % m, (x[0] * y[1] + x[1] * y[0] + x[1] * y[1]) % m)  # a + b phi, phi^2 = 1 + phi
    units = [(a, b) for a in range(m) for b in range(m) if a % 3 or b % 3]
    seen, orbits = set(), 0
    for x in [(a, b) for a in range(m) for b in range(m)]:
        if x in seen: continue
        orbits += 1; seen |= {mul(u, x) for u in units}
    check('V5 depth %d: unit-group orbits on R_k = %d = k + 1 (invariant utility is a function of valuation)' % (k, orbits), orbits == k + 1)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
