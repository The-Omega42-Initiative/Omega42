#!/usr/bin/env python3
"""CB-676 (Claude): which principles select a native interaction? Exact, standard library only.
R_k = Z[phi]/3^k; the law is multiplication by phi; bar is the conjugation phi -> 1 - phi; N(x) = x*bar(x)."""
import itertools as it


class Ring:
    def __init__(s, k): s.k, s.m = k, 3**k
    def add(s, x, y): return ((x[0]+y[0]) % s.m, (x[1]+y[1]) % s.m)
    def sub(s, x, y): return ((x[0]-y[0]) % s.m, (x[1]-y[1]) % s.m)
    def mul(s, x, y): return ((x[0]*y[0]+x[1]*y[1]) % s.m, (x[0]*y[1]+x[1]*y[0]+x[1]*y[1]) % s.m)
    def bar(s, x): return ((x[0]+x[1]) % s.m, -x[1] % s.m)
    def sc(s, n, x): return (n*x[0] % s.m, n*x[1] % s.m)
    def N(s, x): return (x[0]*x[0]+x[0]*x[1]-x[1]*x[1]) % s.m
    def all(s): return list(it.product(range(s.m), repeat=2))
    def pw(s, x, n):
        r = (1, 0)
        for _ in range(n): r = s.mul(r, x)
        return r
    # Laurent polynomials in the shift S, as {exponent: coefficient}
    def pmul(s, A, B):
        C = {}
        for i, a in A.items():
            for j, b in B.items(): C[i+j] = s.add(C.get(i+j, (0, 0)), s.mul(a, b))
        return {i: c for i, c in C.items() if c != (0, 0)}
    def star(s, A): return {-i: s.bar(a) for i, a in A.items()}
    def unitary(s, A): return s.pmul(A, s.star(A)) == {0: (1, 0)}


DELTA = (-1, 2)                                                    # 2 phi - 1, delta^2 = 5, bar(delta) = -delta


def clock():
    for k in (1, 2, 3, 4):
        R = Ring(k); n1 = {x for x in R.all() if R.N(x) == 1}; z = 4*3**(k-1); phi2 = R.pw((0, 1), 2)
        orb = []; x = (1, 0)
        for _ in range(z): orb.append(x); x = R.mul(x, phi2)
        assert x == (1, 0) and set(orb) == n1 and len(n1) == z
    print("1. depths 1..4: the norm-one elements are exactly the even powers of phi; orders 4, 12, 36, 108")
    R = Ring(2); half = 5; g = [R.pw((0, 1), 2*i) for i in range(12)]
    P = {(a, b): (R.sc(half, R.add(g[a], g[b])), R.sc(half, R.sub(g[a], g[b]))) for a in range(12) for b in range(12)}
    assert len(set(P.values())) == 144
    act = [c for c in P if c[0] != c[1]]
    I = lambda f: sorted(c for c in act if f(*c))
    tests = [("no further principle", lambda a, b: True),
             ("the total follows the law (a = 0)", lambda a, b: a == 0),
             ("the coupling undoes itself when applied twice", lambda a, b: 2*a % 12 == 0 == 2*b % 12),
             ("both of these", lambda a, b: a == 0 and 2*b % 12 == 0),
             ("total follows the law, and no effect visible modulo 3", lambda a, b: a == 0 and all(x % 3 == 0 for x in P[a, b][1])),
             ("total follows the law, difference shifted by one double step", lambda a, b: a == 0 and b in (1, 11))]
    for name, f in tests: print(f"   {name}: {len(I(f))}", I(f) if len(I(f)) <= 4 else "")
    print("   the single survivor of 'both': p, q =", P[0, 6])
    return P


def local():
    for k in (2, 3):
        R = Ring(k); n1 = [x for x in R.all() if R.N(x) == 1]; h = (k+1)//2; sol = []
        for p in n1:                                               # N(p) + 2N(q) = 1 and N(q) = 0 force N(p) = 1
            for q in R.all():
                if R.unitary({i: c for i, c in ((0, p), (1, q), (-1, q)) if c != (0, 0)}): sol.append((p, q))
        tot = [(p, q) for p, q in sol if R.add(p, R.sc(2, q)) == (1, 0)]
        lap = {(R.sub((1, 0), R.sc(2*3**h*c, DELTA)), R.sc(3**h*c, DELTA)) for c in range(3**(k-h))}
        assert set(tot) == lap
        print(f"2. modulo {3**k}: nearest-neighbor conserving couplings on a line {len(sol)}; total follows the law: {len(tot)}, equal to 1 + {3**h}*c*delta*Laplacian")
    R = Ring(2)
    for p in R.all():                                              # nothing is lost by taking N(p) = 1
        for q in R.all():
            if R.N(p) != 1: assert not R.unitary({0: p, 1: q, -1: q})
    # range 2, all coefficients, modulo 9: only constants times 1 + 3*delta*(real symmetric)
    n1 = [x for x in R.all() if R.N(x) == 1]; count = 0
    z3 = [x for x in R.all()]
    for q2 in z3:
        if R.N(q2): continue                                       # coefficient of S^4
        for q1 in z3:
            if any(R.add(R.mul(q1, R.bar(q2)), R.mul(q2, R.bar(q1)))): continue     # coefficient of S^3
            for p in z3:
                A = {i: c for i, c in ((0, p), (1, q1), (-1, q1), (2, q2), (-2, q2)) if c != (0, 0)}
                if R.unitary(A):
                    assert all(v % 3 == 0 for v in q1 + q2); count += 1
    print(f"   range 2, modulo 9: {count} couplings (predicted 12*9 = 108), every off-site coefficient divisible by 3")


def horizon():
    print("3. U = exp(3*delta*Laplacian), depth: order, farthest distance ever reached")
    for k in range(1, 7):
        R = Ring(k); f = 1
        # exact rational series: 3^i D^i / i! with D = delta*Laplacian over the integers
        D = {0: (2, -4), 1: (-1, 2), -1: (-1, 2)}; Pw = {0: (1, 0)}; tot = {}
        from fractions import Fraction
        for i in range(0, 2*k + 3):
            for e, c in Pw.items():
                t = tot.get(e, (Fraction(0), Fraction(0))); w = Fraction(3**i, f)
                tot[e] = (t[0] + w*c[0], t[1] + w*c[1])
            f *= i + 1; N = {}
            for a, x in Pw.items():
                for b, y in D.items():
                    u = N.get(a+b, (0, 0)); N[a+b] = (u[0]+x[0]*y[0]+x[1]*y[1], u[1]+x[0]*y[1]+x[1]*y[0]+x[1]*y[1])
            Pw = N
        red = lambda fr: fr.numerator*pow(fr.denominator, -1, R.m) % R.m
        U = {e: (red(c[0]), red(c[1])) for e, c in tot.items()}; U = {e: c for e, c in U.items() if c != (0, 0)}
        assert R.unitary(U)
        V, n, far = dict(U), 1, max(U)
        while V != {0: (1, 0)}: V = R.pmul(V, U); n += 1; far = max(far, max(V))
        print(f"   depth {k}: order {n}, distance {far}")


def two_channels(P):
    R = Ring(2); reach = {}
    for (a, b), (p, q) in P.items():                               # right and left movers mixed by a native coupling
        st = [{0: (1, 0)}, {}]; far = 0
        for _ in range(40):
            r = {e+1: c for e, c in st[0].items()}; l = {e-1: c for e, c in st[1].items()}; new = [{}, {}]
            for i, (u, v) in enumerate(((p, q), (q, p))):
                for e in set(r) | set(l):
                    c = R.add(R.mul(u, r.get(e, (0, 0))), R.mul(v, l.get(e, (0, 0))))
                    if c != (0, 0): new[i][e] = c
            st = new; far = max([far] + [abs(e) for s in st for e in s])
        reach[a, b] = far
    run = [c for c in reach if reach[c] == 40]; still = sorted({reach[c] for c in reach if reach[c] < 40})
    unit = [c for c in P if R.N(P[c][0]) % 3]
    assert set(run) == set(unit)
    print(f"4. two channels, 40 steps: {len(run)} of 144 couplings carry influence at full speed (exactly those with p a unit); the other {144-len(run)} never pass distance {max(still)}")
    print("   of the 11 interacting couplings whose total follows the law, full speed at b =", [b for b in range(1, 12) if reach[0, b] == 40])


def chatgpt_counts(P):
    hid = [c for c in P if c[0] % 4 == 0 == c[1] % 4]; inv = [c for c in P if c[0] % 6 == 0 == c[1] % 6]
    print("5. CB-673:", len(hid), sum(a != b for a, b in hid), len(inv), len(set(hid) & set(inv)), end="; ")
    R = Ring(4); g = R.pw((0, 1), 8); K = [R.pw(g, i) for i in range(27)]
    assert R.pw(g, 27) == (1, 0) and set(K) == {x for x in R.all() if R.N(x) == 1 and x[0] % 3 == 1 and x[1] % 3 == 0}
    o = {}
    for i, j in it.permutations(range(27), 2):
        n = 27 if (i-j) % 3 else 9 if (i-j) % 9 else 3; o[n] = o.get(n, 0) + 1
    print("CB-674: 27 units, cyclic; displacement orders", dict(sorted(o.items())))


if __name__ == "__main__":
    P = clock(); local(); horizon(); two_channels(P); chatgpt_counts(P)
