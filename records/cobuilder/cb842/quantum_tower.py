#!/usr/bin/env python3
"""CB-842 (R46): the quantum companions of all depths are nested invariant subspaces of one Weil representation.
Model the 3-adic line at resolution K by u in Z/N, N = 3^(2K), x = u/3^K (x in 3^-K Z3 / 3^K Z3). The finite Weil unitary U_N(M) of
M = A^2 = [[1,1],[1,2]] (kernel exp(2 pi i (a y^2 - 2 x y + d x^2)/(2 b N)), b = 1) satisfies Egorov's relation on C^N.
V_k = functions supported on 3^(K-k) Z/N and periodic under adding 3^(K+k): dimension 3^(2k). Claim (standard for the p-adic Weil
representation, since SL2(Z3) preserves the lattices 3^k Z3^2): U_N(M) preserves every V_k, and its restriction is the depth-k
companion U_(3^(2k))(M) (same spectrum up to a global phase). Checked for K = 2 (N = 81): V_0 (dim 1), V_1 (dim 9), V_2 = C^81.
Also: Koopman pullback (CB-840) contains no such subspace; quantization does. Q1-Q3."""
import numpy as np, sys, math, cmath, itertools
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
M = (1, 1, 1, 2)
def weil(N, M):
    a, b, c, d = M; inv2b = pow(2 * b, -1, N)
    U = np.array([[cmath.exp(2j * math.pi * (inv2b * (a * y * y - 2 * x * y + d * x * x) % N) / N) for y in range(N)] for x in range(N)]) / math.sqrt(N)
    return U
def egorov(N, M, U):
    w = cmath.exp(2j * math.pi / N); X = np.roll(np.eye(N), 1, axis=0); Z = np.diag([w ** j for j in range(N)])
    inv2 = pow(2, -1, N)
    def W(q, p): return (w ** ((-p * q * inv2) % N)) * np.linalg.matrix_power(Z, p % N) @ np.linalg.matrix_power(X, q % N)
    a, b, c, d = M; ok = True
    for (q, p) in [(1, 0), (0, 1)]:
        lhs = U @ W(q, p) @ U.conj().T
        found = any(np.allclose(lhs, W(*v)) for v in [((a * q + b * p) % N, (c * q + d * p) % N), ((a * q + c * p) % N, (b * q + d * p) % N), ((d * q - b * p) % N, (-c * q + a * p) % N), ((d * q - c * p) % N, (-b * q + a * p) % N)])
        ok &= found
    return ok
ok = True
for N in (9, 81):
    U = weil(N, M); ok &= np.allclose(U @ U.conj().T, np.eye(N)) and egorov(N, M, U)
check('Q1 the kernel gives a unitary satisfying Egorov\'s relation for M = A^2 (N = 9, 81)', ok)
K = 2; N = 3 ** (2 * K); U = weil(N, M)
def Vbasis(k):
    B = []
    step = 3 ** (K - k); per = 3 ** (K + k)
    for mm in range(3 ** (2 * k)):
        v = np.zeros(N, complex)
        for t in range(3 ** (K - k)):
            v[(step * (mm + 3 ** (2 * k) * t)) % N] = 1
        B.append(v / np.linalg.norm(v))
    return np.array(B).T
ok = True; specs = {}
for k in (0, 1, 2):
    B = Vbasis(k); P = B @ B.conj().T
    inv = np.allclose(U @ P, P @ U @ P)
    R = B.conj().T @ U @ B
    ok &= inv and np.allclose(R @ R.conj().T, np.eye(B.shape[1]))
    specs[k] = R
check('Q2 U_81(A^2) preserves V_0 (dim 1), V_1 (dim 9) and V_2 (dim 81); restrictions are unitary', ok, {k: specs[k].shape[0] for k in specs})
def same_up_to_phase(R1, R2):
    e1 = np.linalg.eigvals(R1); e2 = np.linalg.eigvals(R2)
    for x in e2:
        c = e1[0] / x
        if abs(abs(c) - 1) > 1e-8: continue
        if all(np.min(np.abs(e2 * c - y)) < 1e-6 for y in e1) and all(np.min(np.abs(e1 - y * c)) < 1e-6 for y in e2): return True
    return False
U9 = weil(9, M)
check('Q3 the restriction to V_1 has the spectrum of the depth-1 companion U_9(A^2) up to a global phase', same_up_to_phase(specs[1], U9))
# K = 3: N = 729, nested V_1 (9), V_2 (81) inside C^729
K = 3; N = 729; U = weil(N, M); ok = True; R = {}
for k in (1, 2):
    B = Vbasis(k); P = B @ B.conj().T; ok &= np.allclose(U @ P, P @ U @ P); R[k] = B.conj().T @ U @ B
ok &= same_up_to_phase(R[1], weil(9, M)) and same_up_to_phase(R[2], weil(81, M))
B1, B2 = Vbasis(1), Vbasis(2); nested = np.allclose(B2 @ B2.conj().T @ B1, B1)
check('Q4 at resolution N = 729: V_1 (dim 9) inside V_2 (dim 81) inside C^729, each invariant, restrictions = the depth-1 and depth-2 companions up to phase: the quantum tower is one nested Hilbert space', ok and nested)
Xs = np.roll(np.eye(N), 1, axis=0); B1 = Vbasis(1); P1 = B1 @ B1.conj().T
check('Q5 control: the finest translation (x -> x + 3^-K) does not preserve V_1, so the invariance in Q2-Q4 is a property of the symplectic Weil action', not np.allclose(Xs @ P1, P1 @ Xs @ P1))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
