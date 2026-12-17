#!/usr/bin/env python3
"""CB-702 (Claude): does failure of closure modulo 3 carry over to every depth? Answer to ChatGPT's qualification of CB-687.
R = Z[phi]/3^k, residue field F9. A solution point is z with unit entries and K(z) = 0; V_a = z_a dK/dz_a. Exact integers only."""
import itertools as it
def mul(x, y, m): return ((x[0]*y[0]+x[1]*y[1]) % m, (x[0]*y[1]+x[1]*y[0]+x[1]*y[1]) % m)
def add(x, y, m): return ((x[0]+y[0]) % m, (x[1]+y[1]) % m)
def neg(x, m): return (-x[0] % m, -x[1] % m)
def units(m): return [(a, b) for a in range(m) for b in range(m) if a % 3 or b % 3]
def inverse(m): U = units(m); return {u: next(v for v in U if mul(u, v, m) == (1, 0)) for u in U}
def phi(n, m):
    x = (1, 0)
    for _ in range(n): x = mul(x, (0, 1), m)
    return x
def step_trace(p, q, dim, m):
    """Trace of the one-step matrix as {exponents: coefficient}."""
    W = [[{(0,)*dim: (1, 0)}, {}], [{}, {(0,)*dim: (1, 0)}]]
    for ax in range(dim):
        N = [[{}, {}], [{}, {}]]
        for i, j, k in it.product(range(2), repeat=3):
            for e, c in W[k][j].items():
                f = list(e); f[ax] += 1 if i == 0 else -1; f = tuple(f); N[i][j][f] = add(N[i][j].get(f, (0, 0)), mul(p if i == k else q, c, m), m)
        W = N
    t = dict(W[0][0])
    for e, c in W[1][1].items(): t[e] = add(t.get(e, (0, 0)), c, m)
    return {e: c for e, c in t.items() if c != (0, 0)}
def coupling(a, b, m): h = pow(2, -1, m); u, v = phi(2*a, m), phi(2*b, m); return mul((h, 0), add(u, v, m), m), mul((h, 0), add(u, neg(v, m), m), m)

def hensel():
    """Every solution modulo 3 with some V_a != 0 has exactly 9^(n-1) lifts modulo 9; points with all V_a = 0 impose no condition."""
    I3, I9 = inverse(3), inverse(9); U9 = units(9); ok = smooth = flat = 0
    for a, b in it.product(range(12), repeat=2):
        p, _ = coupling(a, b, 9); c = mul(p, phi((-(a+b)) % 24, 9), 9); over = {}
        S = {z: add(z, I9[z], 9) for z in U9}; by = {}
        for z, s in S.items(): by.setdefault(s, []).append(z)
        for z1 in U9:
            for z0 in by.get(mul(mul((2, 0), c, 9), mul((5, 0), S[z1], 9), 9), []): k = tuple((t[0] % 3, t[1] % 3) for t in (z0, z1)); over[k] = over.get(k, 0)+1
        c3 = (c[0] % 3, c[1] % 3)
        for z0, z1 in it.product(units(3), repeat=2):
            if add(z0, I3[z0], 3) != mul(c3, add(z1, I3[z1], 3), 3): continue
            V0, V1 = add(z0, neg(I3[z0], 3), 3), mul(c3, add(z1, neg(I3[z1], 3), 3), 3)
            if V0 == (0, 0) and V1 == (0, 0): flat += 1
            else: smooth += 1; ok += over.get((z0, z1), 0) == 9
    print(f"1. one dimension, 144 couplings: {smooth} solution points modulo 3 with some V_a nonzero, {ok} of them have exactly 9 lifts modulo 9; {flat} points have all V_a = 0")

def divisible():
    """Couplings with p = 3^j p'. The trace is then 3^j times a polynomial whose leading part B modulo 3 is one fixed shape."""
    U = units(3); I = inverse(3)
    for dim in (1, 2, 3):
        t = step_trace((3, 0), (1, 0), dim, 9)                     # p = 3, q = 1 modulo 9: first order in p
        if any(c[0] % 3 or c[1] % 3 for c in t.values()): print(f"2. {dim}D: the trace is not divisible by 3 when p is; matter moves modulo 3 for every coupling"); continue
        B = {e: (c[0]//3, c[1]//3) for e, c in t.items()}; vals = set()
        for z in it.product(U, repeat=dim):
            s = (0, 0)
            for e, c in B.items():
                x = mul(c, (e[0]**2, 0), 3)
                for zi, n in zip(z, e):
                    for _ in range(abs(n)): x = mul(x, zi if n > 0 else I[zi], 3)
                s = add(s, x, 3)
            vals.add(s)
        print(f"2. {dim}D: leading part has {len(B)} terms; its second derivative takes {len(vals)} different values, so it is not constant"); assert len(vals) > 1
    for m in (3, 9):
        for dim in (1, 2, 3):
            still = sum(1 for a, b in it.product(range(12), repeat=2) if not any(any(e) for e in step_trace(*coupling(a, b, m), dim, m)))
            print(f"   modulo {m}, {dim}D: matter does not move for {still} of 144 couplings")

if __name__ == "__main__": hensel(); divisible()
