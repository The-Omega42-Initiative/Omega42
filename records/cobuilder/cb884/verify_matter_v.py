"""CB-884: recompute ChatGPT ΩMATTER V (b5287195).
V1 (D1) ker B has rank E - V + 1 on connected graphs (random graphs, exact rank); adding a cycle current leaves
   every node update unchanged.
V2 (D1) ChatGPT's corrected counterexample: oriented unit triangle mod 3, a = (2, 1, 2), b = (1, 0, 0): J = (1, 0, 1)
   (cycle sum 2), next b = (0, 0, 0), next J = 0: the cycle sum of the current is not conserved.
V3 (D2) principal-phase winding: phases (0, 2, 4, 6) at P = 8 give W = 1; at P = 24 the lifts (0, 2, 4, 6) and
   (0, 10, 12, 22), both congruent mod 8, give W = 0 and W = 1: no canonical refinement of the winding.
V4 (D3) N^2 is not additive: N(1)^2 = 1, N(2)^2 = 16.
"""
import random, itertools
import sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
R = random.Random(885); ok = True
for trial in range(10):
    V = 6; E = [(i, i + 1) for i in range(V - 1)] + [(i, j) for i in range(V) for j in range(i + 2, V) if R.random() < 0.4]
    B = sp.zeros(V, len(E))
    for e, (i, j) in enumerate(E): B[i, e] = 1; B[j, e] = -1
    ok &= len(E) - B.rank() == len(E) - V + 1
    ns = B.nullspace()
    for c in ns: ok &= (B * c).is_zero_matrix
check('V1 rank of ker B = E - V + 1, and cycle currents add nothing to node updates', ok)
def tri_step(a, b, m=3):
    E = [(0, 1), (1, 2), (2, 0)]; J = [pow((b[i] - b[j]) % m, 4, m) for i, j in E]
    h = [0, 0, 0]
    for (i, j), Je in zip(E, J): h[i] += Je; h[j] -= Je
    return J, [(a[i] + b[i] + h[i]) % m for i in range(3)]
J0, b1 = tri_step([2, 1, 2], [1, 0, 0]); J1, _ = tri_step([1, 0, 0], b1)
ok = J0 == [1, 0, 1] and b1 == [0, 0, 0] and J1 == [0, 0, 0] and sum(J0) % 3 != sum(J1) % 3
check('V2 the cycle sum of J changes (2 -> 0) on the unit triangle mod 3', ok, 'J0 %s, b1 %s, J1 %s' % (J0, b1, J1))
def wind(ph, P):
    d = [(ph[(i + 1) % len(ph)] - ph[i]) for i in range(len(ph))]
    pr = [((x + P // 2) % P) - P // 2 for x in d]
    assert all(abs(x) != P // 2 for x in pr)
    return sum(pr) // P
ok = wind([0, 2, 4, 6], 8) == 1 and wind([0, 2, 4, 6], 24) == 0 and wind([0, 10, 12, 22], 24) == 1 and all(x % 8 == y for x, y in zip([0, 10, 12, 22], [0, 2, 4, 6]))
check('V3 winding 1 at P = 8; lifts at P = 24 give 0 and 1', ok)
N = lambda a, b: a * a + a * b - b * b
ok = N(1, 0) ** 2 == 1 and N(2, 0) ** 2 == 16
check('V4 N^2 not additive: N(1)^2 = 1, N(2)^2 = 16', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
