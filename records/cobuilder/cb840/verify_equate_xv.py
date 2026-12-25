#!/usr/bin/env python3
"""CB-840: recompute ChatGPT OmegaEQUATE XV (P0108 v0.11 §12.6, d7d07c7a): vortex doubling D = 2I on the 81 states (mod 9).
DA = AD; D^3 = A^12 = -I mod 9; |<A, D>| = 72 (orders 24 and 6, intersection of order 2); orbits 1, 8, 72; N(Dx) = 4N(x);
D alone: 12 six-cycles on the 72 primitive states, four 2-cycles on the 8 nonzero multiples of 3, only 0 fixed;
on scalar residues: (1 2 4 8 7 5)(3 6)(0); A-orbits modulo <A>: D permutes the three primitive 24-cycles as a 3-cycle."""
import itertools, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
m = 9; pts = list(itertools.product(range(m), repeat=2))
A = lambda x: (x[1], (x[0] + x[1]) % m); D = lambda x: (2 * x[0] % m, 2 * x[1] % m)
N = lambda x: (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % m
def power(f, n, x):
    for _ in range(n): x = f(x)
    return x
comm = all(A(D(x)) == D(A(x)) for x in pts)
d3 = all(power(D, 3, x) == ((-x[0]) % m, (-x[1]) % m) == power(A, 12, x) for x in pts)
gen = set(); frontier = [lambda x: x]
G = {tuple(power(A, i, power(D, j, x)) for x in pts) for i in range(24) for j in range(6)}
orbits = []; seen = set()
for x in pts:
    if x in seen: continue
    o = {x}; fr = [x]
    while fr:
        y = fr.pop(); 
        for z in (A(y), D(y)):
            if z not in o: o.add(z); fr.append(z)
    seen |= o; orbits.append(len(o))
norm = all(N(D(x)) == (4 * N(x)) % m for x in pts)
def cyc(f, S):
    seen, out = set(), []
    for x in S:
        if x in seen: continue
        c = [x]; seen.add(x); y = f(x)
        while y != x: c.append(y); seen.add(y); y = f(y)
        out.append(len(c))
    return sorted(out)
prim = [x for x in pts if x[0] % 3 or x[1] % 3]; mult3 = [x for x in pts if x != (0, 0) and x not in prim]
dprim, dm3 = cyc(D, prim), cyc(D, mult3)
Aorb = {}
for x in prim:
    o = frozenset(power(A, i, x) for i in range(24)); Aorb.setdefault(o, len(Aorb))
perm = {Aorb[o]: Aorb[frozenset(D(y) for y in o)] for o in Aorb}
three_cycle = len(Aorb) == 3 and all(perm[i] != i for i in perm)
check('XV D = 2I commutes with A; D^3 = A^12 = -I mod 9; |<A, D>| = 72; orbits 1, 8, 72; N(Dx) = 4N(x); D: 12 six-cycles on primitive states, four 2-cycles on nonzero multiples of 3; D permutes the three 24-cycles cyclically',
      comm and d3 and len(G) == 72 and sorted(orbits) == [1, 8, 72] and norm and dprim == [6] * 12 and dm3 == [2] * 4 and three_cycle, (len(G), sorted(orbits)))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
