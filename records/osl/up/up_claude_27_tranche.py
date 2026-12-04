#!/usr/bin/env python3
"""up_claude_27_tranche.py -- CB-102 autonomous tranche: the structure of F-23 and a contact attraction
mediated by forced curvature (ΩUP-V).

  K1  every orbit triple that forces curvature on the triangle (F-23) contains exactly one inner orbit (the
      4-element O(N)-orbits of 3S \\ {0}) and two distinct unit orbits: 16 multisets x 3! = 96 ordered triples.
  K2  triangulated 4 x 4 torus, background matter of one unit orbit, an inner defect and a defect of a second unit
      orbit; links in O(N); E = sum of edge costs + beta x (number of curved triangles), minimised over the links by
      local search with restarts (matter fixed). Interaction E_int = E(both) - E(inner) - E(other) + E(none):
        adjacent defects:  E_int = -1 + 2 beta with 2 curved triangles for beta < 1/3, and -1/3 (flat) above;
        distance >= 2:     E_int = 0.
      So the defects attract on contact, and allowing curvature deepens the binding from -1/3 to -1 + 2 beta: the
      forced curvature carries the extra binding. Control: a match-only cost binds by -1 with no curvature.
      The attraction is short range (contact only); it is not gravity.
Usage: python3 up_claude_27_tranche.py            (about a minute)
"""
import itertools, random, sys
S = [(a, b) for a in range(9) for b in range(9)]
N = lambda v: (v[0] ** 2 + v[0] * v[1] - v[1] ** 2) % 9
act = lambda X, v: ((X[0][0] * v[0] + X[0][1] * v[1]) % 9, (X[1][0] * v[0] + X[1][1] * v[1]) % 9)
mm = lambda X, Y: tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) % 9 for j in range(2)) for i in range(2))
GL = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(9), repeat=4) if (a * d - b * c) % 3]
G = [X for X in GL if all(N(act(X, v)) == N(v) for v in S)]
I = ((1, 0), (0, 1))
inv = {X: next(Y for Y in G if mm(X, Y) == I) for X in G}
cost = lambda u, v: 0 if u == v else 1 + N(((u[0] - v[0]) % 9, (u[1] - v[1]) % 9)) / 9


def lattice(L):
    vid = lambda i, j: (i % L) * L + (j % L)
    E, T = [], []
    for i in range(L):
        for j in range(L):
            E += [(vid(i, j), vid(i + 1, j)), (vid(i, j), vid(i, j + 1)), (vid(i, j), vid(i + 1, j + 1))]
            T += [(vid(i, j), vid(i + 1, j), vid(i + 1, j + 1)), (vid(i, j), vid(i + 1, j + 1), vid(i, j + 1))]
    return E, T, vid


def minimise(L, s, beta, restarts, seed):
    E, T, _ = lattice(L)
    eid = {e: k for k, e in enumerate(E)}
    def tr(U, a, b):
        return U[eid[(a, b)]] if (a, b) in eid else inv[U[eid[(b, a)]]]
    tri_of = {k: [] for k in range(len(E))}
    for t in T:
        for a, b in zip(t, t[1:] + t[:1]):
            tri_of[eid[(a, b)] if (a, b) in eid else eid[(b, a)]].append(t)
    ecost = [{U: cost(act(U, s[a]), s[b]) for U in G} for a, b in E]
    def hol(U, t):
        H = I
        for a, b in zip(t, t[1:] + t[:1]):
            H = mm(tr(U, a, b), H)
        return H
    def energy(U):
        return sum(ecost[k][U[k]] for k in range(len(E))) + beta * sum(hol(U, t) != I for t in T)
    rnd = random.Random(seed)
    best = None
    for r in range(restarts):
        U = [rnd.choice(G) if r else min(G, key=lambda X: ecost[k][X]) for k in range(len(E))]
        improved = True
        while improved:
            improved = False
            for k in rnd.sample(range(len(E)), len(E)):
                cur = U[k]
                def local(X):
                    U[k] = X
                    return ecost[k][X] + beta * sum(hol(U, t) != I for t in tri_of[k])
                vals = {X: local(X) for X in G}
                b = min(vals, key=lambda X: (round(vals[X], 12), X != cur))
                U[k] = b
                if vals[b] < vals[cur] - 1e-12:
                    improved = True
        e = energy(U)
        if best is None or e < best[0] - 1e-12:
            best = (e, sum(hol(U, t) != I for t in T))
    return best



R = []


def rec(label, cond):
    R.append(bool(cond)); print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


def K1():
    print('K1. Structure of the forcing triples (F-23)')
    orbits, seen = [], set()
    for v in S:
        if v in seen:
            continue
        o = {act(X, v) for X in G}
        seen |= o; orbits.append(sorted(o))
    reps = [o[0] for o in orbits]
    inner = {i for i, o in enumerate(orbits) if len(o) == 4}
    units = {i for i, o in enumerate(orbits) if len(o) == 12}
    forcing = set()
    for i, j, k in itertools.product(range(9), repeat=3):
        s = [reps[i], reps[j], reps[k]]
        c = [{U: cost(act(U, s[a]), s[(a + 1) % 3]) for U in G} for a in range(3)]
        free = sum(min(x.values()) for x in c)
        flat = min(c[0][a] + c[1][b] + c[2][inv[mm(b, a)]] for a in G for b in G)
        if flat - free > 1e-9:
            forcing.add((i, j, k))
    multis = {tuple(sorted(t)) for t in forcing}
    ok = all(len(set(t) & inner) == 1 and len(set(t) & units) == 2 and len(set(t)) == 3 for t in forcing)
    rec(f'{len(forcing)} forcing triples = {len(multis)} multisets x 6; each has one inner orbit and two distinct unit orbits',
        len(forcing) == 96 and len(multis) == 16 and ok)


def K2():
    print('K2. Contact attraction mediated by forced curvature (triangulated 4 x 4 torus)')
    L = 4
    _, _, vid = lattice(L)
    bg, inner, other = (0, 1), (0, 3), (0, 2)
    def field(d):
        s = [bg] * (L * L)
        for site, val in d:
            s[site] = val
        return s
    res = {}
    for beta in (0.05, 0.1, 0.2, 0.5, 10.0):
        E0 = minimise(L, field([]), beta, 20, 1)[0]
        EA = minimise(L, field([(vid(0, 0), inner)]), beta, 20, 2)[0]
        EB = minimise(L, field([(vid(2, 2), other)]), beta, 20, 3)[0]
        for name, pos in (('adjacent', vid(1, 0)), ('distance 2', vid(2, 0))):
            Eb, curved = minimise(L, field([(vid(0, 0), inner), (pos, other)]), beta, 20, 4)
            res[(beta, name)] = (round(Eb - EA - EB + E0, 6), curved)
        print(f"    beta {beta:5}: adjacent E_int {res[(beta, 'adjacent')]}, distance 2 E_int {res[(beta, 'distance 2')]}")
    rec('adjacent: E_int = -1 + 2 beta with 2 curved triangles for beta = 0.05, 0.1, 0.2',
        all(abs(res[(b, 'adjacent')][0] - (-1 + 2 * b)) < 1e-9 and res[(b, 'adjacent')][1] == 2 for b in (0.05, 0.1, 0.2)))
    rec('adjacent: E_int = -1/3 and flat for beta = 0.5, 10 (curvature too costly)',
        all(abs(res[(b, 'adjacent')][0] + 1 / 3) < 1e-6 and res[(b, 'adjacent')][1] == 0 for b in (0.5, 10.0)))
    rec('distance 2: no interaction at any beta (contact range only)', all(res[(b, 'distance 2')][0] == 0 for b in (0.05, 0.1, 0.2, 0.5, 10.0)))


def main():
    K1(); K2()
    print(f"\nRESULT: {sum(R)} of {len(R)} PASS")


if __name__ == '__main__':
    main()
