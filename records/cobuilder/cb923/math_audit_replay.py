"""math_audit_replay.py -- independent replay of ChatGPT's mathematical audit tranche 1 (2026-12-30_math_audit_replay.md), CB-923.
Observation of a state s = (a, b) mod 3^k at time t: the first coordinate of A^t s, as an integer in [0, 3^k), reduced mod 7,
with A(a, b) = (b, a + b). A team of times distinguishes the states when the observation vectors are all different.
MF221: the seven phases at k = 6, the class sizes, and the mean number of extra phases needed. Python 3, standard library."""
from collections import Counter
TEAMS = {2: [0, 2, 5], 3: [0, 1, 4, 19], 4: [0, 94, 145, 152, 195], 5: [0, 5, 44, 199, 243, 562],
         6: [0, 11, 502, 510, 737, 777, 1820, 1842]}
def orbit_obs(k, times):
    m = 3 ** k; T = max(times); want = set(times); res = {}
    for a in range(m):
        for b in range(m):
            x, y, v = a, b, []
            for t in range(T + 1):
                if t in want: v.append(x % 7)
                x, y = y, (x + y) % m
            res[(a, b)] = tuple(v)
    return res
out = {}
for k, team in TEAMS.items():
    o = orbit_obs(k, team); out[k] = (len(o), len(set(o.values())) == len(o))
print("teams distinguish all states:", out, "sum", sum(n for n, _ in out.values()))
P = [0, 10, 1346, 716, 147, 1005, 1218]
o = orbit_obs(6, P); cls = Counter(o.values()); sizes = Counter(cls.values())
print("MF221 class sizes (size: number of classes):", dict(sorted(sizes.items())))
