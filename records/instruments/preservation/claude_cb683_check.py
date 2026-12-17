#!/usr/bin/env python3
"""CB-683 (Claude): the options for gravity, compared. Is attraction chosen, or does it follow from the kind of field?
Parts 1 and 2 are exact over Z/3^k. Part 3 uses NumPy. The signature (1,3) is that of the native Hermitian determinant (F-31)."""
import itertools as it, random
ETA = (1, -1, -1, -1); Q4 = range(4)


def uniqueness():
    """E(h) = a1 k2 h + a2 (k k.h + sym) + a3 k k tr h + a4 eta k.k.h + a5 eta k2 tr h on symmetric h, over Z/3^k."""
    rng = random.Random(682)
    for m in (3, 9):
        tests = []
        for _ in range(60):
            k = [rng.randrange(m) for _ in Q4]; x = [rng.randrange(m) for _ in Q4]                 # lower indices
            h = [[k[a]*x[b] + k[b]*x[a] for b in Q4] for a in Q4]                                  # a change of labels
            tests.append(parts(k, h, m))
        gauge = [a for a in it.product(range(m), repeat=5) if all(sum(p*q for p, q in zip(a, row)) % m == 0 for t in tests for row in t)]
        action = [a for a in gauge if a[2] == a[3]]                                                # derivable from one action
        assert action == sorted([(c, -c % m, c, c, -c % m) for c in range(m)])
        print(f"1. modulo {m}: of {m**5} second-order operators, {len(gauge)} ignore relabeling, {len(action)} also come from an action: one operator times a constant")


def parts(k, h, m):
    k2 = sum(ETA[a]*k[a]*k[a] for a in Q4); tr = sum(ETA[a]*h[a][a] for a in Q4)
    kh = [sum(ETA[r]*k[r]*h[r][b] for r in Q4) for b in Q4]; kkh = sum(ETA[b]*k[b]*kh[b] for b in Q4)
    return [[v % m for v in (k2*h[a][b], k[a]*kh[b]+k[b]*kh[a], k[a]*k[b]*tr, (a == b)*ETA[a]*kkh, (a == b)*ETA[a]*k2*tr)] for a in Q4 for b in range(a, 4)]


def lattice():
    """The same operator in position space on a periodic lattice: exact relabeling freedom and exact conservation."""
    L, m = 3, 27; rng = random.Random(1); S = list(it.product(range(L), repeat=4))
    sh = lambda f, a, n: {x: f[x[:a] + ((x[a]+n) % L,) + x[a+1:]] for x in S}
    lin = lambda *t: {x: sum(c*f[x] for c, f in t) % m for x in S}
    D = lambda f, a: lin((1, sh(f, a, 1)), (-1, f)); B = lambda f, a: lin((1, f), (-1, sh(f, a, -1)))
    box = lambda f: lin(*[(ETA[a], D(B(f, a), a)) for a in Q4])
    def E(h):
        tr = lin(*[(ETA[a], sh(h[a, a], a, -1)) for a in Q4]); V = {b: lin(*[(ETA[r], B(h[r, b], r)) for r in Q4]) for b in Q4}
        kk = lin(*[(ETA[b], B(V[b], b)) for b in Q4]); out = {}
        for a in Q4:
            for b in Q4:
                t = [(1, box(h[a, b])), (-1, D(V[b], a)), (-1, D(V[a], b)), (1, D(D(tr, a), b))]
                if a == b: t += [(ETA[a], sh(kk, a, 1)), (-ETA[a], sh(box(tr), a, 1))]
                out[a, b] = lin(*t)
        return out
    r = lambda: {x: rng.randrange(m) for x in S}
    for _ in range(3):
        xi = [r() for _ in Q4]; g = E({(a, b): lin((1, D(xi[b], a)), (1, D(xi[a], b))) for a in Q4 for b in Q4})
        assert not any(v for f in g.values() for v in f.values())
        h = {}
        for a in Q4:
            for b in range(a, 4): h[a, b] = h[b, a] = r()
        e = E(h); assert any(v for f in e.values() for v in f.values())
        for b in Q4: assert not any(lin(*[(ETA[a], B(e[a, b], a)) for a in Q4]).values())
    print("2. lattice 3^4 modulo 27: the operator vanishes on every relabeling and its divergence is zero exactly, so it accepts only a conserved source")
    for k in (1, 2, 3, 4):
        M = 3**k; half = pow(2, -1, M); rho = 1; h = [(half if a == 0 else -half*ETA[a]) * rho % M for a in Q4]
        K = [0, 1, 2 % M, 1]; H = [[h[a] if a == b else 0 for b in Q4] for a in Q4]; k2 = sum(ETA[a]*K[a]**2 for a in Q4)
        got = [sum(c*v for c, v in zip((1, -1, 1, 1, -1), row)) % M for row in parts(K, H, M)]; want = [k2 % M if (a, b) == (0, 0) else 0 for a in Q4 for b in range(a, 4)]
        assert got == want and len(set(h)) == 1
    print("   point mass at rest, depths 1..4: the time part and the three space parts of the response are equal (gamma = 1)")


def signs():
    import numpy as np
    eta = np.diag(ETA).astype(float)
    def tensor(w, k):
        K = np.array([w, 0, 0, k]); prs = [(a, b) for a in Q4 for b in range(a, 4)]; M = np.zeros((10, 10))
        def E(h):
            k2 = K@eta@K; tr = np.trace(eta@h); V = K@eta@h; return k2*h - np.outer(K, V) - np.outer(V, K) + np.outer(K, K)*tr + eta*(K@eta@V) - eta*k2*tr
        bas = [(lambda e: (e + e.T)/2*(1 if a == b else 2))(np.eye(4)[[a]].T@np.eye(4)[[b]]) for a, b in prs]
        for j, u in enumerate(bas):
            for i, v in enumerate(bas): M[i, j] = np.sum((eta@v@eta)*E(u))
        src = np.array([v[0, 0] for v in bas]); return M, bas.index, src, prs.index((1, 2))
    def vector(w, k):
        K = np.array([w, 0, 0, k]); up = eta@K; k2 = K@eta@K; return k2*eta - np.outer(up, up), None, np.eye(4)[0], 1
    scalar = lambda w, k: (np.array([[w*w - k*k]]), None, np.array([1.]), 0)
    print("3. sign of the static energy of two like sources, after requiring the field's own waves to have positive energy")
    res = {}
    for name, Q in (("one component", scalar), ("vector", vector), ("tensor", tensor)):
        M, _, _, i = Q(1., 0.); s = np.sign(M[i, i])                               # L = s/2 f.M.f + f.J; a wave needs +w^2
        M, _, J, _ = Q(0., 1.); f = -s*np.linalg.pinv(M)@J; assert np.allclose(s*M@f + J, 0)
        U = -(s/2*f@M@f + f@J); res[name] = U; print(f"   {name:14s} energy {U:+.3f} / k^2:", "attract" if U < 0 else "repel")
    assert res["one component"] < 0 < res["vector"] and res["tensor"] < 0
    print("   light bending in units of the Newtonian value, 1 + gamma: one component 0, tensor 2")


if __name__ == "__main__":
    uniqueness(); lattice(); signs()
