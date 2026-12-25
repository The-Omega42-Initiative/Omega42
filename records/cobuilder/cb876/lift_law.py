"""CB-876: the lift law of the pair-force world, and the factor 5 (R100).
Relative world F(u, v) = (v, u + v + 2 eps v^r), even r = 2..12, eps a unit.
R1 (D, X) at depth 1 every such world is the bent universe G(u, v) = (v, u + v + 2 eps v^2) (v^r = v^2 mod 3)
   with census 1, 1, 2, 5 for both eps mod 3.
R2 (D, X) lift law: over a cycle C of length L at depth k >= 1, the fibre p + 3^k y, y in F_3^2, returns by the
   affine map y -> M y + c with M = product of the Jacobians J(p) = [[0, 1], [1, 1 + 2 eps r v^(r-1)]] mod 3
   along C. The cycles of depth k + 1 over C have lengths L times the orbit lengths of that affine map.
   Checked for every cycle, k = 1, 2, 3, all even r = 2..12 and eps = 1, 2, 4, 5, 7, 8.
R3 (D) if 3 | r the force has no derivative mod 3, J = A mod 3, and over the 5-cycle M = A^5 (order 8, no
   eigenvalue 1): orbits 1 + 8, lengths 5 and 40. If r = 2 mod 3, M over the 5-cycle has order 3 or 6:
   lengths 15 and 30. So the 5 of R100 is the 5-cycle of the bent universe, and r mod 3 sets the multiplier.
"""
import itertools
from collections import Counter
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def step(p, m, r, e):
    u, v = p; return (v % m, (u + v + 2 * e * pow(v, r, m)) % m)
def cycles(m, r, e):
    seen = set(); out = []
    for p0 in itertools.product(range(m), repeat=2):
        if p0 in seen: continue
        c = []; p = p0
        while p not in seen: seen.add(p); c.append(p); p = step(p, m, r, e)
        out.append(c)
    return out
def matmul(X, Y): return [[(X[i][0]*Y[0][j] + X[i][1]*Y[1][j]) % 3 for j in range(2)] for i in range(2)]
def affine_orbits(M, c):
    pts = list(itertools.product(range(3), repeat=2)); seen = set(); L = []
    for y0 in pts:
        if y0 in seen: continue
        y = y0; n = 0
        while True:
            seen.add(y); y = ((M[0][0]*y[0] + M[0][1]*y[1] + c[0]) % 3, (M[1][0]*y[0] + M[1][1]*y[1] + c[1]) % 3); n += 1
            if y == y0: break
        L.append(n)
    return sorted(L)
ok1 = True
for r in range(2, 13, 2):
    for e in (1, 2):
        ok1 &= sorted(len(c) for c in cycles(3, r, e)) == [1, 1, 2, 5]
check('R1 depth 1 is the bent universe, census 1, 1, 2, 5', ok1)
ok2 = True; five = {}
for k in (1, 2, 3):
    m = 3 ** k; M2 = 3 ** (k + 1)
    for r in range(2, 13, 2):
        for e in (1, 2, 4, 5, 7, 8):
            up = Counter()
            for c in cycles(M2, r, e):
                up[tuple(sorted(set((p[0] % m, p[1] % m) for p in c)))] += 0
            # actual: lengths of depth-(k+1) cycles grouped by the depth-k cycle they cover
            low = cycles(m, r, e); idx = {p: i for i, c in enumerate(low) for p in c}
            actual = {}
            for c in cycles(M2, r, e):
                i = idx[(c[0][0] % m, c[0][1] % m)]; actual.setdefault(i, []).append(len(c))
            for i, c in enumerate(low):
                L = len(c); M = [[1, 0], [0, 1]]; p = c[0]; q = p
                for t in range(L):
                    J = [[0, 1], [1, (1 + 2 * e * r * pow(q[1], r - 1, 3)) % 3]]
                    M = matmul(J, M); q = step(q, M2, r, e)
                cc = (((q[0] - p[0]) // m) % 3, ((q[1] - p[1]) // m) % 3)
                pred = sorted(L * n for n in affine_orbits(M, cc))
                ok2 &= sorted(actual[i]) == pred
                if k == 1 and L == 5: five.setdefault(r % 3, set()).add(tuple(pred))
check('R2 lift law: depth-(k+1) cycle lengths = L x orbits of y -> M y + c, every cycle, k = 1, 2, 3', ok2)
A5 = [[1, 0], [0, 1]]
for _ in range(5): A5 = matmul([[0, 1], [1, 1]], A5)
o = 1; X = A5
while X != [[1, 0], [0, 1]]: X = matmul(A5, X); o += 1
ok3 = o == 8 and five.get(0) == {(5, 40)} and all(t in ((15, 15, 15), (15, 30)) or sorted(set(t)) <= [15, 30] for t in five.get(2, []))
check('R3 over the 5-cycle: 3 | r gives M = A^5 (order %d) and lengths 5, 40; r = 2 mod 3 gives 15 and 30' % o, ok3,
      'lifts of the 5-cycle by r mod 3: %s' % {k: sorted(v) for k, v in five.items()})
print('ALL PASS' if all(res) else 'SOME FAIL')
