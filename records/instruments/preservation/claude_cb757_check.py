#!/usr/bin/env python3
"""CB-757: independent replay of ChatGPT's reciprocal quantum matter-geometry bridge
(records/cobuilder/2026-12-19_chatgpt_reciprocal_quantum_bridge.md). Written from the record's statements, not from
reciprocal_quantum_bridge.py. NumPy. Run: python3 claude_cb757_check.py

Model (as stated): relative coordinate on a ring of L sites, p = 0.
  H0 = 1.5 K(T) + 0.5 K(PT), K(U) = 2I - U - U^T, T the shift, P = T^(L/2) the antipode
  D  = diag(delta_0 - delta_(L/2))
  H  = H0 (x) I + I (x) diag(0, 2) + D (x) (4I + lambda X)       (matter (x) a two-level geometry)
"""
import sys
import numpy as np

res = []


def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))


X = np.array([[0., 1.], [1., 0.]]); Y = np.array([[0., -1j], [1j, 0.]]); Z = np.diag([1., -1.]); I2 = np.eye(2)


def model(L, lam):
    T = np.zeros((L, L))
    for j in range(L):
        T[(j + 1) % L, j] = 1.0                    # the shift, written independently of np.roll
    P = np.linalg.matrix_power(T, L // 2)
    K = lambda U: 2 * np.eye(L) - U - U.T
    H0 = 1.5 * K(T) + 0.5 * K(P @ T)
    D = np.zeros((L, L)); D[0, 0] = 1.0; D[L // 2, L // 2] = -1.0
    H = np.kron(H0, I2) + np.kron(np.eye(L), np.diag([0., 2.])) + np.kron(D, 4 * I2 + lam * X)
    return H0, D, H


def ground(L, lam):
    H0, D, H = model(L, lam)
    e, v = np.linalg.eigh(H)
    psi = v[:, 0].reshape(L, 2)                  # index = site * 2 + geometry level
    rho = psi.T @ psi.conj()                     # reduced state of the geometry level
    w = np.clip(np.linalg.eigvalsh(rho), 0, 1)
    S = -sum(x * np.log2(x) for x in w if x > 1e-15)
    return e[0], rho[1, 1].real, S, np.linalg.norm(H @ v[:, 0] - e[0] * v[:, 0]), H


claimed = {0: (-1.204614058, 0.0, 0.0), 0.5: (-1.276810983, 0.031365314, 0.015758583),
           1: (-1.475267153, 0.101231850, 0.033417701), 2: (-2.108897172, 0.232788919, 0.035318819)}
got216 = {}
for lam in (0, 0.5, 1, 2):
    E, pop, S, r, H = ground(216, lam)
    got216[lam] = (E, pop, S)
    c = claimed[lam]
    check('L=216, lambda=%s: E, excited population, entropy agree to 1e-8; residual < 1e-12' % lam,
          abs(E - c[0]) < 1e-8 and abs(pop - c[1]) < 1e-8 and abs(S - c[2]) < 1e-8 and r < 1e-12,
          'E %.9f pop %.9f S %.9f res %.1e' % (E, pop, S, r))
    check('L=216, lambda=%s: H is Hermitian' % lam, np.allclose(H, H.conj().T))
ok72 = all(abs(ground(72, lam)[0] - got216[lam][0]) < 5e-10 for lam in (0, 0.5, 1, 2))
check('L=72 agrees with L=216 in the displayed digits (bound state)', ok72)
check('the ground energy falls strictly as |lambda| grows (0, 0.5, 1, 2)',
      all(got216[a][0] > got216[b][0] for a, b in ((0, .5), (.5, 1), (1, 2))))

# d<Z>/dt = 2 lambda <D (x) Y>  (hbar = 1): i<[H, I (x) Z]> on random states
rng = np.random.default_rng(757); L = 24
for lam in (0.5, 2.0):
    H0, D, H = model(L, lam)
    ok = True
    for _ in range(5):
        s = rng.normal(size=2 * L) + 1j * rng.normal(size=2 * L); s /= np.linalg.norm(s)
        Zf = np.kron(np.eye(L), Z)
        lhs = (1j * s.conj() @ (H @ Zf - Zf @ H) @ s)
        rhs = 2 * lam * (s.conj() @ np.kron(D, Y) @ s)
        ok &= abs(lhs - rhs) < 1e-10
    check('d<Z>/dt = 2 lambda <D (x) Y> on random states, lambda=%s' % lam, ok)

# unitary evolution: the norm and <H> are conserved
H0, D, H = model(24, 1.0)
e, V = np.linalg.eigh(H)
s0 = rng.normal(size=48) + 1j * rng.normal(size=48); s0 /= np.linalg.norm(s0)
st = V @ (np.exp(-1j * e * 3.7) * (V.conj().T @ s0))
check('unitary evolution conserves the norm and the energy', abs(np.linalg.norm(st) - 1) < 1e-12 and abs((st.conj() @ H @ st) - (s0.conj() @ H @ s0)) < 1e-10)

# free threshold 0: H0 >= 0 with minimum 0 (constant vector), so the matter continuum starts at 0
H0, D, H = model(216, 0)
check('H0 is positive semidefinite with minimum 0 (free threshold 0)', abs(np.linalg.eigvalsh(H0)[0]) < 1e-10)

# the strict-lowering argument: lambda = 0 ground state is psi (x) |0>, and D psi != 0
e, v = np.linalg.eigh(model(216, 0)[2]); g = v[:, 0].reshape(216, 2)
psi = g[:, 0]
check('lambda=0 ground state is psi (x) |0> (no weight on the excited level)', np.linalg.norm(g[:, 1]) < 1e-12)
check('D psi != 0, so psi (x) |0> is not an eigenvector once lambda != 0 (strict lowering)',
      np.linalg.norm(model(216, 0)[1] @ psi) > 1e-3, '|D psi| = %.4f' % np.linalg.norm(model(216, 0)[1] @ psi))
# second-order perturbation reproduces the small-lambda shift
lam = 0.05; E2 = ground(216, lam)[0] - got216[0][0]
H0, D, H00 = model(216, 0)
Ee, Ve = np.linalg.eigh(H0 + 4 * D)           # the excited sector carries +2
vec = D @ psi
pt2 = -sum(abs(Ve[:, k] @ vec) ** 2 / (Ee[k] + 2 - got216[0][0]) for k in range(216)) * lam ** 2
check('second-order perturbation theory matches the computed shift at lambda = 0.05 to 1%',
      abs(E2 - pt2) < 0.01 * abs(pt2), 'computed %.3e, second order %.3e' % (E2, pt2))
# CB-757 contribution: the geometry level stays almost pure; its correlation with matter is non-monotone in lambda
lams = np.linspace(0.25, 12, 48); S = []; pur = []
for lam in lams:
    H0, D, H = model(216, lam); e, v = np.linalg.eigh(H); g = v[:, 0].reshape(216, 2); rho = g.T @ g.conj()
    w = np.clip(np.linalg.eigvalsh(rho), 0, 1); S.append(-sum(x * np.log2(x) for x in w if x > 1e-15)); pur.append(np.trace(rho @ rho).real)
k = int(np.argmax(S))
check('the geometry level is more than 99% pure for every lambda in [0.25, 12]: its excitation is coherent, not entanglement',
      min(pur) > 0.99, 'minimum purity %.5f' % min(pur))
check('the matter-geometry entropy is non-monotone: it peaks at an intermediate lambda and falls on both sides',
      0 < k < len(lams) - 1 and S[0] < S[k] > S[-1], 'peak %.4f bits near lambda %.2f; %.4f at 0.25, %.4f at 12' % (S[k], lams[k], S[0], S[-1]))

print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
