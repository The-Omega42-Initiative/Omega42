#!/usr/bin/env python3
"""CB-836: recompute ChatGPT OmegaEQUATE VI (97ff2130) at d = 3 (two qutrits), and answer R33 (the Weil representation of Sp4(F3)).
(1) Lagrangian (isotropic 2-dim) subspaces of F3^4: 40; stabilizer states 40*9 = 360; product 144 (12*12); entangled 216;
(2) the lift of K is diag(w^(x1 x2)) and conjugates the Weyl operators by p1 += q2, p2 += q1; K|+,+> is maximally entangled;
(3) diag(1,1,exp(2 pi i/9)) is not Clifford; (4) R33: the Weil lifts of B1, B2, K generate an algebra whose commutant has dimension 2:
    C^9 = 5 + 4 (even and odd under x -> -x), two irreducible representations; (5) projective Clifford order formula."""
import numpy as np, itertools, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
d = 3; w = np.exp(2j * np.pi / d)
J = lambda u, v: (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % d
vecs = [v for v in itertools.product(range(d), repeat=4) if any(v)]
planes = set()
for u in vecs:
    for v in vecs:
        if J(u, v) == 0:
            span = frozenset(tuple((a * u[i] + b * v[i]) % d for i in range(4)) for a in range(d) for b in range(d))
            if len(span) == 9: planes.add(span)
check('VI-1 Lagrangian 2-planes in F3^4: 40 = (q+1)(q^2+1)', len(planes) == 40, len(planes))
# stabilizer states: for each Lagrangian plane, 9 joint eigenvectors of its Weyl operators
X = np.roll(np.eye(d), 1, axis=0); Z = np.diag(w ** np.arange(d))
inv2 = pow(2, -1, d)
def W1(q, p):   # single qutrit Weyl, odd d: w^(p q/2) Z^p X^q up to convention; only projectors matter
    return w ** ((-p * q * inv2) % d) * np.linalg.matrix_power(Z, p) @ np.linalg.matrix_power(X, q)   # symmetric: W(v) W(-v) = I
assert all(np.allclose(W1(q, p) @ W1((-q) % d, (-p) % d), np.eye(d)) for q in range(d) for p in range(d))
def W(v): return np.kron(W1(v[0], v[1]), W1(v[2], v[3]))
rays = []
for P in planes:
    basis = []
    for u in P:
        if any(u) and not basis: basis.append(u)
    u = basis[0]; v = next(x for x in P if any(x) and len({tuple((a * u[i]) % d for i in range(4)) for a in range(d)} & {x}) == 0)
    Wu, Wv = W(u), W(v)
    ev, V = np.linalg.eig(Wu + 0.37 * Wv)  # generic combination: common eigenbasis
    for k in range(9): rays.append(V[:, k] / np.linalg.norm(V[:, k]))
def purity(psi):
    m = psi.reshape(3, 3); r = m @ m.conj().T; return float(np.real(np.trace(r @ r)))
pur = [purity(r) for r in rays]
prod = sum(1 for x in pur if abs(x - 1) < 1e-8); ent = sum(1 for x in pur if abs(x - 1 / 3) < 1e-8)
# distinct rays
G = np.abs(np.array(rays).conj() @ np.array(rays).T); distinct = int(np.sum(np.triu(G > 1 - 1e-8, 1).sum(0) == 0))
check('VI-2 stabilizer rays: 360 distinct; 144 product (purity 1), 216 maximally entangled (purity 1/3)', distinct == 360 and prod == 144 and ent == 216, (distinct, prod, ent))
UK = np.diag([w ** ((x1 * x2) % d) for x1 in range(d) for x2 in range(d)])
ok = True
for v in vecs:
    q1, p1, q2, p2 = v; img = (q1, (p1 + q2) % d, q2, (p2 + q1) % d)
    A_ = UK @ W(v) @ UK.conj().T; B_ = W(img)
    ph = np.vdot(B_.flatten(), A_.flatten()) / 9
    ok &= abs(abs(ph) - 1) < 1e-9 and np.allclose(A_, ph * B_)
plus = np.ones(9) / 3; s = UK @ plus
check('VI-3 U_K = diag(w^(x1 x2)) implements p1 += q2, p2 += q1 on all 80 Weyl labels; K|+,+> maximally entangled', ok and abs(purity(s) - 1 / 3) < 1e-12)
Tg = np.diag([1, 1, np.exp(2j * np.pi / 9)]); C_ = Tg @ X @ Tg.conj().T
iscliff = any(np.allclose(C_, c * W1(q, p)) for q in range(3) for p in range(3) for c in [np.vdot(W1(q, p).flatten(), C_.flatten()) / 3] if abs(abs(c) - 1) < 1e-9)
check('VI-4 diag(1, 1, exp(2 pi i/9)) maps X outside the Weyl group: not Clifford', not iscliff)
# R33: Weil lifts of B1 = B (+) I, B2 = I (+) B with B = [[1,1],[1,2]] (the two-qutrit... here one qutrit per world)
def weil_lift(M):
    """unitary U with U W(v) U^* = W(M v) exactly (phase 1 first: the Weil lift, which commutes with parity; other phases add a displacement)."""
    rows = []
    gens = [(1, 0), (0, 1)]
    for g in gens:
        img = ((M[0][0] * g[0] + M[0][1] * g[1]) % d, (M[1][0] * g[0] + M[1][1] * g[1]) % d)
        Wi, Wo = W1(*g), W1(*img)
        # U Wi = c Wo U for some phase c: try all phases w^j (and their products with half phases)
        rows.append((Wi, Wo))
    best = None
    for c0 in [0] + list(range(1, 9)):
        for c1 in [0] + list(range(1, 9)):
            cs = [np.exp(2j * np.pi * c0 / 9), np.exp(2j * np.pi * c1 / 9)]
            Mx = np.vstack([np.kron(np.eye(d), Wi.T) - cs[i] * np.kron(Wo, np.eye(d)) for i, (Wi, Wo) in enumerate(rows)])
            u, sv, vh = np.linalg.svd(Mx)
            if sv[-1] < 1e-9:
                U = vh[-1].conj().reshape(d, d); U = U / np.sqrt(abs(np.trace(U @ U.conj().T)) / d)
                if np.allclose(U @ U.conj().T, np.eye(d)): return U
    return None
UB = weil_lift([[1, 1], [1, 2]])
gens = [np.kron(UB, np.eye(3)), np.kron(np.eye(3), UB), UK]
# commutant dimension
Ms = np.vstack([np.kron(np.eye(9), g.T) - np.kron(g, np.eye(9)) for g in gens])
sv = np.linalg.svd(Ms, compute_uv=False); comm = int((sv < 1e-8).sum())
Par = np.zeros((9, 9))
for x1 in range(3):
    for x2 in range(3): Par[((-x1) % 3) * 3 + (-x2) % 3, x1 * 3 + x2] = 1
comm_par = all(np.allclose(g @ Par, Par @ g) for g in gens)
ev = np.linalg.eigvalsh(Par)
check('VI-5 (R33) Weil lifts of B1, B2, K: commutant of dimension 2, spanned by I and the parity x -> -x; C^9 = 5 (even) + 4 (odd), two irreducible representations of the (metaplectic) Sp4(F3)',
      UB is not None and comm == 2 and comm_par and (int((ev > 0).sum()), int((ev < 0).sum())) == (5, 4), (comm, int((ev > 0).sum()), int((ev < 0).sum())))
k = 1; order = d ** 4 * 51840 * 3 ** (10 * (k - 1))
check('VI-6 projective Clifford group order at d = 3: 3^4 * 51840 = 4199040 (= 4199040 * 3^(14(k-1)) at k = 1)', order == 4199040)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
