"""srh_fault_boundary_replay.py -- independent replay of ChatGPT's 190,050-case SRH adversarial challenge
(2026-12-30_srh_challenge.md), CB-924. Written without reading chatgpt_srh_fault_boundary.py.

The 24 codewords are the rotations of the indicator of S = {0, 5, 8, 12, 18} in Z/24. For every set of k flipped
positions (k = 1..6) applied to codeword 0, the received word is decoded by minimum Hamming distance and classed as:
correct unique, a tie that includes the original, wrong unique, or a wrong tie. Rotation symmetry makes codeword 0
representative of all 24. Also: the abstaining decoder that accepts only a unique nearest codeword at distance <= 2.
Python 3, standard library."""
from itertools import combinations
from collections import Counter
N, S = 24, (0, 5, 8, 12, 18)
words = [frozenset((s + r) % N for s in S) for r in range(N)]
def dist(a, b): return len(a ^ b)
table = {}
abstain = Counter()
for k in range(1, 7):
    c = Counter()
    for flips in combinations(range(N), k):
        y = words[0] ^ frozenset(flips)
        d = [dist(y, w) for w in words]; m = min(d); nearest = [i for i, x in enumerate(d) if x == m]
        if nearest == [0]: c["correct unique"] += 1
        elif 0 in nearest: c["tie includes original"] += 1
        elif len(nearest) == 1: c["wrong unique"] += 1
        else: c["wrong tie"] += 1
        if len(nearest) == 1 and m <= 2: abstain[(k, "accepted correct" if nearest == [0] else "accepted WRONG")] += 1
        else: abstain[(k, "abstained")] += 1
    table[k] = c
order = ["correct unique", "tie includes original", "wrong unique", "wrong tie"]
for k in range(1, 7):
    print("k=%d" % k, [table[k][o] for o in order], "total", sum(table[k].values()))
print("all", sum(sum(t.values()) for t in table.values()))
print("bounded decoder (unique nearest at distance <= 2, else abstain):")
for k in range(1, 7):
    print("k=%d" % k, {o: abstain[(k, o)] for o in ("accepted correct", "accepted WRONG", "abstained")})
