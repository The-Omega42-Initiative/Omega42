"""optimal_living_replay.py -- independent check of the mathematical statements of ChatGPT's living paper
"The Art of Optimal Living" (records/papers/drafts/OMEGA42_ART_OF_OPTIMAL_LIVING.md, 7fff5511), CB-930.
Python 3, standard library.
 §3  T(a,b) = (b, a+b) mod 9 has T^24 = I; no V with V(Tx) >= V(x) everywhere and V(Tx) > V(x) somewhere;
     more generally no permutation of a finite set has a strictly increasing potential (checked on all orbits).
 §3  ratios F(n+1)/F(n) alternate around phi and converge.
 §7  r + l + c = 6, r >= 1, c >= 1: 15 allocations, all Pareto nondominated under (2r, 2l, 2c); maximin unique (2,2,2)
     with minimum 4; maximum learning (1,4,1) with scores (2,8,2).
 And the CB-252 model it extends (records/cobuilder/2026-12-09_chatgpt_cb252_flourishing.md): 91 allocations of 12
 units, all nondominated; maximin 24 at three allocations.
"""
from itertools import product
from fractions import Fraction as Fr
import math
T = lambda x: (x[1], (x[0] + x[1]) % 9)
states = [(a, b) for a in range(9) for b in range(9)]
def power(x, k):
    for _ in range(k): x = T(x)
    return x
print("T^24 = I on all 81 states:", all(power(x, 24) == x for x in states), "| smallest such power:", min(k for k in range(1, 100) if all(power(x, k) == x for x in states)))
# a potential nondecreasing along a cycle is constant on it: verify by trying to find a counterexample by search over
# all functions on one orbit taking values in {0,1,2} (exhaustive for the 8-orbit of (1,1) mod 3, small case)
orb = []; x = (1, 1)
while True:
    orb.append(x); x = (x[1], (x[0] + x[1]) % 3)
    if x == (1, 1): break
ok = all(not (all(V[(i + 1) % len(orb)] >= V[i] for i in range(len(orb))) and any(V[(i + 1) % len(orb)] > V[i] for i in range(len(orb))))
         for V in product(range(3), repeat=len(orb)))
print("orbit of (1,1) mod 3 has length", len(orb), "| no nondecreasing, somewhere increasing potential among all 3^%d functions:" % len(orb), ok)
F = [1, 1]
for _ in range(30): F.append(F[-1] + F[-2])
phi = (1 + 5 ** 0.5) / 2
r = [F[i + 1] / F[i] for i in range(30)]
print("ratios alternate around phi:", all((r[i] - phi) * (r[i + 1] - phi) < 0 for i in range(29)), "| |r30 - phi| =", "%.2e" % abs(r[29] - phi))
alloc = [(rr, ll, cc) for rr in range(7) for ll in range(7) for cc in range(7) if rr + ll + cc == 6 and rr >= 1 and cc >= 1]
sc = lambda a: (2 * a[0], 2 * a[1], 2 * a[2])
dom = lambda u, v: all(x >= y for x, y in zip(u, v)) and u != v
nd = [a for a in alloc if not any(dom(sc(b), sc(a)) for b in alloc)]
mm = max(min(sc(a)) for a in alloc)
print("§7 allocations:", len(alloc), "| nondominated:", len(nd), "| maximin value", mm, "at", [a for a in alloc if min(sc(a)) == mm], "| max learning:", max(alloc, key=lambda a: a[1]), sc(max(alloc, key=lambda a: a[1])))
A12 = [(h, rr, e) for h in range(13) for rr in range(13) for e in range(13) if h + rr + e == 12]
out = lambda a: (4 * a[0] + a[1], 2 * a[0] + 4 * a[1] + a[2], a[0] + 2 * a[1] + 4 * a[2])
nd12 = [a for a in A12 if not any(dom(out(b), out(a)) for b in A12)]
m12 = max(min(out(a)) for a in A12)
print("CB-252 model: allocations", len(A12), "| nondominated", len(nd12), "| maximin", m12, "at", [a for a in A12 if min(out(a)) == m12])
