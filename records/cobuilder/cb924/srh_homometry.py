"""srh_homometry.py -- the sets of Z/24 with the same cyclic difference multiset as S = {0, 5, 8, 12, 18}, up to
rotation and reflection (CB-924): the first instance of the cyclic turnpike that SRH_CROSSWALK.md proposes for
ΩGEOMETRIA. Python 3, standard library."""
from itertools import combinations
from collections import Counter
N = 24
def diffs(P): return tuple(sorted(Counter((a - b) % N for a in P for b in P if a != b).items()))
def canon(P):
    forms = []
    for sgn in (1, -1):
        Q = [(sgn * x) % N for x in P]
        for r in range(N): forms.append(tuple(sorted((x + r) % N for x in Q)))
    return min(forms)
S = (0, 5, 8, 12, 18); target = diffs(S)
same = {canon(P) for P in combinations(range(N), 5) if diffs(P) == target}
print("cyclic difference multiset of S:", dict(target))
print("classes (rotation and reflection) with this multiset:", sorted(same))
print("S is determined by its overlap profile up to rotation and reflection:", len(same) == 1)
