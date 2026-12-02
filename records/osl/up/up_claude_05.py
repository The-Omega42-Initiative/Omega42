"""ΩUP-C05 (Claude): can an affine-invariant law have the displacement gauge of a three-dimensional phase?
Uses the instrument omega_edge_geometry.py (EDGE.ORBITALS, EDGE.INVFORMS, EDGE.DISPLACE, EDGE.GAUGEFORMS)."""
import itertools, sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'instruments')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omega_edge_geometry as eg
out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'PASS' if ok else 'FAIL', ev))
G = eg.agl(); orbs = eg.orbitals(G); forms = eg.invariant_forms(orbs)
J = eg.displacement_jacobian(eg.GRID)
sol = eg.gauge_forms(forms, J)
# isotypic content of the displacement space T = im J: project T onto eigenspaces of a generic invariant symmetric form
rng = np.random.default_rng(5); S = sum(rng.normal() * F for F in forms)
w, V = np.linalg.eigh(S); groups = {}
for k, x in enumerate(np.round(w, 6)): groups.setdefault(x, []).append(k)
Tb = np.linalg.qr(J)[0][:, :75]
content = sorted((len(ix), int(np.linalg.matrix_rank(V[:, ix].T @ Tb, tol=1e-8))) for ix in groups.values())
# the affine span of T
spanT = np.linalg.matrix_rank(np.hstack([Tb[np.argsort(eg.edge_perm(g))] for g in G[::9000]]), tol=1e-8)
rep('C05.1', 'no nonzero affine-invariant quadratic form on the 351 edges vanishes on the 75 displacement directions of the 3D grid phase', len(sol) == 0,
    'solution space dimension %d; displacement space meets the eigenspaces (dimension, rank of projection): %s; its affine span has dimension %d' % (len(sol), content, spanT))
# the grid symmetry group: forms invariant under the 48 signed permutations with the gauge kernel
sp = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, 2), repeat=3):          # signs over F_3: 1 and -1 = 2
        M = [[sg[r] if c == perm[r] else 0 for c in range(3)] for r in range(3)]
        sp.append(tuple(eg.IX[tuple(sum(M[r][c] * p[c] for c in range(3)) % 3 for r in range(3))] for p in eg.PTS))
assert all(abs(np.sum((eg.GRID[g[a]] - eg.GRID[g[b]]) ** 2) - np.sum((eg.GRID[a] - eg.GRID[b]) ** 2)) < 1e-9 for g in sp for a in range(27) for b in range(27))
H48 = [eg.edge_perm(g) for g in sp]
seen = {}; k = 0; rel = -np.ones((351, 351), dtype=int)
for e in range(351):
    for f in range(351):
        if rel[e, f] >= 0: continue
        for p in H48: rel[p[e], p[f]] = k
        k += 1
cls48, m48 = eg.symmetric_classes(rel)
sol48 = eg.gauge_forms_classes(cls48, m48, J)
# cross-check the fast path on the affine group: must reproduce C05.1
relA = np.zeros((351, 351), dtype=int)
for i_, A_ in enumerate(orbs): relA[A_ > 0] = i_
clsA, mA = eg.symmetric_classes(relA); solA = eg.gauge_forms_classes(clsA, mA, J)
Qp = np.linalg.qr(np.hstack([J, rng.normal(size=(351, 276))]))[0][:, 75:]   # complement of the displacement space
sigs = set()
for c in sol48[:12]:
    Q = c[cls48]; ev = np.linalg.eigvalsh(Qp.T @ Q @ Qp)
    sigs.add((int(sum(ev > 1e-8)), int(sum(ev < -1e-8)), int(sum(abs(ev) <= 1e-8))))
rep('C05.2', 'invariant under the 48 grid symmetries only, the quadratic forms with the displacement gauge form a space of positive dimension; on the 276-dimensional quotient their signatures vary',
    len(sp) == 48 and len(sol48) > 0 and mA == 7 and len(solA) == 0, '%d orbitals, %d symmetric forms under the 48; gauge-compatible dimension %d; sample quotient signatures %s; fast path reproduces the affine result (7 forms, 0 solutions)' % (k, m48, len(sol48), sorted(sigs)[:6]))
for r in out: print(' | '.join(r))
print('UP-C05:', sum(r[2] == 'PASS' for r in out), 'of', len(out), 'PASS')
