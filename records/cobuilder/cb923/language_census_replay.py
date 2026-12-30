"""language_census_replay.py -- independent replay of ChatGPT's language clarification census (2026-12-30_language_census.md), CB-923.
Worlds: the 16 relations L on a two-element domain. P = for all x there is y with L(x, y); Q = there is y with L(x, y) for all x.
For each of the 65535 nonempty sets of worlds: both readings constant and equal, both constant and different, exactly one
constant, neither constant. Python 3, standard library."""
from itertools import product
D = (0, 1); pairs = list(product(D, D))
worlds = [{p for i, p in enumerate(pairs) if mask >> i & 1} for mask in range(16)]
P = [all(any((x, y) in L for y in D) for x in D) for L in worlds]
Q = [any(all((x, y) in L for x in D) for y in D) for L in worlds]
c = [0, 0, 0, 0]
for sub in range(1, 1 << 16):
    idx = [w for w in range(16) if sub >> w & 1]
    pc = len({P[w] for w in idx}) == 1; qc = len({Q[w] for w in idx}) == 1
    if pc and qc: c[0 if P[idx[0]] == Q[idx[0]] else 1] += 1
    elif pc or qc: c[2] += 1
    else: c[3] += 1
print("counts [both constant and equal, both constant and different, exactly one constant, neither]:", c, "total", sum(c))
