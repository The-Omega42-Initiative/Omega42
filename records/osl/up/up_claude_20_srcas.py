#!/usr/bin/env python3
"""up_claude_20_srcas.py -- executable checks for the unification SR-CAS (CB-094).

Checks the claims in the ChatGPT and Qwen unification records that can be computed:
  S1  ChatGPT: the coupled functional S = a*sum_f(81 - Re tr rho(H_f)) + b*sum_e |psi_y - rho(U_xy) psi_x|^2
      is invariant under local frame changes (psi_x -> rho(g_x) psi_x, U_xy -> g_y U_xy g_x^-1);
      control: rotating psi alone (not U) changes S.
  S2  ChatGPT: T P T^-1 P^-1 != I mod 9 (A and P = J A^2 J do not commute).
  S3  Qwen: N(u - v) = a^2 + ab - b^2 as a distance: nonzero vectors with N = 0 mod 9, and N takes
      the value -1 (indefinite), so it is not a metric.
  S4  Qwen: entanglement "in the T (+) T orbits": T (x) T maps product states to product states
      (repeats UP-C18 U3 on the 81 x 81 space with 20 random products).
  S5  Qwen: gravity as maximising N^2 invariance: N^2 is constant along every T-orbit on (Z/9)^2,
      so a T-generated dynamics cannot change it (nothing to maximise).
  S6  Qwen: T^12 = -I as curvature: the antipode on every edge of a square complex has trivial
      holonomy (from UP-C18 U2), so the antipode alone is not curvature.
  S7  Qwen trace arithmetic: N(2,5) = 7, N(5,7) = 2, N(7,4) = 7 mod 9; N^2 = 4 throughout.
Usage: python3 up_claude_20_srcas.py
"""
import itertools, random
import numpy as np

R = []


def rec(label, cond):
    R.append(bool(cond)); print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


def mm(X, Y, m=9):
    return [[sum(X[i][k] * Y[k][j] for k in range(2)) % m for j in range(2)] for i in range(2)]


def inv(X, m=9):
    a, b, c, d = X[0][0], X[0][1], X[1][0], X[1][1]
    di = pow((a * d - b * c) % m, -1, m)
    return [[d * di % m, -b * di % m], [-c * di % m, a * di % m]]


I = [[1, 0], [0, 1]]
A = [[0, 1], [1, 1]]
J = [[0, 1], [1, 0]]
P = mm(mm(J, mm(A, A)), J)


def rho(X):
    """permutation representation of X on (Z/9)^2: 81 x 81 unitary."""
    M = np.zeros((81, 81))
    for a in range(9):
        for b in range(9):
            x = (X[0][0] * a + X[0][1] * b) % 9, (X[1][0] * a + X[1][1] * b) % 9
            M[9 * x[0] + x[1], 9 * a + b] = 1
    return M


GEN = [A, inv(A), [[1, 1], [0, 1]], [[1, 0], [1, 1]], [[2, 0], [0, 1]]]


def rand_g(rng):
    X = I
    for _ in range(10):
        X = mm(X, GEN[rng.randrange(5)])
    return X


def main():
    rng = random.Random(20); nrng = np.random.default_rng(20)
    print('S1. ChatGPT coupled functional: gauge invariance on a triangulated 3x3 torus')
    L = 3; V = L * L
    vid = lambda i, j: (i % L) * L + j % L
    E, F = [], []
    for i in range(L):
        for j in range(L):
            E += [(vid(i, j), vid(i + 1, j)), (vid(i, j), vid(i, j + 1)), (vid(i, j), vid(i + 1, j + 1))]
            F += [[vid(i, j), vid(i + 1, j), vid(i + 1, j + 1)], [vid(i, j), vid(i + 1, j + 1), vid(i, j + 1)]]
    U = {e: rand_g(rng) for e in E}
    psi = [nrng.normal(size=81) + 1j * nrng.normal(size=81) for _ in range(V)]

    def tr(U, s, t):
        return U[(s, t)] if (s, t) in U else inv(U[(t, s)])

    def action(U, psi, a=1.0, b=1.0):
        Sg = 0.0
        for f in F:
            H = I
            for s, t in zip(f, f[1:] + f[:1]):
                H = mm(tr(U, s, t), H)
            Sg += 81 - np.trace(rho(H)).real
        Si = sum(np.linalg.norm(psi[t] - rho(U[(s, t)]) @ psi[s]) ** 2 for s, t in E)
        return a * Sg + b * Si
    S0 = action(U, psi)
    g = [rand_g(rng) for _ in range(V)]
    Ug = {(s, t): mm(mm(g[t], U[(s, t)]), inv(g[s])) for s, t in E}
    psig = [rho(g[x]) @ psi[x] for x in range(V)]
    S1 = action(Ug, psig)
    S2 = action(U, psig)
    rec(f'S invariant under local frame change: {S0:.6f} -> {S1:.6f}', abs(S0 - S1) < 1e-8 * max(1, abs(S0)))
    rec(f'control: rotating the states without the transports changes S ({S0:.3f} -> {S2:.3f})', abs(S0 - S2) > 1e-3)
    print('S2. ChatGPT: commutator of T and P mod 9')
    C = mm(mm(mm(A, P), inv(A)), inv(P))
    rec(f'T P T^-1 P^-1 = {C} != I', C != I)
    print('S3. Qwen: N(u - v) as a distance')
    N = lambda a, b: (a * a + a * b - b * b) % 9
    iso = [(a, b) for a in range(9) for b in range(9) if (a, b) != (0, 0) and N(a, b) == 0]
    neg = 1 * 1 + 1 * 2 - 2 * 2                         # N(1,2) = -1 over the integers
    rec(f'not a metric: {len(iso)} nonzero vectors with N = 0 mod 9 (e.g. {iso[0]}); over Z, N(1,2) = {neg} < 0', len(iso) > 0 and neg < 0)
    print('S4. Qwen: entanglement in T (+) T orbits')
    Tp = rho(A)
    ent = 0.0
    for _ in range(20):
        u = nrng.normal(size=81) + 1j * nrng.normal(size=81); v = nrng.normal(size=81) + 1j * nrng.normal(size=81)
        w = np.kron(Tp @ u / np.linalg.norm(u), Tp @ v / np.linalg.norm(v))
        s = np.linalg.svd(w.reshape(81, 81), compute_uv=False) ** 2; s = s[s > 1e-14]
        ent = max(ent, float(-(s * np.log2(s)).sum()))
    rec(f'T (x) T keeps 20 random product states as products (max entropy {ent:.1e} bits): no native entanglement', ent < 1e-9)
    print('S5. Qwen: gravity as maximising N^2')
    const = all(N(*((b, (a + b) % 9))) ** 2 % 9 == N(a, b) ** 2 % 9 for a in range(9) for b in range(9))
    rec('N^2 is constant on every T-orbit of (Z/9)^2: a T-generated dynamics cannot increase it', const)
    print('S6. Qwen: T^12 = -I as curvature')
    T12 = I
    for _ in range(12):
        T12 = mm(A, T12)
    sq = mm(mm(mm(T12, T12), T12), T12)
    rec(f'T^12 = {T12} = -I mod 9; around a square face (-I)^4 = {sq} = I: the antipode alone is flat', T12 == [[8, 0], [0, 8]] and sq == I)
    print('S7. Qwen trace arithmetic')
    rec(f'N(2,5) = {N(2,5)}, N(5,7) = {N(5,7)}, N(7,4) = {N(7,4)}; N^2 = {N(2,5)**2 % 9}, {N(5,7)**2 % 9}, {N(7,4)**2 % 9}',
        (N(2, 5), N(5, 7), N(7, 4)) == (7, 2, 7) and N(2, 5) ** 2 % 9 == N(5, 7) ** 2 % 9 == 4)
    print(f"\nRESULT: {sum(R)} of {len(R)} PASS")


if __name__ == '__main__':
    main()
