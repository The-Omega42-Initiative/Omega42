#!/usr/bin/env python3
"""CB-847: observation as participation, computed. An observer world X and an observed world Y coupled by e b d (P0108 §6).
O1 the observed world's own history (the sequence of Y states) has, alone, periods 1, 8, 24 mod 9; coupled with a unit e it acquires periods
   divisible by 5 (15, 30, 120 ...), which Y never has alone: the observed rhythm is created by the participation.
O2 weak participation (e = 3) creates no new period in Y's history: the census of Y's histories is that of Y alone.
O3 the relative state (X - Y) keeps its own law in every case: what participation creates is shared (common motion), not relative.
O4 information: starting from X uniform and Y fixed, the entropy of Y's distribution over time rises and falls back to 0 under weak coupling
   (reversible: the record is erased by the dynamics) but not under unit coupling within one period of the uncoupled world."""
import itertools, sys, math
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
m = 9
def T(x, e):
    a, b, c, d = x; h = e * b * d; return (b, (a + b + h) % m, d, (c + d + h) % m)
def y_period(x, e):
    seq = []; z = x
    seen = {}
    for t in range(10000):
        if z in seen: break
        seen[z] = t; seq.append(z[2:]); z = T(z, e)
    P = len(seq)
    # period of the projected sequence: smallest p dividing P with seq[t] == seq[t+p]
    for p in range(1, P + 1):
        if P % p == 0 and all(seq[t] == seq[(t + p) % P] for t in range(P)): return p
def census_y(e):
    return Counter(y_period(x, e) for x in itertools.product(range(m), repeat=4))
alone = Counter(y_period((0, 0, c, d), 0) for c in range(m) for d in range(m))
cu = census_y(1); cw = census_y(3)
five = sorted(p for p in cu if p % 5 == 0)
check('O1 Y alone has history periods %s; coupled to an observer with unit e its history periods include %s, divisible by 5' % (sorted(alone), five), set(alone) == {1, 8, 24} and len(five) > 0)
check('O2 weak participation (e = 3): Y history periods %s, no new period' % sorted(cw), set(cw) <= {1, 8, 24})
ok = True
for x in itertools.product(range(m), repeat=4):
    y = T(x, 1); r0 = ((x[0] - x[2]) % m, (x[1] - x[3]) % m); r1 = ((y[0] - y[2]) % m, (y[1] - y[3]) % m)
    ok &= r1 == (r0[1], (r0[0] + r0[1]) % m)
check('O3 the relative state X - Y follows the native law under participation (all 6561 states)', ok)
def entropy_series(e, T_steps=25):
    states = [(a, b, 0, 1) for a in range(m) for b in range(m)]
    out = []
    for t in range(T_steps):
        cnt = Counter(s[2:] for s in states); H = -sum(v / len(states) * math.log2(v / len(states)) for v in cnt.values()); out.append(round(H, 3))
        states = [T(s, e) for s in states]
    return out
Hw, Hu = entropy_series(3), entropy_series(1)
check('O4 entropy of the observed world (X uniform, Y fixed): weak coupling returns to 0 at step 24 (record erased); unit coupling does not (%s ... at 24: %s)' % (Hu[:6], Hu[24]), Hw[0] == 0 and Hw[24] == 0 and max(Hw) > 0 and Hu[24] > 0, (Hw[:10], Hu[:10]))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
