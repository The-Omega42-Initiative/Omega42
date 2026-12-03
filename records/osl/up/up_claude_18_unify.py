#!/usr/bin/env python3
"""up_claude_18_unify.py -- tranche for the unification challenge (CB-093).

Tests, with certificates and negative controls, the constructions that Claude's frozen
answer (records/osl/unify/FROZEN_claude_unification_answer.md, sha256 9a77fc3d...) marked
UNEXECUTED.

  U1  relational distance: Schreier graphs of (Z/3^k)^2 under {A^+-1, unit shifts};
      control: unit shifts alone (the discrete 2-torus).
  U2  curvature as holonomy on a triangulated torus with GL(2, Z/9) transports:
      pure-gauge certificate, gauge invariance, spanning-tree gauge (discrete
      equivalence principle), permutation-trace action, Gamma(3) closure;
      control: the antipode -I on every edge (curvature on triangles, flat on squares).
  U3  quantum layer: controlled-T entanglement (1 bit; 0 at the fixed point), T (x) T on
      products (0); quantum cat map U_N (MF-186) scale entanglement between 3-adic digits,
      with recurrence; control: the shift permutation on basis states (0 always).
  U4  Penrose bridge: cut-and-project Sturmian word = fixed point of a->ab, b->a
      (exact integer arithmetic); order of P = A^2 mod 3^k is 4*3^(k-1);
      control: rational slope gives a periodic word.
  U6  scale-entanglement law (found in the tranche, not predicted): for N = 3^k, the
      entanglement of U_N^t |j> between the top c base-3 digits and the rest is
      log2(3) * max(0, min(c, k - c - v_3(F_2t))) bits, F_2t = off-diagonal of P^t.
  U5  information: coarse entropy of the fine 3-adic digit under A on (Z/27)^2 rises and
      returns at the period; control: the coarse digit (mod 3) is a factor, entropy 0.

Usage: python3 up_claude_18_unify.py [--quick]     (numpy; standard library otherwise)
"""
import argparse, math, random
from collections import deque
import numpy as np

R = []


def rec(label, cond):
    R.append((label, bool(cond)))
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}")
    return cond


# ------------------------------------------------------------------ U1
def bfs(n, nbrs, src):
    d = [-1] * n
    d[src] = 0
    q = deque([src])
    while q:
        u = q.popleft()
        for v in nbrs(u):
            if d[v] < 0:
                d[v] = d[u] + 1
                q.append(v)
    return d


def U1(kmax, samples):
    print('U1. Relational distance on (Z/3^k)^2')
    rows = []
    for k in range(1, kmax + 1):
        m = 3 ** k
        n = m * m
        Ainv = lambda a, b: ((b - a) % m, a)            # A^-1 (a,b) = (b-a, a)

        def nb_native(u):
            a, b = divmod(u, m)
            out = [b * m + (a + b) % m]
            x, y = Ainv(a, b); out.append(x * m + y)
            out += [((a + 1) % m) * m + b, ((a - 1) % m) * m + b, a * m + (b + 1) % m, a * m + (b - 1) % m]
            return out

        def nb_torus(u):
            a, b = divmod(u, m)
            return [((a + 1) % m) * m + b, ((a - 1) % m) * m + b, a * m + (b + 1) % m, a * m + (b - 1) % m]
        srcs = list(range(n)) if n <= 729 else [0] + random.Random(k).sample(range(n), samples)
        ecc = max(max(bfs(n, nb_native, s)) for s in srcs)
        d0 = bfs(n, nb_native, 0)
        tor = max(bfs(n, nb_torus, 0))
        rows.append((k, n, ecc, sum(d0) / n, tor, len(srcs) == n))
        print(f"    k={k}  N={n:6d}  diameter{'' if len(srcs) == n else ' (>= max ecc. over ' + str(len(srcs)) + ' sources)'}={ecc:3d}"
              f"  mean dist from 0={sum(d0) / n:6.2f}   control torus diameter={tor}")
    inc = [rows[i + 1][2] - rows[i][2] for i in range(len(rows) - 1)]
    rec(f'native diameter grows by at most 6 per level (logarithmic in N): increments {inc}', all(0 < x <= 6 for x in inc))
    rec('control: shifts alone give the 2-torus, diameter 3^k - 1 (growth dimension 2)',
        all(r[4] == 3 ** r[0] - 1 for r in rows))
    rec('native graph is small-world: diameter / log_3 N bounded (< 4) at every level',
        all(r[2] / math.log(r[1], 3) < 4 for r in rows))
    return rows


# ------------------------------------------------------------------ U2
M9 = 9


def mm(X, Y):
    return ((X @ Y) % M9).astype(np.int64)


def minv(X):
    a, b, c, d = int(X[0, 0]), int(X[0, 1]), int(X[1, 0]), int(X[1, 1])
    det = (a * d - b * c) % M9
    di = pow(det, -1, M9)
    return (np.array([[d, -b], [-c, a]]) * di) % M9


I2 = np.eye(2, dtype=np.int64)
A9 = np.array([[0, 1], [1, 1]], dtype=np.int64)
GEN = [A9, minv(A9), np.array([[1, 1], [0, 1]]), np.array([[1, 0], [1, 1]]), np.array([[2, 0], [0, 1]])]


def rand_gl(rng, steps=12):
    X = I2.copy()
    for _ in range(steps):
        X = mm(X, GEN[rng.randrange(len(GEN))])
    return X


def fixed_points(H):
    """trace of the permutation representation of H on (Z/9)^2 = number of fixed vectors."""
    c = 0
    for a in range(9):
        for b in range(9):
            v = np.array([a, b])
            if np.array_equal(H @ v % 9, v):
                c += 1
    return c


def torus(L):
    V = L * L
    vid = lambda i, j: (i % L) * L + (j % L)
    E = []
    for i in range(L):
        for j in range(L):
            E += [(vid(i, j), vid(i + 1, j)), (vid(i, j), vid(i, j + 1)), (vid(i, j), vid(i + 1, j + 1))]
    F = []      # triangles as vertex cycles
    for i in range(L):
        for j in range(L):
            F.append([vid(i, j), vid(i + 1, j), vid(i + 1, j + 1)])
            F.append([vid(i, j), vid(i + 1, j + 1), vid(i, j + 1)])
    return V, E, F


def transport(U, s, t):
    return U[(s, t)] if (s, t) in U else minv(U[(t, s)])


def holonomy(U, cyc):
    H = I2.copy()
    for a, b in zip(cyc, cyc[1:] + cyc[:1]):
        H = mm(transport(U, a, b), H)
    return H


def U2(L):
    print(f'U2. Holonomy on a triangulated {L}x{L} torus, fibre (Z/9)^2, transports in GL(2, Z/9)')
    rng = random.Random(18)
    V, E, F = torus(L)
    g = [rand_gl(rng) for _ in range(V)]
    pure = {(s, t): mm(g[t], minv(g[s])) for s, t in E}
    rec('pure gauge: every face holonomy is I', all(np.array_equal(holonomy(pure, f), I2) for f in F))
    cyc1 = [i * L for i in range(L)]
    cyc2 = list(range(L))
    rec('pure gauge: both non-contractible cycles have holonomy I',
        np.array_equal(holonomy(pure, cyc1), I2) and np.array_equal(holonomy(pure, cyc2), I2))
    U = {e: rand_gl(rng) for e in E}
    tr0 = [int(np.trace(holonomy(U, f)) % 9) for f in F]
    fp0 = [fixed_points(holonomy(U, f)) for f in F]
    h = [rand_gl(rng) for _ in range(V)]
    Ug = {(s, t): mm(mm(h[t], U[(s, t)]), minv(h[s])) for s, t in E}
    rec('gauge invariance: face traces and fixed-point counts unchanged under a random gauge transformation',
        tr0 == [int(np.trace(holonomy(Ug, f)) % 9) for f in F] and fp0 == [fixed_points(holonomy(Ug, f)) for f in F])
    # spanning-tree gauge (discrete equivalence principle)
    adj = {v: [] for v in range(V)}
    for s, t in E:
        adj[s].append(t); adj[t].append(s)
    k = [None] * V
    k[0] = I2.copy()
    tree = set()
    q = deque([0])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if k[w] is None:
                # choose k_w so that k_w T(u->w) k_u^-1 = I
                k[w] = mm(k[u], minv(transport(U, u, w)))
                tree.add((u, w)); q.append(w)
    Ut = {(s, t): mm(mm(k[t], U[(s, t)]), minv(k[s])) for s, t in E}
    rec(f'spanning-tree gauge: all {len(tree)} = V - 1 tree edges carry I (transport removed along any tree)',
        len(tree) == V - 1 and all(np.array_equal(transport(Ut, u, w), I2) for u, w in tree))
    rec('spanning-tree gauge: curvature unchanged (face fixed-point counts identical)',
        fp0 == [fixed_points(holonomy(Ut, f)) for f in F])
    S_pure = sum(81 - fixed_points(holonomy(pure, f)) for f in F)
    S_rand = sum(81 - fp for fp in fp0)
    rec(f'action S = sum_f (81 - tr rho(H_f)): pure gauge S = {S_pure}, random connection S = {S_rand} > 0',
        S_pure == 0 and S_rand > 0)
    # Gamma(3): connection with every edge = I mod 3 -> every holonomy = I mod 3 (weak-field closure)
    G3 = [np.array([[1, 3], [0, 1]]), np.array([[1, 0], [3, 1]]), np.array([[4, 0], [0, 1]]), np.array([[1, 0], [0, 4]])]
    W = {}
    for e in E:
        X = I2.copy()
        for _ in range(6):
            X = mm(X, G3[rng.randrange(4)])
        W[e] = X
    rec('Gamma(3) closure: edges = I mod 3 => every face holonomy = I mod 3 (consistent 3-adic weak field)',
        all(np.array_equal(holonomy(W, f) % 3, I2) for f in F))
    rec('Gamma(3) connection is not flat at depth 2 (some face holonomy != I mod 9)',
        any(not np.array_equal(holonomy(W, f), I2) for f in F))
    # negative control: the antipode -I on every edge
    neg = {e: (-I2) % 9 for e in E}
    tri = {fixed_points(holonomy(neg, f)) for f in F}
    sq = holonomy(neg, [0, 1, L + 1, L]) if False else None
    # square complex: same torus, square faces only
    Esq = {}
    for i in range(L):
        for j in range(L):
            a = (i % L) * L + j % L
            Esq[(a, ((i + 1) % L) * L + j % L)] = (-I2) % 9
            Esq[(a, (i % L) * L + (j + 1) % L)] = (-I2) % 9
    sqf = [[(i % L) * L + j % L, ((i + 1) % L) * L + j % L, ((i + 1) % L) * L + (j + 1) % L, (i % L) * L + (j + 1) % L]
           for i in range(L) for j in range(L)]
    sq_flat = all(np.array_equal(holonomy(Esq, f), I2) for f in sqf)
    rec(f'control (antipode is not curvature by itself): -I on every edge gives holonomy -I on triangles '
        f'(fixed points {sorted(tri)}) but I on squares (flat: {sq_flat})', tri == {1} and sq_flat)


# ------------------------------------------------------------------ U3
def entropy_bits(psi, dA, dB):
    M = psi.reshape(dA, dB)
    s = np.linalg.svd(M, compute_uv=False) ** 2
    s = s[s > 1e-14]
    return float(-(s * np.log2(s)).sum())


def cat_unitary(N):
    w = np.exp(2j * np.pi / N)
    h = pow(2, -1, N)
    U = np.array([[w ** ((j * j - j * k + k * k * h) % N) for k in range(N)] for j in range(N)]) / math.sqrt(N)
    return U


def U3():
    print('U3. Quantum layer')
    # permutation of the 81 states
    idx = lambda a, b: 9 * a + b
    Tp = np.zeros((81, 81))
    for a in range(9):
        for b in range(9):
            Tp[idx(b, (a + b) % 9), idx(a, b)] = 1
    CT = np.block([[np.eye(81), np.zeros((81, 81))], [np.zeros((81, 81)), Tp]])
    plus = np.array([1, 1]) / math.sqrt(2)
    e = lambda i: np.eye(81)[i]
    S1 = entropy_bits(CT @ np.kron(plus, e(idx(2, 5))), 2, 81)
    S0 = entropy_bits(CT @ np.kron(plus, e(idx(0, 0))), 2, 81)
    rec(f'controlled-T entangles: S = {S1:.6f} bit from (|0>+|1>)|(2,5)>; fixed point (0,0): S = {S0:.6f}',
        abs(S1 - 1) < 1e-12 and abs(S0) < 1e-12)
    rng = np.random.default_rng(3)
    u = rng.normal(size=81) + 1j * rng.normal(size=81); u /= np.linalg.norm(u)
    v = rng.normal(size=81) + 1j * rng.normal(size=81); v /= np.linalg.norm(v)
    rec('T (x) T on a random product state stays a product (S < 1e-10): direct sums do not entangle',
        entropy_bits(np.kron(Tp @ u, Tp @ v), 81, 81) < 1e-10)
    for N in (9, 27):
        Uc = cat_unitary(N)
        uni = np.allclose(Uc.conj().T @ Uc, np.eye(N))
        # projective period
        X, per = Uc.copy(), 1
        while True:
            ph = X[0, 0] if abs(X[0, 0]) > 1e-9 else X[np.nonzero(np.abs(X) > 1e-9)][0]
            if np.allclose(X, ph * np.eye(N), atol=1e-9):
                break
            X, per = Uc @ X, per + 1
        dA = 3; dB = N // 3                     # j = dB*j_coarse... split into top digit and the rest
        prof = []
        for s0 in range(N):
            psi = np.eye(N)[s0].astype(complex)
            row = []
            for t in range(per + 1):
                row.append(entropy_bits(psi, dA, dB))
                psi = Uc @ psi
            prof.append(row)
        prof = np.array(prof)
        mean = prof.mean(axis=0)
        print(f"    N={N}: U_N unitary {uni}; projective period {per}; "
              f"mean digit entanglement (bits) t=0..{per}: " + ' '.join(f'{x:.3f}' for x in mean))
        rec(f'N={N}: unitary; entanglement 0 at t=0, > 0.5 bit at t=1, returns to 0 at the period {per}',
            uni and mean[0] < 1e-9 and mean[1] > 0.5 and mean[per] < 1e-9)
    # control: shift permutation on basis states
    N = 27
    Sh = np.roll(np.eye(N), 1, axis=0)
    mx = 0
    for s0 in range(N):
        psi = np.eye(N)[s0]
        for t in range(N):
            mx = max(mx, entropy_bits(psi, 3, 9)); psi = Sh @ psi
    rec(f'control: the shift permutation never entangles basis states (max S = {mx:.2e})', mx < 1e-10)


# ------------------------------------------------------------------ U4
def U4(n):
    print('U4. Penrose bridge')
    w = 'a'
    while len(w) < n + 2:
        w = ''.join('ab' if c == 'a' else 'a' for c in w)
    fl = lambda k: (k + math.isqrt(5 * k * k)) // 2          # floor(k*phi), exact
    cp = ''.join('a' if 2 + fl(k) - fl(k + 1) == 0 else 'b' for k in range(1, n + 1))
    rec(f'cut-and-project (mechanical word of slope 1/phi^2) equals the substitution fixed point, first {n} letters',
        cp == w[:n])
    fa = w[:n].count('a') / n
    rec(f'frequency of a = {fa:.6f} -> 1/phi = {2 / (1 + 5 ** 0.5):.6f}', abs(fa - 2 / (1 + 5 ** 0.5)) < 2 / n + 1e-3)
    P = [[2, 1], [1, 1]]

    def order(m):
        X, k = [[2 % m, 1 % m], [1 % m, 1 % m]], 1
        while X != [[1 % m, 0], [0, 1 % m]]:
            X = [[(X[0][0] * 2 + X[0][1]) % m, (X[0][0] + X[0][1]) % m], [(X[1][0] * 2 + X[1][1]) % m, (X[1][0] + X[1][1]) % m]]
            k += 1
        return k
    ords = [order(3 ** k) for k in range(1, 7)]
    rec(f'order of P mod 3^k, k=1..6: {ords} = 4*3^(k-1)', ords == [4 * 3 ** (k - 1) for k in range(1, 7)])
    per = ''.join('a' if (3 * (k + 1)) // 5 - (3 * k) // 5 == 0 else 'b' for k in range(1, 61))
    rec('control: rational slope 3/5 gives a word of period 5', all(per[i] == per[i + 5] for i in range(55)))


# ------------------------------------------------------------------ U5
def U5():
    print('U5. Coarse-grained entropy on (Z/27)^2 under A')
    m = 27

    def H(states, digit):
        cnt = {}
        for a, b in states:
            key = (a // 9, b // 9) if digit == 'fine' else (a % 3, b % 3)
            cnt[key] = cnt.get(key, 0) + 1
        n = len(states)
        return -sum(c / n * math.log2(c / n) for c in cnt.values())
    ens = [(a, b) for a in range(m) for b in range(m) if a // 9 == 1 and b // 9 == 2]     # fixed most-significant digits
    ens2 = [(a, b) for a in range(m) for b in range(m) if a % 3 == 1 and b % 3 == 2]      # fixed coarse digit
    hf, hc = [], []
    s, s2 = list(ens), list(ens2)
    for t in range(73):
        hf.append(H(s, 'fine')); hc.append(H(s2, 'coarse'))
        s = [(b, (a + b) % m) for a, b in s]; s2 = [(b, (a + b) % m) for a, b in s2]
    print('    entropy of the top 3-adic digit (bits), t = 0..12: ' + ' '.join(f'{x:.2f}' for x in hf[:13]) + f' ... t=72: {hf[72]:.2f}')
    rec(f'fine-digit entropy rises from 0 to {max(hf):.2f} bits (max log2 9 = 3.17) and returns to 0 at the period 72',
        hf[0] == 0 and max(hf) > 2.5 and hf[72] == 0)
    rec('control: the coarse digit (mod 3) is a factor of the dynamics: entropy 0 at every step', max(hc) == 0)


# ------------------------------------------------------------------ U6
def v3(n):
    if n == 0:
        return 10 ** 6
    c = 0
    while n % 3 == 0:
        n //= 3; c += 1
    return c


def U6(kmax):
    print('U6. Scale-entanglement law for the quantum cat map on C^(3^k)')
    F = [0, 1]
    for _ in range(4 * 4 * 3 ** kmax):
        F.append(F[-1] + F[-2])
    checked = bad = 0
    for k in range(2, kmax + 1):
        N = 3 ** k
        U = cat_unitary(N)
        period = 4 * 3 ** (k - 1)
        ins = [np.eye(N)[s].astype(complex) for s in (0, 1, 2, N // 2, N - 1)]
        states = [p.copy() for p in ins]
        for t in range(1, period + 1):
            states = [U @ p for p in states]
            for c in range(1, k):
                law = math.log2(3) * max(0, min(c, k - c - v3(F[2 * t])))
                for p in states:
                    checked += 1
                    if abs(entropy_bits(p, 3 ** c, N // 3 ** c) - law) > 1e-6:
                        bad += 1
        print(f"    k={k}: period {period}, cuts c=1..{k - 1}, 5 basis inputs")
    rec(f'law S = log2 3 * max(0, min(c, k - c - v_3(F_2t))) holds in all {checked} cases (mismatches {bad})', bad == 0)
    rec('frozen prediction of a gradual Page-like rise at rate log(phi^2): REFUTED -- entanglement is set by '
        'the 3-adic valuation of F_2t, saturating in one step and vanishing whenever 3^(k-c) | F_2t', bad == 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--quick', action='store_true')
    a = ap.parse_args()
    U1(4 if a.quick else 5, 6 if a.quick else 24)
    U2(3 if a.quick else 4)
    U3()
    U4(2000 if a.quick else 20000)
    U5()
    U6(4 if a.quick else 5)
    ok = sum(c for _, c in R)
    print(f"\nRESULT: {ok} of {len(R)} PASS")


if __name__ == '__main__':
    main()
