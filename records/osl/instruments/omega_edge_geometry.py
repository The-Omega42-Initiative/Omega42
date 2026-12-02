"""Omega42 instrument: EDGE GEOMETRY of AG(3,3) (Claude, 2 December 2026; created on the fly per the Originator's
directive that proposed instruments are built when proposed).

Proposed OmegaSL operations it implements:
  EDGE.ORBITALS        the AGL(3,3) orbitals on the 351 edges (8; one non-self-paired couple)
  EDGE.INVFORMS        a basis of the affine-invariant quadratic forms on edge space (7)
  EDGE.GRAM            centered Gram matrix G_D = -1/2 H D H of a squared-distance matrix, its rank and signature
  EDGE.DISPLACE        the displacement Jacobian J: u in R^(3*27) -> delta d_ij = 2 (x_i - x_j).(u_i - u_j)
  EDGE.GAUGEFORMS      the forms in a given span whose kernel contains the displacement directions of a configuration
Usage: python3 omega_edge_geometry.py --selftest     (NumPy only)"""
import itertools, sys, numpy as np

PTS = list(itertools.product(range(3), repeat=3)); IX = {p: i for i, p in enumerate(PTS)}
EDGES = list(itertools.combinations(range(27), 2)); EI = {e: n for n, e in enumerate(EDGES)}

def _det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0]) + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])) % 3

def agl():
    """AGL(3,3) as permutations of the 27 points (303,264 elements)."""
    GL = [M for M in (tuple(tuple(m[3*i:3*i+3]) for i in range(3)) for m in itertools.product(range(3), repeat=9)) if _det3(M)]
    out = []
    for M in GL:
        lin = [tuple(sum(M[i][j] * p[j] for j in range(3)) % 3 for i in range(3)) for p in PTS]
        for t in PTS:
            out.append(tuple(IX[tuple((a + b) % 3 for a, b in zip(v, t))] for v in lin))
    return out

def edge_perm(g): return [EI[tuple(sorted((g[a], g[b])))] for a, b in EDGES]

def orbitals(G=None):
    """EDGE.ORBITALS: list of 351x351 0/1 matrices, one per orbital of G on ordered edge pairs."""
    G = G or agl()
    stab = [edge_perm(g) for g in G if {g[0], g[1]} == {0, 1}]
    oid = {}; k = 0
    for e in range(351):
        if e in oid: continue
        for x in {ep[e] for ep in stab}: oid[x] = k
        k += 1
    rel = -np.ones((351, 351), dtype=int); mover = {}
    for g in G:
        t = EI[tuple(sorted((g[0], g[1])))]
        if t not in mover:
            mover[t] = edge_perm(g)
            if len(mover) == 351: break
    for e, ep in mover.items():
        for f in range(351): rel[e, ep[f]] = oid[f]
    return [(rel == i).astype(float) for i in range(k)]

def invariant_forms(orbs):
    """EDGE.INVFORMS: symmetric basis of the invariant quadratic forms (self-paired orbitals, plus A + A^T per pair)."""
    S, used = [], set()
    for i, A in enumerate(orbs):
        if i in used: continue
        if np.allclose(A, A.T): S.append(A); used.add(i)
        else:
            j = next(j for j, B in enumerate(orbs) if np.allclose(B, A.T)); S.append(A + orbs[j]); used |= {i, j}
    return S

def gram(D):
    """EDGE.GRAM: centered Gram matrix, rank and signature of a squared-distance matrix."""
    n = len(D); H = np.eye(n) - np.ones((n, n)) / n; G = -0.5 * H @ D @ H
    ev = np.linalg.eigvalsh(G); tol = 1e-9 * max(1, abs(ev).max())
    return G, int(sum(abs(ev) > tol)), (int(sum(ev > tol)), int(sum(ev < -tol)))

def displacement_jacobian(X):
    """EDGE.DISPLACE: Jacobian of squared edge lengths with respect to the 81 point coordinates."""
    J = np.zeros((351, 81))
    for n, (a, b) in enumerate(EDGES):
        d = X[a] - X[b]; J[n, 3*a:3*a+3] = 2 * d; J[n, 3*b:3*b+3] = -2 * d
    return J

def gauge_forms(forms, J):
    """EDGE.GAUGEFORMS: coefficient vectors c with (sum c_k S_k) J = 0, as an orthonormal basis of the solution space."""
    M = np.array([(S @ J).ravel() for S in forms]).T
    _, s, Vt = np.linalg.svd(M, full_matrices=False)   # M is tall (351*81 rows, few columns)
    r = int(sum(s > 1e-9 * max(1, s.max()))); return Vt[r:]

GRID = np.array([[(c + 1) % 3 - 1 for c in p] for p in PTS], dtype=float)

def selftest():
    res = []
    G = agl(); res.append(('AGL order 303264', len(G) == 303264))
    orbs = orbitals(G); forms = invariant_forms(orbs)
    res.append(('8 orbitals, 7 invariant symmetric forms', len(orbs) == 8 and len(forms) == 7))
    res.append(('forms commute with every edge permutation of a sample of group elements',
                all(np.allclose(F[np.ix_(p, p)], F) for g in G[::40000] for p in [edge_perm(g)] for F in forms)))
    D = np.array([[np.sum((GRID[a] - GRID[b]) ** 2) for b in range(27)] for a in range(27)])
    _, rk, sg = gram(D); res.append(('grid Gram rank 3, signature (3,0)', rk == 3 and sg == (3, 0)))
    Du = np.where(np.eye(27) > 0, 0, 1.0); _, rk2, _ = gram(Du); res.append(('equidistant (affine-invariant) metric has Gram rank 26', rk2 == 26))
    J = displacement_jacobian(GRID); res.append(('grid displacement rank 75 = 81 - 6', np.linalg.matrix_rank(J) == 75))
    neg = gauge_forms([np.eye(351)], J); res.append(('negative control: the identity form has no gauge kernel', len(neg) == 0))
    return res

if __name__ == '__main__' and '--selftest' in sys.argv:
    r = selftest()
    for n, ok in r: print(('PASS ' if ok else 'FAIL ') + n)
    print('EDGE GEOMETRY SELFTEST:', 'PASS' if all(ok for _, ok in r) else 'FAIL')

def symmetric_classes(rel):
    """Merge each orbital with its transpose: returns cls (351x351 ints), the index of the symmetric invariant form."""
    k = rel.max() + 1; tmap = np.zeros(k, dtype=int)
    tmap[rel.ravel()] = rel.T.ravel()
    rep_ = np.minimum(np.arange(k), tmap); uniq, cls = np.unique(rep_[rel], return_inverse=True)
    return cls.reshape(rel.shape), len(uniq)

def gauge_forms_classes(cls, m, J):
    """EDGE.GAUGEFORMS without dense form matrices: Q = q[cls], condition Q J = 0, returns a basis of q (rows)."""
    n, k = J.shape; M = np.zeros((n * k, m))
    for e in range(n):
        blk = np.zeros((m, k)); np.add.at(blk, cls[e], J); M[e * k:(e + 1) * k] = blk.T
    _, s, Vt = np.linalg.svd(M, full_matrices=False); r = int(sum(s > 1e-9 * max(1, s.max())))
    return Vt[r:]
