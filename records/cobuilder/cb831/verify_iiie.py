#!/usr/bin/env python3
"""CB-831: recompute ChatGPT OmegaPHYSICS III-E (4a5ff599): minimum energy of non-synchronized phase assignments
= (1 - cos(2 pi/q)) * (minimum cut); exhaustive for q = 8, n = 4 and 6, path / ring / complete, unit weights."""
import itertools, math, sys
def graphs(n):
    path = [(i, i + 1) for i in range(n - 1)]
    ring = path + [(n - 1, 0)]
    comp = [(i, j) for i in range(n) for j in range(i + 1, n)]
    return {'path': path, 'ring': ring, 'complete': comp}
def mincut(n, E):
    best = None
    for r in range(1, n):
        for S in itertools.combinations(range(n), r):
            S = set(S); c = sum(1 for i, j in E if (i in S) != (j in S))
            best = c if best is None else min(best, c)
    return best
q = 8; total = 0; ok = True; out = []
for n in (4, 6):
    for name, E in graphs(n).items():
        m = None
        for s in itertools.product(range(q), repeat=n - 1):
            s = (0,) + s
            if len(set(s)) == 1: continue
            total += 1
            e = sum(1 - math.cos(2 * math.pi * (s[i] - s[j]) / q) for i, j in E)
            m = e if m is None else min(m, e)
        pred = (1 - math.cos(2 * math.pi / q)) * mincut(n, E)
        ok &= abs(m - pred) < 1e-12; out.append((n, name, round(m / (1 - math.cos(2 * math.pi / q)), 9)))
print(out, 'configurations', total)
fac = {qq: 1 - math.cos(2 * math.pi / qq) for qq in (8, 24, 72)}
print('factors', {k: round(v, 8) for k, v in fac.items()}, 'ratio 24/8', round(fac[24] / fac[8], 5))
ok &= total == 99834 and abs(fac[24] - 0.03407417) < 1e-8 and abs(fac[8] - 0.29289322) < 1e-8 and abs(fac[72] - 0.00380530) < 1e-8 and abs(fac[24] / fac[8] - .11634) < 1e-5
print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
