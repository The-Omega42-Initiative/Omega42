"""CB-887: recompute ChatGPT ΩMATTER VIII (d0c8b8d6) and extend it: occupied cells conduct, empty cells do not.
Decorated square torus L = 3 (ΩMATTER VII): twins X_c, Y_c, shared gates Z_e, edges X_c -> Z_e -> Y_c, weight w = 2.
C1 (D, ChatGPT D1) the antisymmetric sector a_X = p_c, a_Y = -p_c, b_X = q_c, b_Y = -q_c, gates zero, is invariant, and
   each cell runs (p, q) -> (q, p + q + d w q^4) alone (exact rationals and mod 3^5, random sector states, 6 steps).
C2 (D, ChatGPT) gate response: w[(q + z - v)^4 - (q + u - z)^4] = 4 w q^3 (2z - u - v) + O(2) (sympy); at q = -1/2, w = 2
   it is u + v - 2z; at q = 0 the linear part vanishes.
C3 (D, ChatGPT correction) at depth 1 any d w prime to 3 permits a rest amplitude (every unit is a cube mod 3); for k >= 2
   the condition is d w = +-1 mod 9 (CB-886 P2).
C4 (D, CB-887) linear conduction: linearize the full map about an occupation pattern. A gate couples linearly to a cell
   exactly when the cell is occupied; so a linear perturbation started at a gate spreads only through the occupied
   cluster containing it. Two clusters on the torus: the iterates J^t e_z of a gate of one cluster never reach the
   cells or gates of the other (t <= 40), and a gate between empty cells stays alone.
C5 (D) at the 3-adic place an empty cell transmits only at quartic order: a perturbation of valuation j passes an empty
   cell with valuation >= 4j, an occupied one with valuation j (checked mod 3^9).
C6 (X) real place: for one occupied cell the linearized map has eigenvalues off the unit circle (the radial
   instability of ΩMATTER III), listed.
"""
import itertools, random
from fractions import Fraction as Fr
import numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
L = 3; W = 2
cells = list(itertools.product(range(L), repeat=2)); cedges = []
for c in cells:
    for ax in range(2):
        n = list(c); n[ax] = (n[ax] + 1) % L; cedges.append((c, tuple(n)))
V = {}
def vid(x):
    if x not in V: V[x] = len(V)
    return V[x]
for c in cells: vid(('X', c)); vid(('Y', c))
E = []
for e, (c1, c2) in enumerate(cedges):
    for c in (c1, c2): E.append((vid(('X', c)), vid(('Z', e)), W)); E.append((vid(('Z', e)), vid(('Y', c)), W))
n = len(V); d = 4
def step(a, b, mod=None):
    h = [0] * n
    for i, j, w in E:
        f = w * ((b[i] - b[j]) ** 4 if mod is None else pow((b[i] - b[j]) % mod, 4, mod)); h[i] += f; h[j] -= f
    nb = [a[i] + b[i] + h[i] for i in range(n)]
    return list(b), (nb if mod is None else [x % mod for x in nb])
R = random.Random(887); ok = True
for mod in (None, 3 ** 5):
    for trial in range(4):
        p = {c: (Fr(R.randint(-2, 2), 5) if mod is None else R.randrange(mod)) for c in cells}
        q = {c: (Fr(R.randint(-2, 2), 5) if mod is None else R.randrange(mod)) for c in cells}
        a = [0] * n; b = [0] * n
        for c in cells:
            a[V[('X', c)]] = p[c]; a[V[('Y', c)]] = -p[c]; b[V[('X', c)]] = q[c]; b[V[('Y', c)]] = -q[c]
            if mod: a = [x % mod for x in a]; b = [x % mod for x in b]
        for t in range(6):
            a, b = step(a, b, mod)
            for c in cells:
                pn, qn = q[c], (p[c] + q[c] + d * W * q[c] ** 4) if mod is None else (p[c] + q[c] + d * W * pow(q[c], 4, mod)) % mod
                p[c], q[c] = pn, qn
                ok &= a[V[('X', c)]] == p[c] and b[V[('X', c)]] == q[c]
                ok &= a[V[('Y', c)]] == ((-p[c]) if mod is None else (-p[c]) % mod) and b[V[('Y', c)]] == ((-q[c]) if mod is None else (-q[c]) % mod)
            ok &= all(a[V[x]] == 0 and b[V[x]] == 0 for x in V if x[0] == 'Z')
check('C1 antisymmetric sector invariant; each cell runs (p, q) -> (q, p + q + d w q^4) alone (exact and mod 3^5)', ok)
q_, z, u, v, w = sp.symbols('q z u v w')
G = w * ((q_ + z - v) ** 4 - (q_ + u - z) ** 4)
lin = sum(sp.diff(G, x).subs({z: 0, u: 0, v: 0}) * x for x in (z, u, v))
ok = sp.expand(lin - 4 * w * q_ ** 3 * (2 * z - u - v)) == 0 and sp.expand(lin.subs({q_: sp.Rational(-1, 2), w: 2}) - (u + v - 2 * z)) == 0 and lin.subs(q_, 0) == 0
check('C2 gate response 4 w q^3 (2z - u - v); u + v - 2z at q = -1/2, w = 2; zero at q = 0', ok)
ok = all(any(pow(s, 3, 3) == (-pow(dw, -1, 3)) % 3 for s in (1, 2)) for dw in (1, 2))
check('C3 depth 1: every unit is a cube mod 3, so any d w prime to 3 permits a rest amplitude', ok)
def jacobian(b0):
    Jb = np.zeros((n, n))
    for i, j, w_ in E:
        g = 4 * w_ * (b0[i] - b0[j]) ** 3
        Jb[i, i] += g; Jb[i, j] -= g; Jb[j, i] -= g; Jb[j, j] += g
    return np.block([[np.zeros((n, n)), np.eye(n)], [np.eye(n), np.eye(n) + Jb]])
occ = {(0, 0): 1, (0, 1): 1, (2, 2): 1}   # cluster A = {(0,0), (0,1)}, cluster B = {(2,2)} not adjacent? (2,2)-(0,2)... check
s = -0.5
b0 = np.zeros(n)
for c, o in occ.items(): b0[V[('X', c)]] = s; b0[V[('Y', c)]] = -s
J = jacobian(b0)
def coupled(e_idx):
    c1, c2 = cedges[e_idx]; return [c for c in (c1, c2) if occ.get(c)]
ok = True
for e_idx, (c1, c2) in enumerate(cedges):
    zi = V[('Z', e_idx)]
    for c in cells:
        for t in ('X', 'Y'):
            ci = V[(t, c)]; lin_coupling = J[n + zi, n + ci] != 0 or J[n + ci, n + zi] != 0
            adjacent = c in (c1, c2)
            ok &= lin_coupling == (adjacent and bool(occ.get(c)))
# reachability from a gate of cluster A
def reach(start):
    x = np.zeros(2 * n); x[n + start] = 1.0; seen = set()
    M = (np.abs(J) > 0).astype(float)
    for t in range(40):
        x = M @ x; x = (x > 0).astype(float); seen |= {i % n for i in np.nonzero(x)[0]}
    return seen
inv = {i: k for k, i in V.items()}
eA = next(i for i, (c1, c2) in enumerate(cedges) if {c1, c2} == {(0, 0), (0, 1)})
seenA = reach(V[('Z', eA)])
cellsA = {inv[i][1] for i in seenA if inv[i][0] in ('X', 'Y')}
eE = next(i for i, (c1, c2) in enumerate(cedges) if not occ.get(c1) and not occ.get(c2))
seenE = reach(V[('Z', eE)])
ok &= cellsA <= {(0, 0), (0, 1)} and seenE == {V[('Z', eE)]}
check('C4 linear coupling gate-cell iff the cell is occupied; a gate signal stays in its occupied cluster; a gate between empty cells stays alone', ok,
      'cells reached from the cluster gate: %s; from an empty gate: %d vertex' % (sorted(cellsA), len(seenE)))
m = 3 ** 9; ok = True
for j in (1, 2):
    pert = 3 ** j
    for qq in (0, (-pow(2, -1, m)) % m):
        Gm = (2 * (pow((qq + pert) % m, 4, m) - pow(qq, 4, m))) % m   # gate response to a gate shift z = 3^j
        val = 9 if Gm == 0 else next(k for k in range(10) if Gm % 3 ** (k + 1))
        ok &= (val >= 4 * j) if qq == 0 else (val == j)
check('C5 3-adic transmission: valuation j through an occupied cell, >= 4j through an empty one (mod 3^9)', ok)
occ1 = {(1, 1): 1}; b1 = np.zeros(n); b1[V[('X', (1, 1))]] = s; b1[V[('Y', (1, 1))]] = -s
ev = np.linalg.eigvals(jacobian(b1)); off = sorted({round(abs(x), 4) for x in ev if abs(abs(x) - 1) > 1e-6})
ok = len(off) > 0
check('C6 one occupied cell: linear spectrum has moduli off the unit circle', ok, 'moduli off 1: %s' % off)
print('ALL PASS' if all(res) else 'SOME FAIL')
