#!/usr/bin/env python3
"""CB-690 (Claude): many fields instead of one. Let every finite-range change H of the matter operator K be a field, with the relabelings
K + H -> U^t (K + H) U. These close exactly. What gravity is left?"""
import itertools as it
import numpy as np
P = 32003


# ---------- 1. the smallest exact symmetry that contains the relabelings ----------
def lattice(sizes, c):
    """K = T + 1/T - c (sum of S + 1/S over the space axes) on a periodic lattice, and the kernels V_a = z_a dK/dz_a."""
    N = int(np.prod(sizes)); X = np.arange(N).reshape(sizes); K = 0; V = []
    for a in range(len(sizes)):
        S = np.eye(N, dtype=np.int64)[np.roll(X, -1, a).ravel()]; f = 1 if a == 0 else -c; K = K + f*(S+S.T); V.append(f*(S-S.T))
    return K, V


class Span:
    """Row space modulo the prime P, kept fully reduced."""
    def __init__(s, n): s.B = np.zeros((n, n), np.int64); s.piv = np.zeros(n, bool); s.r = 0
    def add(s, v):
        v = v % P; c = np.where(s.piv, v, 0); v = (v - c@s.B) % P; nz = np.flatnonzero(v)
        if not len(nz): return False
        j = nz[0]; v = v*pow(int(v[j]), -1, P) % P; m = s.B[:, j].copy(); s.B = (s.B - np.outer(m, v)) % P; s.B[j] = v; s.piv[j] = True; s.r += 1; return True


def closure(gens, rng):
    N = len(gens[0]); sp = Span(N*N)
    for g in gens: sp.add(g.ravel())
    first = sp.r; miss = 0
    while miss < 12 and sp.r < N*N:
        R = sp.B[sp.piv]; a, b = ((rng.integers(0, P, sp.r)@R % P).reshape(N, N) for _ in range(2)); miss = 0 if sp.add(((a@b) % P - (b@a) % P).ravel()) else miss+1
    return first, sp.r


def family():
    rng = np.random.default_rng(1)
    for sizes in ((3, 3), (3, 4), (4, 4), (3, 5), (5, 5), (3, 3, 3)):
        K, V = lattice(sizes, 7); N = len(K); E = np.eye(N, dtype=np.int64)
        one = closure([np.outer(E[x], V[0][x]) for x in range(N)], rng); al = closure([np.outer(E[x], v[x]) for v in V for x in range(N)], rng)
        r = int(np.prod([2 if n % 2 == 0 else 1 for n in sizes])); assert al[1] == N*N-r*N-1   # r waves are annihilated by every V_a: 1 and, on even sides, (-1)^x
        print(f"1. lattice {sizes}: waves left fixed {r}; relabelings span {al[0]}; closed under repetition {al[1]}; N^2 - rN - 1, every change of fixed volume that keeps those waves" + (f"; time relabelings alone {one[1]}" if len(sizes) == 2 else ""))


# ---------- 2. what is left unchanged by all of them ----------
def invariants():
    rng = np.random.default_rng(2)
    for sizes in ((3, 3), (4, 4), (3, 3, 3)):
        K, V = lattice(sizes, 7); N = len(K); K = K.astype(float)
        H = rng.normal(size=(N, N)); M = K + .3*(H+H.T); iu = np.triu_indices(N)
        rows = []
        for i, j in it.product(range(N), repeat=2):
            G = np.zeros((N, N)); G[i, j] = 1
            if i == j: G -= np.eye(N)/N
            rows.append((G.T@M + M@G)[iu])
        rank = np.linalg.matrix_rank(np.array(rows)); print(f"2. lattice {sizes}: {len(iu[0])} field components, {rank} removable by relabeling, {len(iu[0])-rank} left (the determinant)")


def smaller_family():
    """The same count for the smallest closed family of part 1 (it keeps the fixed waves W), and for the tensor field alone."""
    rng = np.random.default_rng(6)
    for sizes in ((3, 3), (3, 4), (4, 4), (5, 5), (3, 3, 3)):
        K, V = lattice(sizes, 2); K = K.astype(float); V = [v.astype(float) for v in V]; N = len(K); iu = np.triu_indices(N); X = np.indices(sizes).reshape(len(sizes), N)
        W = np.array([np.prod([(-1.)**(X[a]*b) for a, b in enumerate(e)], axis=0) for e in it.product(*[(0, 1) if n % 2 == 0 else (0,) for n in sizes])]); r = len(W)
        assert all(np.allclose(v@W.T, 0) for v in V); Q = np.linalg.svd(W)[2][r:]         # rows of G lie in the complement of W
        H = rng.normal(size=(N, N)); M = K + .3*(H+H.T); out = []
        for B in (M, K + 1e-1*np.eye(N)):
            G = [np.outer(np.eye(N)[i], q) for i in range(N) for q in Q]; tr = np.array([np.trace(g) for g in G]); j = np.argmax(abs(tr)); G = [g - t/tr[j]*G[j] for i, (g, t) in enumerate(zip(G, tr)) if i != j]
            out.append(np.array([(g.T@B + B@g)[iu] for g in G]))
        left = len(iu[0]) - np.linalg.matrix_rank(out[0]); assert left == r*(r+1)//2 + 1
        tens = np.array([(V[a][:, [x]]@V[b][[x]] + V[b][:, [x]]@V[a][[x]])[iu] for a in range(len(sizes)) for b in range(a, len(sizes)) for x in range(N)])
        k = [np.linalg.matrix_rank(m) for m in (tens, out[1], np.vstack([tens, out[1]]))]; seen = k[2]-k[1]
        print(f"2b. lattice {sizes}: {len(iu[0])} field components, {left} numbers left: the determinant and {left-1} total(s) over the whole lattice; of {k[0]} tensor components {k[0]-seen} removable, {seen} visible")


def ring_orbits():
    """Hermitian forms over Z[phi]/m under X -> U* X U, all invertible U: count the classes."""
    def run(n, m):
        mul = lambda x, y: ((x[0]*y[0]+x[1]*y[1]) % m, (x[0]*y[1]+x[1]*y[0]+x[1]*y[1]) % m); add = lambda x, y: ((x[0]+y[0]) % m, (x[1]+y[1]) % m); bar = lambda x: ((x[0]+x[1]) % m, -x[1] % m)
        R = list(it.product(range(m), repeat=2)); prs = list(it.combinations(range(n), 2)); z, o = (0, 0), (1, 0); gens = []
        I = [[o if i == j else z for j in range(n)] for i in range(n)]
        for i, j in it.permutations(range(n), 2):
            for r in ((1, 0), (0, 1)): g = [list(x) for x in I]; g[i][j] = r; gens.append(g)
        for u in R:
            if (u[0]**2+u[0]*u[1]-u[1]**2) % 3: g = [list(x) for x in I]; g[0][0] = u; gens.append(g)
        def act(F, U):
            X = [[None]*n for _ in range(n)]
            for i in range(n): X[i][i] = (F[i], 0)
            for (i, j), v in zip(prs, F[n:]): X[i][j] = v; X[j][i] = bar(v)
            Y = [[z]*n for _ in range(n)]
            for i, j, a, b in it.product(range(n), repeat=4):
                if U[a][i] != z and U[b][j] != z: Y[i][j] = add(Y[i][j], mul(mul(bar(U[a][i]), X[a][b]), U[b][j]))
            assert all(Y[i][i][1] == 0 for i in range(n)); return tuple(Y[i][i][0] for i in range(n)) + tuple(Y[i][j] for i, j in prs)
        todo = set(it.product(*([range(m)]*n + [R]*len(prs)))); total = len(todo); orbits = []
        while todo:
            s = todo.pop(); st = [s]; size = 1
            while st:
                F = st.pop()
                for U in gens:
                    G = act(F, U)
                    if G in todo: todo.remove(G); st.append(G); size += 1
            orbits.append(size)
        return total, sorted(orbits)
    for n, m in ((2, 3), (3, 3), (2, 9)):
        t, o = run(n, m); print(f"3. Z[phi]/{m}, {n} sites: {t} hermitian operators fall into {len(o)} classes of sizes {o}")


# ---------- 3. the field equation that remains, with matter as its source ----------
def response():
    """Action c log|det(K + H)| - c tr(K^-1 H) - s tr(J H), the background subtracted and J = sum psi psi^t held fixed. Its exact solution,
    for matter that is emitted and absorbed at marked sites. (Description corrected in CB-703 after ChatGPT's review; the code is unchanged.)"""
    rng = np.random.default_rng(3)
    sizes = (9, 11); K, V = lattice(sizes, 1); K = K.astype(float); N = len(K); co = .62
    S = np.eye(N)[np.roll(np.arange(N).reshape(sizes), -1, 1).ravel()]; T = np.eye(N)[np.roll(np.arange(N).reshape(sizes), -1, 0).ravel()]; K = T+T.T-co*(S+S.T)
    print("4. smallest |eigenvalue| of K:", round(np.abs(np.linalg.eigvalsh(K)).min(), 4))
    marks = [(0, 2), (6, 3), (1, 8), (7, 9)]; idx = [np.ravel_multi_index(m, sizes) for m in marks]; psi = []
    for a, b in ((0, 1), (2, 3)):
        e = np.zeros(N); e[idx[a]], e[idx[b]] = 1, rng.normal(); psi.append(np.linalg.solve(K, e))
    J = sum(np.outer(p, p) for p in psi); c, s = 1., .4
    H = np.linalg.inv(np.linalg.inv(K) + s/c*J) - K                  # exact solution of c (K+H)^-1 = c K^-1 + s J
    off = np.ones(N, bool); off[idx] = False
    print(f"   two walkers: matter at unmarked sites up to {max(np.abs(p[off]).max() for p in psi):.2f}; field between marked sites up to {np.abs(H[np.ix_(~off, ~off)]).max():.2f}; field touching any other site up to {max(np.abs(H[off]).max(), np.abs(H[:, off]).max()):.0e}")
    assert np.abs(H[off]).max() < 1e-9
    n = 12; K4 = lattice((3, 4), 1)[0].astype(float); Sx = np.eye(n)[np.roll(np.arange(n).reshape(3, 4), -1, 1).ravel()]; Tx = np.eye(n)[np.roll(np.arange(n).reshape(3, 4), -1, 0).ravel()]; K4 = Tx+Tx.T-co*(Sx+Sx.T)
    e = np.zeros(n); e[0], e[6] = 1, -.7; p = np.linalg.solve(K4, e); Ki = np.linalg.inv(K4)
    h = np.linalg.lstsq(-np.kron(Ki, Ki.T), np.outer(p, p).ravel(), rcond=None)[0].reshape(n, n); assert np.allclose(h, -np.outer(e, e)); print("   first order, solved independently as a linear system: the field equals -(emission)(emission), nothing elsewhere")


# ---------- 4. the exact field equation with no background subtracted, and the tensor components ----------
def exact_equation():
    """f'(det M) adj(M) + s J = 0 with M = K + H and M psi = 0: adj(M) has rank 1 if M has one zero mode and is 0 if it has more."""
    rng = np.random.default_rng(5); n = 12
    def adj(M): return np.array([[(-1)**(i+j)*np.linalg.det(np.delete(np.delete(M, j, 0), i, 1)) for j in range(n)] for i in range(n)])
    for waves in (1, 2):
        Q = np.linalg.qr(rng.normal(size=(n, n)))[0]; d = np.concatenate([np.zeros(waves), rng.uniform(.5, 2, n-waves)*rng.choice([-1, 1], n-waves)]); M = Q@np.diag(d)@Q.T; A = adj(M); p = Q[:, 0]
        print(f"5. {waves} free wave(s): rank of adj(M) {np.linalg.matrix_rank(A, tol=1e-9)}" + (f", proportional to psi psi^t: {np.allclose(A, np.trace(A)*np.outer(p, p), atol=1e-9)}" if waves == 1 else f", largest entry {np.abs(A).max():.0e}"))


def tensor_part():
    sizes = (5, 5); K, V = lattice(sizes, 2); K = K.astype(float); V = [v.astype(float) for v in V]; N = len(K); E = np.eye(N)
    tens = np.array([((V[a][:, [x]]@V[b][[x]]) + (V[b][:, [x]]@V[a][[x]])).ravel() for a, b in ((0, 0), (0, 1), (1, 1)) for x in range(N)])
    gen = np.array([(G.T@K + K@G).ravel() for G in (np.outer(E[x], E[y]) for x in range(N) for y in range(N))])
    rt, rg, ra = (np.linalg.matrix_rank(m) for m in (tens, gen, np.vstack([tens, gen]))); ev = np.abs(np.linalg.eigvalsh(K)).min()
    print(f"6. lattice {sizes}, smallest |eigenvalue| {ev:.2f}: {rt} independent tensor components; all of them removable by the larger family: {ra == rg} (ranks {rg}, {ra})")


if __name__ == "__main__":
    family(); invariants(); smaller_family(); ring_orbits(); response(); exact_equation(); tensor_part()
