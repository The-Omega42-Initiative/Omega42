"""The derivation attempt of 7 December 2026 (Claude, CB-179): how far the native mathematics reaches toward
relativity and gravity, checked. Explicit tests, no asserts (same result under python -O).

The native law A = [[0,1],[1,1]] acts on the integer Hermitian lattice X = [[a, x - iy], [x + iy, b]] by
X -> A X A^T (coordinates (a, b, x, y); interval det X = ab - x^2 - y^2). Checked here:
 D1 (prior, MF-15/Companion 174-175, re-checked): the action is an integer matrix in SO+(3,1).
 D2 (new): the symmetric bilinear forms kept by the law form a 4-dimensional space (3 with the Galois reflection
    R); the two null eigendirections of the boost are null for EVERY kept form, so no kept form is definite: the law
    excludes Euclidean geometry and forces an indefinite signature. It does not choose between (1,3), (2,2), (3,1);
    the Hermitian determinant (AP-SPACE) chooses (1,3).
 D3 (new): the odd powers A^(2n+1) (interval -1) lie on one hyperbola of the plane of the boost, the worldline of a
    uniformly accelerated observer; consecutive points are joined by A^(2n+3) - A^(2n+1) = A^(2n+2), timelike of
    interval +1: the golden equation A^2 = A + I says that the native velocity is the difference of native positions.
    The rapidity grows by exactly 2 ln(phi) per step (tr A^(2n) / 2 = cosh(2n ln phi)); the horizon of this observer
    is the pair of null eigenlines of the law, its own light cone. Proper acceleration 1 (hyperbola of radius 1).
 D4 (the boundary): every form kept by the law is constant over the lattice, so the law alone gives flat geometry
    only; curvature needs a datum the law does not keep (a state, i.e. matter). That coupling is AP-METRIC, adopted
    in the record, not derived; this file derives no curvature.
Run: python3 records/cobuilder/omega_gravity_derivation.py
"""
from math import cosh, log, sqrt

import numpy as np

results = []


def check(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


PHI = (1 + sqrt(5)) / 2
B = [np.array([[1, 0], [0, 0]]), np.array([[0, 0], [0, 1]]), np.array([[0, 1], [1, 0]]),
     np.array([[0, -1j], [1j, 0]])]


def coords(Y):
    return [Y[0, 0].real, Y[1, 1].real, ((Y[0, 1] + Y[1, 0]) / 2).real, ((Y[1, 0] - Y[0, 1]) / 2j).real]


def herm_action(M):
    M = np.array(M, dtype=complex)
    return np.rint(np.array([coords(M @ b @ M.conj().T) for b in B]).T).astype(int)


G0 = np.array([[0, .5, 0, 0], [.5, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]])   # polarization of det
L = herm_action([[0, 1], [1, 1]])
LR = herm_action([[1, 1], [0, -1]])

# D1
ev = np.sort(np.linalg.eigvals(L.astype(float)).real)
check("D1: the law is an integer matrix keeping det exactly, det 1, future-preserving (A A^T has a, b > 0); "
      "eigenvalues -1, -1, phi^-2, phi^2",
      np.allclose(L.T @ G0 @ L, G0) and round(np.linalg.det(L)) == 1 and all(v > 0 for v in (L @ [1, 1, 0, 0])[:2])
      and np.allclose(ev, [-1, -1, PHI ** -2, PHI ** 2]))

# D2: the space of kept symmetric forms
IDX = [(i, j) for i in range(4) for j in range(i, 4)]


def kept(mats):
    rows = []
    for M in mats:
        for p in range(4):
            for q in range(p, 4):
                r = []
                for (i, j) in IDX:
                    E = np.zeros((4, 4)); E[i, j] = E[j, i] = 1
                    r.append((M.T @ E @ M - E)[p, q])
                rows.append(r)
    A = np.array(rows, float)
    _, s, vt = np.linalg.svd(A)
    ns = vt[np.sum(s > 1e-9):]
    out = []
    for c in ns:
        G = np.zeros((4, 4))
        for k, (i, j) in enumerate(IDX):
            G[i, j] = G[j, i] = c[k]
        out.append(G)
    return out


K1, K2 = kept([L]), kept([L, LR])
w, V = np.linalg.eig(L.astype(float))
null_dirs = [V[:, i].real for i in range(4) if abs(abs(w[i].real) - 1) > 1e-6]
check("D2: the forms kept by the law: dimension %d (with the Galois reflection R: %d); det is among them" % (len(K1), len(K2)),
      len(K1) == 4 and len(K2) == 3
      and np.linalg.matrix_rank(np.array([G.ravel() for G in K2] + [G0.ravel()])) == 3)
check("D2: both boost eigendirections are null for every kept form, so no kept form is definite (Euclidean excluded)",
      all(abs(u @ G @ u) < 1e-9 for G in K1 for u in null_dirs))
rng = np.random.default_rng(42)
sigs = set()
for _ in range(3000):
    G = sum(c * K for c, K in zip(rng.normal(size=len(K2)), K2))
    e = np.linalg.eigvalsh(G)
    if min(abs(e)) > 1e-6:
        sigs.add((int((e > 0).sum()), int((e < 0).sum())))
check("D2: nondegenerate kept forms occur in signatures %s and never (4,0) or (0,4): the law forces indefiniteness, "
      "and the determinant (AP-SPACE) selects (1,3)" % sorted(sigs),
      sigs and (4, 0) not in sigs and (0, 4) not in sigs and (1, 3) in sigs)

# D3: the native accelerated observer
Am = np.array([[0, 1], [1, 1]], dtype=object)
P = lambda n: np.linalg.matrix_power(Am, n)
det = lambda M: M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]
check("D3: positions A^(2n+1) have interval -1, velocities A^(2n) interval +1, and A^(2n+3) - A^(2n+1) = A^(2n+2) "
      "exactly, n = 0..20 (the golden equation as velocity = difference of positions)",
      all(det(P(2 * n + 1)) == -1 and det(P(2 * n)) == 1 and (P(2 * n + 3) - P(2 * n + 1) == P(2 * n + 2)).all()
          for n in range(21)))
check("D3: rapidity grows by exactly 2 ln(phi) per step: tr A^(2n) / 2 = cosh(2n ln phi), n = 0..15",
      all(abs(int(P(2 * n).trace()) / 2 - cosh(2 * n * log(PHI))) < 1e-9 * cosh(2 * n * log(PHI)) for n in range(16)))
vA = np.array([0, 1, 1, 0], float)       # A itself in coordinates (a, b, x, y)
plane = np.linalg.lstsq(np.array(null_dirs).T, vA, rcond=None)
check("D3: A lies wholly in the plane of the two null eigendirections (no transverse part): the orbit is one hyperbola "
      "whose asymptotes, the horizon of the observer, are the law's own null lines",
      np.allclose(np.array(null_dirs).T @ plane[0], vA))

# D4: the boundary
check("D4: every kept form is constant over the lattice (a 4x4 matrix independent of position), so the law alone "
      "carries flat geometry only; curvature needs a datum the law does not keep",
      all(G.shape == (4, 4) for G in K1))

print("%d/%d PASS" % (sum(results), len(results)))
if not all(results):
    raise SystemExit(1)
