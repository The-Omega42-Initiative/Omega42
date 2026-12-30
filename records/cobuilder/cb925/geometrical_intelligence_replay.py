"""geometrical_intelligence_replay.py -- independent replay of ChatGPT's Geometrical Intelligence V, VI, VIII and X
(records/investigation_archive/2026-12-30_geometrical_intelligence_{v,vi,viii,x}.md), CB-925. Written from the archive
text, not from ChatGPT's code. Python 3, standard library.

Model f(a, b) = p*b + q*a + r*a*b mod 3^k, observed on the points of {0,1,2}^2 (the origin is always 0)."""
from itertools import combinations, product
from collections import Counter
from math import comb
GRID = [(a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0)]
def ev(c, pt, m): p, q, r = c; a, b = pt; return (p * b + q * a + r * a * b) % m
def weight(c, pts, m): return sum(ev(c, x, m) != 0 for x in pts)
out = {}
# V: mod 9, all 728 nonzero coefficient differences on the 8 grid points
h = Counter(weight(c, GRID, 9) for c in product(range(9), repeat=3) if any(c))
out["V weight histogram mod 9 (728 differences)"] = dict(sorted(h.items()))
# VI: mod 3, every nonempty subset of the 8 points, the minimum distance over the 26 nonzero differences
D3 = [c for c in product(range(3), repeat=3) if any(c)]
hist = {}
for n in range(1, 9):
    hist[n] = dict(sorted(Counter(min(weight(c, S, 3) for c in D3) for S in combinations(GRID, n)).items()))
out["VI minimum distance by subset size (mod 3)"] = hist
best6 = [S for S in combinations(GRID, 6) if min(weight(c, S, 3) for c in D3) == 3]
out["VI six-point subsets with distance 3"] = len(best6)
SIX = ((0, 1), (1, 0), (1, 1), (1, 2), (2, 1), (2, 2))
out["VI the example subset is one of them"] = SIX in best6
# VI lifting: distance mod 9 on SIX equals distance mod 3
out["VI distance mod 9 on the six points"] = min(weight(c, SIX, 9) for c in product(range(9), repeat=3) if any(c))
# VIII: radius-one lookup on SIX mod 9 for the 729 bilinear laws
def obs(c, pts, m): return tuple(ev(c, x, m) for x in pts)
table = {}; collisions = 0
for c in product(range(9), repeat=3):
    y = obs(c, SIX, 9); words = [y] + [y[:i] + (v,) + y[i + 1:] for i in range(6) for v in range(9) if v != y[i]]
    for w in words:
        if w in table and table[w] != c: collisions += 1
        table[w] = c
out["VIII lookup entries and collisions"] = (len(table), collisions)
acc = rej = clean_acc = 0
for s in range(1, 9):
    for c in product(range(9), repeat=3):
        y = tuple((ev(c, x, 9) + s * x[0] * x[0]) % 9 for x in SIX)
        words = [y] + [y[:i] + (v,) + y[i + 1:] for i in range(6) for v in range(9) if v != y[i]]
        for j, w in enumerate(words):
            if w in table: acc += 1; clean_acc += (j == 0)
            else: rej += 1
out["VIII out-of-family g = f + s a^2: accepted, rejected, clean accepted"] = (acc, rej, clean_acc, "total", acc + rej)
# VIII expanded family f + s a^2 on the 8 points, mod 3
D4 = [c for c in product(range(3), repeat=4) if any(c)]
def ev4(c, pt, m): p, q, r, s = c; a, b = pt; return (p * b + q * a + r * a * b + s * a * a) % m
out["VIII expanded family weight histogram mod 3"] = dict(sorted(Counter(sum(ev4(c, x, 3) != 0 for x in GRID) for c in D4).items()))
# X: triangular Newton interpolation from (d+1)(d+2)/2 observations
def f_target(a, b, d, i, c): return (a + b + c * comb(a, i) * comb(b, d - i)) % 9
res = {}
for d in range(1, 7):
    cases = ok = 0
    for i in range(0, 4):
        j = d - i
        if not (0 <= j <= 3): continue
        for c in range(1, 9):
            cases += 1
            pts = [(u, v) for u in range(d + 1) for v in range(d + 1 - u)]
            coef = {}
            for (u, v) in sorted(pts, key=lambda t: (t[0] + t[1], t[0])):
                val = f_target(u, v, d, i, c) - sum(coef[(s, t)] * comb(u, s) * comb(v, t) for (s, t) in coef)
                coef[(u, v)] = val % 9
            recon = lambda a, b: sum(coef[(s, t)] * comb(a, s) * comb(b, t) for (s, t) in coef) % 9
            ok += all(recon(a, b) == f_target(a, b, d, i, c) for a in range(9) for b in range(9))
    res[d] = {"cases": cases, "pass": ok, "obs": (d + 1) * (d + 2) // 2}
out["X triangular interpolation"] = res
out["IX 9^81 exact"] = (9 ** 81, "%.4e" % float(9 ** 81))
for k, v in out.items(): print(k, ":", v)
