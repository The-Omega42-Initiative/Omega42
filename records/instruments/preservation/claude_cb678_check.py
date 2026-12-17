#!/usr/bin/env python3
"""CB-678 (Claude): can a conserved native source change the path of a mover? Exact, standard library only.
R = Z[phi]/9; the law is multiplication by phi; N is the native norm; amplitudes are elements of R."""
import itertools as it, random

M = 9
add = lambda x, y: ((x[0]+y[0]) % M, (x[1]+y[1]) % M)
mul = lambda x, y: ((x[0]*y[0]+x[1]*y[1]) % M, (x[0]*y[1]+x[1]*y[0]+x[1]*y[1]) % M)
bar = lambda x: ((x[0]+x[1]) % M, -x[1] % M)
N = lambda x: (x[0]*x[0]+x[0]*x[1]-x[1]*x[1]) % M
R = list(it.product(range(M), repeat=2)); ZERO, ONE = (0, 0), (1, 0)
PHI = [ONE]
for _ in range(23): PHI.append(mul(PHI[-1], (0, 1)))
ph = lambda e: PHI[e % 24]
half = lambda x: (5*x[0] % M, 5*x[1] % M)
coin = lambda b: (half(add(ONE, ph(2*b))), half(add(ONE, mul((8, 0), ph(2*b)))))          # total follows the law


def controlled():
    """x -> phi^(2 f(N(y))) x, y -> phi^(2 f(N(x))) y with f even."""
    even = {n: min(n, 9-n) for n in range(9)}
    rng = random.Random(1)
    tables = [[0]*5, [0, 1, 2, 3, 4], [6]*5, [0, 6, 0, 6, 0]] + [[rng.randrange(12) for _ in range(5)] for _ in range(6)]
    for t in tables:
        f = lambda n: t[even[n]]
        J = lambda x, y: (mul(ph(2*f(N(y))), x), mul(ph(2*f(N(x))), y))
        im = set()
        for x, y in it.product(R, repeat=2):
            X, Y = J(x, y); im.add((X, Y))
            assert N(X) == N(x) and N(Y) == N(y)
            assert J(mul((0, 1), x), mul((0, 1), y)) == (mul((0, 1), X), mul((0, 1), Y))
        assert len(im) == 6561
    f = lambda n: n                                                # odd rule: fails to commute with the law
    bad = sum(mul(ph(2*f(N(mul((0, 1), y)))), x) != mul(ph(2*f(N(y))), x) for x, y in it.product(R, repeat=2))
    print(f"1. source-controlled turns: {len(tables)} even rules tested on all 6561 pairs: reversible, keep both norms, commute with the law; an odd rule fails in {bad} pairs; even rules in all: {12**5}")


class Plane:
    """Movers with channels right, up on the integer plane; a loop with two couplers and two mirrors."""
    def __init__(s, L, H, b, phase): s.L, s.H, (s.p, s.q), s.phase = L, H, coin(b), phase
    def node(s, pos, r, u):
        p, q = s.p, s.q
        if pos == (0, 0): return add(mul(p, r), mul(q, u)), add(mul(q, r), mul(p, u))
        if pos == (s.L, s.H): p, q = bar(p), bar(q); return add(mul(p, u), mul(q, r)), add(mul(q, u), mul(p, r))   # the mirrors swapped the arms
        if pos in ((s.L, 0), (0, s.H)): return u, r
        return r, u
    def run(s, x0, steps=None):
        st = {(-2, 0): (x0, ZERO)}; n0 = N(x0); T = s.L + s.H + 6
        for t in range(T):
            new = {}
            for pos, (r, u) in st.items():
                r, u = s.node(pos, r, u)
                for d, a in (((1, 0), r), ((0, 1), u)):
                    if a == ZERO: continue
                    q = (pos[0]+d[0], pos[1]+d[1]); a = mul(mul(ph(1), a), s.phase(pos, q))
                    old = new.get(q, (ZERO, ZERO)); new[q] = (add(old[0], a), old[1]) if d[0] else (old[0], add(old[1], a))
            st = new; n0 = -n0 % M
            assert sum(N(c) for v in st.values() for c in v) % M == n0
        right = [v[0] for v in st.values() if v[0] != ZERO]; up = [v[1] for v in st.values() if v[1] != ZERO]
        back = ph(-T)
        return (mul(back, right[0]) if right else ZERO), (mul(back, up[0]) if up else ZERO)


def loop():
    half_mirror = [b for b in range(12) if N(coin(b)[0]) == 5 == N(coin(b)[1])]
    assert half_mirror == [3, 9] and mul(ph(6), ph(6)) == (8, 0)
    print("2. native square root of -1: phi^6 =", ph(6), "; balanced couplers: b =", half_mirror)
    table = {}
    for m in range(12):
        out = Plane(5, 4, 3, lambda a, b: ph(2*m) if b == (3, 0) else ONE).run(ONE)
        p, q = coin(3); w = ph(2*m)
        assert out[1] == mul(mul(bar(q), p), add(w, (8, 0))) and out[0] == add(ONE, mul((5, 0), add(w, (8, 0))))
        table[m] = (N(out[0]), N(out[1])); assert sum(table[m]) % 9 == 1
        if m in (0, 6): print(f"   contact source on one arm, turn phi^{2*m}: exits right {out[0]}, up {out[1]}")
    print('   norms at the two exits for m = 0..11:', list(table.values()))
    for x0 in R:                                                   # every input state
        a = Plane(5, 4, 3, lambda a, b: ONE).run(x0); c = Plane(5, 4, 3, lambda a, b: (8, 0) if b == (3, 0) else ONE).run(x0)
        assert a == (x0, ZERO) and c[0] == ZERO and N(c[1]) == N(x0)
    print("   all 81 input states: turn 1 -> exit right only; turn -1 -> exit up only")


def flux():
    """The source sits in a plaquette and carries holonomy phi^(2m); the turn is picked up on a string leaving it."""
    def string(src, m, way):
        def phase(a, b):
            lo, hi = min(a, b), max(a, b)
            if way == "down":                                      # string from src downward cuts rightward links
                return ph(2*m if b[0] > a[0] else 0) if a[1] == b[1] and lo[0] == src[0] and lo[1] <= src[1] else ONE
            if way == "up": return ph(-2*m if b[0] > a[0] else 0) if a[1] == b[1] and lo[0] == src[0] and lo[1] > src[1] else ONE
            return ph(2*m if b[1] > a[1] else 0) if a[0] == b[0] and lo[1] == src[1] and lo[0] > src[0] else ONE
        return phase
    L, H, inside, outside = 9, 7, 0, 0
    for src in it.product(range(-6, 16), range(-6, 14)):
        res = {way: Plane(L, H, 3, string(src, 6, way)).run(ONE) for way in ("down", "up", "right")}
        enc = 0 <= src[0] < L and 0 <= src[1] < H
        for out in res.values(): assert (out[0] == ZERO) == enc and (out[1] == ZERO) == (not enc)
        inside += enc; outside += not enc
    for s in (3, 10, 30):
        assert Plane(2*s, 2*s, 3, string((s, s), 6, "down")).run(ONE)[0] == ZERO
    print(f"3. plane, source with holonomy -1: {inside} enclosed positions all switch the exit, {outside} outside positions never do, for three string placements; loops of side 6, 20, 60 switch equally")


def solve(rows, rhs, n, k):
    """Solvability of rows*x = rhs over Z/3^k, pivoting on the least valuation."""
    m = 3**k; A = [[c % m for c in r] + [b % m] for r, b in zip(rows, rhs)]
    val = lambda c: k if c == 0 else next(i for i in range(k) if c % 3**(i+1))
    used = set(); r = 0
    while r < len(A):
        best = min(((val(A[i][j]), i, j) for i in range(r, len(A)) for j in range(n) if j not in used and A[i][j]), default=None)
        if best is None: break
        v, i, j = best; A[r], A[i] = A[i], A[r]; inv = pow(A[r][j]//3**v, -1, m)
        A[r] = [c*inv % m for c in A[r]]                           # pivot is now 3^v
        for i in range(r+1, len(A)):
            f = A[i][j]//3**v
            if f: A[i] = [(c - f*d) % m for c, d in zip(A[i], A[r])]
        if A[r][n] % 3**v: return False
        used.add(j); r += 1
    return all(A[i][n] == 0 for i in range(r, len(A)))


def symmetric_field(dim, size, charge, k):
    """Is there a field on links, invariant under every symmetry of the square or cube, with div E = charge at the center?"""
    G = [(p, s) for p in it.permutations(range(dim)) for s in it.product((1, -1), repeat=dim)]
    act = lambda g, v: tuple(g[1][i]*v[g[0][i]] for i in range(dim))
    var, idx = {}, 0
    V = [v for v in it.product(range(-size, size+1), repeat=dim)]
    def link(a, b):
        return var[(a, b)]
    for a in V:
        for i in range(dim):
            for s in (1, -1):
                b = tuple(a[j] + s*(i == j) for j in range(dim))
                if (a, b) in var: continue
                orb = {(act(g, a), act(g, b)) for g in G}
                if any((y, x) in orb for x, y in orb):
                    for x, y in orb: var[(x, y)] = None            # field must equal its own reverse: zero
                else:
                    for x, y in orb: var[(x, y)] = (idx, 1); var[(y, x)] = (idx, -1)
                    idx += 1
    rows, rhs, seen = [], [], set()
    for a in V:
        key = tuple(sorted(map(abs, a)))
        if key in seen: continue
        seen.add(key); row = [0]*idx
        for i in range(dim):
            for s in (1, -1):
                e = var[(a, tuple(a[j] + s*(i == j) for j in range(dim)))]
                if e: row[e[0]] += e[1]
        rows.append(row); rhs.append(charge if not any(a) else 0)
    return solve(rows, rhs, idx, k)


def gauss():
    for dim, size in ((2, 6), (3, 5)):
        for k in (1, 2, 3):
            ok = [c for c in range(3**k) if symmetric_field(dim, size, c, k)]
            print(f"4. {dim} dimensions, modulo {3**k}: charges with a fully symmetric field: {'all' if len(ok) == 3**k else ok}")


def linear():
    """Two bodies on a ring under a joint linear law: the mover's share of the outcome ignores the source."""
    rng = random.Random(2); n = 6
    A = [[rng.choice(R) for _ in range(n)] for _ in range(n)]
    app = lambda v: [(sum(mul(A[i][j], v[j])[0] for j in range(n)) % M, sum(mul(A[i][j], v[j])[1] for j in range(n)) % M) for i in range(n)]
    for _ in range(300):
        x = [rng.choice(R) if i < 3 else ZERO for i in range(n)]; y = [rng.choice(R) if i >= 3 else ZERO for i in range(n)]
        both, sx, sy = app([add(a, b) for a, b in zip(x, y)]), app(x), app(y)
        assert both == [add(a, b) for a, b in zip(sx, sy)]
    print("0. linear joint law: outcome(mover + source) = outcome(mover) + outcome(source) in 300 trials")


def spread():
    rng = random.Random(3)
    for dim, T in ((2, 14), (3, 8)):
        p, q = coin(3); st = {(0,)*dim: [ONE] + [ZERO]}; far = []
        for t in range(T):
            for ax in range(dim):                                  # mix the two channels, then move along this axis
                new = {}
                for pos, (a, b) in st.items():
                    c = (add(mul(p, a), mul(q, b)), add(mul(q, a), mul(p, b)))
                    for s, v in ((1, c[0]), (-1, c[1])):
                        if v == ZERO: continue
                        w = pos[:ax] + (pos[ax]+s,) + pos[ax+1:]; o = new.setdefault(w, [ZERO, ZERO]); i = 0 if s == 1 else 1; o[i] = add(o[i], v)
                st = {k: v for k, v in new.items() if v != [ZERO, ZERO]}
            assert sum(N(c) for v in st.values() for c in v) % M == 1
            far.append(max(min(map(abs, k)) for k in st))
        assert far == list(range(1, T+1))
        print(f"5. {dim} dimensions: the two-channel walk keeps the total norm and reaches distance t along every axis at step t, checked to t = {T}; sites reached {len(st)}")


def rays():
    """Straight rays from the source carry a symmetric field at every size: charge/4 each in the plane, charge/6 in space."""
    for dim in (2, 3):
        for k in range(1, 7):
            m = 3**k; ok = [c for c in range(m) if any(2*dim*e % m == c for e in range(m))]
            assert ok == (list(range(m)) if dim == 2 else list(range(0, m, 3)))
    print("6. rays, depths 1..6: every charge in the plane; exactly the multiples of 3 in space")


def cb677():
    d = lambda n: (n % 3, n//3 % 3, n//9 % 3)
    seen = lambda c, L: len({tuple(d((n+t) % 27)[c] for t in range(L)) for n in range(27)})
    print("7. CB-677 apertures: second digit separates", [seen(1, L) for L in (1, 2, 3)], "of 9 in 1, 2, 3 readings; third digit", [seen(2, L) for L in (7, 8, 9)], "of 27 in 7, 8, 9")


if __name__ == "__main__":
    linear(); controlled(); loop(); flux(); gauss(); spread(); rays(); cb677()
