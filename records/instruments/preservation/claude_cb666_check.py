#!/usr/bin/env python3
"""CB-666 (Claude): independent check of CB-665 and the shortest two-reading aperture.
Model: y(t) is the first coordinate at time t; the impulse s enters between times 0 and 1.
Before: y(t) = F(t-1) a + F(t) b for t <= 0. After: y(t) = F(t-2) b + F(t-1) c for t >= 1, c = a + b + s.
Shares no code with cb665_temporal_aperture.py. Standard library only."""
from itertools import combinations, product


def F(n):
    a, b = 0, 1
    for _ in range(abs(n)):
        a, b = b, a + b
    return a if n >= 0 or n % 2 else -a


def simulated(a, b, s, m, lo, hi):
    y, p = {0: a % m, 1: b % m}, (a, b)
    for t in range(-1, lo - 1, -1):
        p = ((p[1] - p[0]) % m, p[0]); y[t] = p[0]
    y[2] = (a + b + s) % m
    for t in range(3, hi + 1):
        y[t] = (y[t-1] + y[t-2]) % m
    return y


def resolves(rows, m):
    """Do the linear readings determine s = c - a - b modulo m? (kernel test on all triples)"""
    return all((c - a - b) % m == 0 for a, b, c in product(range(m), repeat=3)
               if all((r[0]*a + r[1]*b + r[2]*c) % m == 0 for r in rows))


def row(t):
    return (F(t-1), F(t), 0) if t <= 0 else (0, F(t-2), F(t-1))


if __name__ == "__main__":
    for j in (1, 2, 3):
        m, z = 3**j, 4*3**(j-1)
        lo, hi = -2*z - 2, 2*z + 2
        for a, b, s in product(range(m), repeat=3) if j < 3 else ((1, 5, 7), (26, 4, 13), (9, 3, 18)):
            y = simulated(a, b, s, m, lo, hi)
            c = a + b + s
            assert all(y[t] == sum(u*v for u, v in zip(row(t), (a, b, c))) % m for t in y)
            assert (y[2] - y[2 - 2*z]) % m == s % m                      # CB-665: one full period
            assert (y[2] + y[2 - z]) % m == s % m                        # half a period, opposite sign
        limit = z + 3 if j < 3 else z
        ok = {(n, t) for n in range(0, limit + 1) for t in range(1, limit + 2) if n + t <= limit and resolves([row(-n), row(t)], m)}
        spans = sorted({n + t for n, t in ok})
        assert not any(resolves([row(t)], m) for t in range(-z, z + 1))
        assert not resolves([row(0), row(-1)], m) and not resolves([row(1), row(2)], m)
        print(f"modulo {m}: period {2*z}; spans of working two-reading pairs up to {limit}: {spans}; shortest {spans[0]}; pairs at that span: {sum(n + t == spans[0] for n, t in ok)}")
    # fault bound: consecutive positions 0, 1, 2 need d readings of each; aligned blocks need d per side
    for m, (e, r) in product((3,), ((0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (2, 1))):
        d = 2*e + r + 1
        def distance(counts, word):
            W = {}
            for x in product(range(m), repeat=3):
                W[x] = word(x)
            return min(sum(n for n, u, v in zip(counts, W[x], W[y]) if u != v) for x, y in combinations(W, 2)
                       if (x[2] - x[0] - x[1] - y[2] + y[0] + y[1]) % m)
        best3 = min(sum(k) for k in product(range(1, d + 2), repeat=3) if distance(k, lambda x: x) >= d)
        best2 = min(sum(k) for k in product(range(1, d + 2), repeat=2) if distance(k, lambda x: ((x[0] + x[1]) % m, x[2])) >= d)
        print(f"e={e} r={r}: fewest readings, positions 0,1,2: {best3} (3d = {3*d}); aligned pair: {best2} (2d = {2*d})")
