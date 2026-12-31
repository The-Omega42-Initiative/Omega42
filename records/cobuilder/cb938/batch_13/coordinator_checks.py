"""CB-938 batch 13, coordinator checks (Claude, main session): small exact statements in records triaged as interpretive."""
from itertools import product
N = lambda a, b: a * a + a * b - b * b
def rmul(x, y, m): a, b = x; c, d = y; return ((a * c + b * d) % m, (a * d + b * c + b * d) % m)
# cb673: coupled norm-one pairs in Z[phi]/9; with u = v = 1 mod 3; and also involutions
one = [u for u in product(range(9), repeat=2) if N(*u) % 9 == 1]
coupled = [(u, v) for u in one for v in one if u != v]
c3 = [(u, v) for u, v in coupled if u[0] % 3 == 1 and u[1] % 3 == 0 and v[0] % 3 == 1 and v[1] % 3 == 0]
inv = [(u, v) for u, v in c3 if rmul(u, u, 9) == (1, 0) and rmul(v, v, 9) == (1, 0)]
print('cb673 coupled', len(coupled), 'identity mod 3', len(c3), 'involutions among them', len(inv))
# reciprocal_selection: A^2 P = P B with P=[[1,0],[-1,1]], B=[[0,1],[-1,3]]
mm = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
A2 = [[1, 1], [1, 2]]; P = [[1, 0], [-1, 1]]; Bl = [[0, 1], [-1, 3]]
print('reciprocal_selection A2P', mm(A2, P), 'PB', mm(P, Bl), 'equal', mm(A2, P) == mm(P, Bl), '| first P [[1,0],[1,1]]:', mm(A2, [[1, 0], [1, 1]]), mm([[1, 0], [1, 1]], Bl))
# autonomy regression: queries Q=[a,b,a+b,a+2b,N] mod 9, costs [3,3,1,1,1]; greedy by partition entropy per cost
import math
W = list(product(range(9), repeat=2)); Q = [lambda a, b: a, lambda a, b: b, lambda a, b: (a + b) % 9, lambda a, b: (a + 2 * b) % 9, lambda a, b: N(a, b) % 9]; cost = [3, 3, 1, 1, 1]
def H(cands, q):
    from collections import Counter
    c = Counter(Q[q](*s) for s in cands); n = len(cands); return -sum(v / n * math.log2(v / n) for v in c.values())
hist = {}
for t in W:
    cands = W[:]; used = []; total = 0
    while len(cands) > 1:
        q = max((i for i in range(5) if i not in used), key=lambda i: (H(cands, i) / cost[i], -i)); used.append(q); total += cost[q]
        cands = [s for s in cands if Q[q](*s) == Q[q](*t)]
    assert cands == [t]; hist[total] = hist.get(total, 0) + 1
print('autonomy regression cost histogram', hist, 'total', sum(k * v for k, v in hist.items()))
# string_branes: independent shifts on (Z/N)^d reach N^d; synchronized orbit N
print('string_branes sizes', [[N_**d for d in (1, 2, 3)] for N_ in (8, 24, 72)])
