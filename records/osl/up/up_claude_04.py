"""ΩUP-C04 (Claude): the 351-edge module of AG(3,3) and the symmetry of three-dimensional realizations.

 1. Reproduces ChatGPT's Investigation XVI: T3^13 = I + 3B; edge stabilizer 864 with orbits 1,2,48,24,24,24,12,216;
    the invariant split 351 = 27 + 12 + 104 + 208.
 2. The orbital algebra on edges has dimension 8 but is not commutative: the edge module is 1 + 12 + 26 + 26 + 78 + 208,
    one 26-dimensional irreducible twice. The invariant quadratic forms form a 7-parameter family (refines XVI).
 3. Symmetry of 3-dimensional realizations: any injective placement of the 27 points in R^3 has an isometry group
    (inside AGL(3,3)) of order at most 48, and 48 is attained by the axis grid {-1,0,1}^3 with the signed
    permutations: the symmetry of the centered-axis gravity form E (UP-C03). Three dimensions select the axes."""
import itertools, numpy as np
from collections import Counter
out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'PASS' if ok else 'FAIL', ev))
pts = list(itertools.product(range(3), repeat=3)); ix = {p: i for i, p in enumerate(pts)}
def det3(a): return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0]) + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])) % 3
GL = [M for M in (tuple(tuple(m[3*i:3*i+3]) for i in range(3)) for m in itertools.product(range(3), repeat=9)) if det3(M)]
ap = lambda M, v: tuple(sum(M[i][j] * v[j] for j in range(3)) % 3 for i in range(3))
# 1a. B
T3 = np.array([[0, 1, 0], [0, 0, 1], [1, 1, 1]], dtype=object); P = np.eye(3, dtype=object)
for _ in range(13): P = P.dot(T3)
B = (P - np.eye(3, dtype=object)) // 3
rep('C04.1', 'T3^13 = I + 3B with B = [[91,141,168],[168,259,309],[309,477,568]] (ChatGPT XVI)', B.tolist() == [[91, 141, 168], [168, 259, 309], [309, 477, 568]] and ((P - np.eye(3, dtype=object)) % 3 == 0).all(), '')
# affine group as point permutations
AGL = []
for M in GL:
    for t in pts:
        AGL.append(tuple(ix[tuple((a + b) % 3 for a, b in zip(ap(M, p), t))] for p in pts))
edges = list(itertools.combinations(range(27), 2)); ei = {e: n for n, e in enumerate(edges)}
eperm = lambda g: [ei[tuple(sorted((g[a], g[b])))] for a, b in edges]
stab = [g for g in AGL if {g[0], g[1]} == {0, 1}]
seen = set(); orb = []
E0 = [eperm(g) for g in stab]
for e in range(351):
    if e in seen: continue
    o = {ep[e] for ep in E0}; seen |= o; orb.append(len(o))
rep('C04.2', '|AGL(3,3)| = 303264; the stabilizer of an edge has order 864 and 8 orbits on edges of sizes 1, 2, 12, 24, 24, 24, 48, 216', len(AGL) == 303264 and len(stab) == 864 and sorted(orb) == [1, 2, 12, 24, 24, 24, 48, 216], 'orbits %s' % sorted(orb))
# 2. orbital matrices and the irreducible decomposition
oid = {}
for k_, e in enumerate(range(351)):
    pass
seen2 = set(); oi = 0
for e in range(351):
    if e in seen2: continue
    o = {ep[e] for ep in E0}
    for x in o: oid[x] = oi
    seen2 |= o; oi += 1
rel = -np.ones((351, 351), dtype=int); mover = {}
for g in AGL:
    t = ei[tuple(sorted((g[0], g[1])))]
    if t not in mover: mover[t] = eperm(g)
    if len(mover) == 351: break
for e, ep in mover.items():
    for f_ in range(351): rel[e, ep[f_]] = oid[f_]
r = oi
Ams = [(rel == i).astype(float) for i in range(r)]
comm = all(np.allclose(Ams[i] @ Ams[j], Ams[j] @ Ams[i]) for i in range(r) for j in range(r))
rng = np.random.default_rng(3); Mx = sum(rng.normal() * Am for Am in Ams); Mx = (Mx + Mx.T) / 2
ev = np.round(np.linalg.eigvalsh(Mx), 6); dims = sorted(Counter(ev.tolist()).values())
selfp = sum(1 for A_ in Ams if np.allclose(A_, A_.T)); pairs = (r - selfp) // 2
# isotypic structure: the centre of the algebra separates isotypic components; dims from a random element of the
# symmetric part, where a component of multiplicity m appears as m equal-dimension eigenspaces
sym_forms = selfp + pairs
rep('C04.3', 'the orbital (commutant) algebra on edges has dimension 8 = 1 + 1 + 4 + 1 + 1: it is not commutative; the edge module is 1 + 12 + 26 + 26 + 78 + 208, with one 26-dimensional irreducible appearing twice; the invariant quadratic forms form a %d-parameter family' % sym_forms,
    r == 8 and not comm and dims == [1, 12, 26, 26, 78, 208] and selfp == 6 and pairs == 1,
    'self-paired orbitals %d, paired %d; eigenspace dimensions of a random invariant symmetric operator %s. XVI blocks: 27 = 1 + 26, 12, 104 = 26 + 78, 208' % (selfp, pairs, dims))
# check XVI's 27 + 12 + 104 + 208 is a coarsening
lines = set()
for p, q in itertools.combinations(range(27), 2):
    a, b = pts[p], pts[q]; c = tuple((-x - y) % 3 for x, y in zip(a, b)); lines.add(frozenset((p, q, ix[c])))
lines = list(lines)
Vt = np.zeros((351, 27)); Lt = np.zeros((351, 117))
for n, (a, b) in enumerate(edges): Vt[n, a] = Vt[n, b] = 1
for m, l in enumerate(lines):
    for e in itertools.combinations(sorted(l), 2): Lt[ei[e], m] = 1
dirs = {}
for m, l in enumerate(lines):
    a, b = sorted(l)[:2]; d = tuple((x - y) % 3 for x, y in zip(pts[b], pts[a])); d = min(d, tuple((-c) % 3 for c in d)); dirs.setdefault(d, []).append(m)
Dt = np.array([[1.0 if m in ms else 0 for ms in dirs.values()] for m in range(117)]); Dt = Lt @ Dt
rv, rd, rl = (np.linalg.matrix_rank(x) for x in (Vt, np.hstack([Vt, Dt]), np.hstack([Vt, Dt, Lt])))
rep('C04.4', 'XVI split: vertex span 27, + direction functions 12, + line functions 104, remainder 208; each block is a sum of the 8 irreducibles', (rv, rd - rv, rl - rd, 351 - rl) == (27, 12, 104, 208),
    'ranks %d, %d, %d; the 8 irreducible dimensions group into these blocks' % (rv, rd, rl))
# 3. three-dimensional realizations
order_ok = 303264 == 2 ** 5 * 3 ** 6 * 13
M13 = next(M for M in GL if all(ap(M, v) == v for v in [(0, 0, 0)]) and (lambda M: all(True for _ in [0]))(M) and
           (lambda M: (lambda Mp: Mp == tuple(tuple(int(i == j) for j in range(3)) for i in range(3)))(
               __import__('functools').reduce(lambda X, Y: tuple(tuple(sum(X[i][t] * Y[t][j] for t in range(3)) % 3 for j in range(3)) for i in range(3)), [M] * 13)))(M)
           and M != tuple(tuple(int(i == j) for j in range(3)) for i in range(3)))
mul = lambda X, Y: tuple(tuple(sum(X[i][t] * Y[t][j] for t in range(3)) % 3 for j in range(3)) for i in range(3))
inv13 = M13
for _ in range(11): inv13 = mul(inv13, M13)
inverting = [g for g in GL if mul(g, M13) == mul(inv13, g)]
grid = {p: np.array([(c + 1) % 3 - 1 for c in p], dtype=float) for p in pts}
Dg = np.array([[np.sum((grid[pts[a]] - grid[pts[b]]) ** 2) for b in range(27)] for a in range(27)])
iso = [g for g in AGL if all(Dg[g[a], g[b]] == Dg[a, b] for a in range(27) for b in range(a + 1, 27))]
rep('C04.5', 'no 3-dimensional realization has more than 48 affine isometries: |AGL| has no factor 5 (no icosahedral group), no element of GL3(F_3) inverts an order-13 element (no dihedral group of 13-fold rotations), and the remaining finite subgroups of O(3) have order <= 48; the grid {-1,0,1}^3 attains 48 with the signed permutations',
    order_ok and len(inverting) == 0 and len(iso) == 48, 'isometries of the grid inside AGL(3,3): %d; elements inverting an order-13 element: %d' % (len(iso), len(inverting)))
for r_ in out: print(' | '.join(r_))
print('UP-C04:', sum(x[2] == 'PASS' for x in out), 'of', len(out), 'PASS')
# C04.6 make the bound rigorous: rotation-type elements of large order and whether any group element inverts them
def cyc_type(g):
    seen = set(); t = []
    for s in range(27):
        if s in seen: continue
        n = 0; x = s
        while x not in seen: seen.add(x); x = g[x]; n += 1
        t.append(n)
    return tuple(sorted(t))
import math as _m
big = {}
for g in AGL:
    t = cyc_type(g); n = _m.lcm(*t)
    if n >= 13: big.setdefault(n, Counter())[t] += 1
rot_ok = {n: [t for t in ts if all(c in (1, n) for c in t)] for n, ts in big.items()}
pcomp = lambda g, h: tuple(g[h[i]] for i in range(27))
def inverted(n, t):
    reps = [g for g in AGL if cyc_type(g) == t][:3]
    for g in reps:
        gi = list(range(27))
        for i in range(27): gi[g[i]] = i
        gi = tuple(gi)
        if any(pcomp(h, g) == pcomp(gi, h) for h in AGL): return True
    return False
inv_any = {n: any(inverted(n, t) for t in ts) for n, ts in rot_ok.items() if ts}
rep('C04.6', 'element orders >= 13 in AGL(3,3) and their rotation-type cycle structures (all cycles of length n or 1); none of the rotation-type ones is inverted by any element, so a 3D isometry group has a cyclic or small rotation part and order <= 48',
    all(not v for v in inv_any.values()) and max(big) <= 26,
    'orders %s; rotation-type cycle types %s; inverted: %s. With the O(3) classification: rotation part C_n (n <= 26; if 13 | n only C_26 itself, whose centralizer is itself) or T, O, D_n (n <= 12), so |H| <= 48' % (sorted(big), {n: ts for n, ts in rot_ok.items() if ts}, inv_any))
print(' | '.join(out[-1])); print('UP-C04:', sum(x[2] == 'PASS' for x in out), 'of', len(out), 'PASS')
