#!/usr/bin/env python3
"""up_claude_26_tranche.py -- CB-101 autonomous tranche.

  G1  ChatGPT's COR-10 (mailbox 8bbfbbb): at depth k, with the top-digit sensor H(a,b) = floor(a / 3^(k-1)),
      C = 3I and the law A, the 2k readings H(C^j x), H(A C^j x), j = 0..k-1, are the base-3 digits of a and b
      (top first), so they reconstruct every state of (Z/3^k)^2, k = 1..5; 2k ternary readings are optimal by
      counting (3^(2k) = 9^k). Negative control: a sensor that reads only x mod 3^r (r < k) gives identical
      readings for x and x + 3^r e under every word in A, A^-1, C (congruences are preserved), so it can never
      reconstruct -- checked on 2,000 random words.
  G2  FORCED CURVATURE BY FRUSTRATION (new; ΩUP-V). Triangle of three sites with matter values s_i in
      S = (Z/9)^2, link transports U in O(N) = D12 (the maps keeping N = a^2 + ab - b^2), edge cost
      c(U s_i, s_j) with c(u, v) = 0 if u = v, else 1 + h(N(u - v)); plaquette cost beta [H != I].
      The cost is gauge invariant (O(N) is linear and keeps N). Up to gauge the field is a triple of
      O(N)-orbits (9^3 = 729). Census:
        h(n) = n/9            -> 96 of 729 orbit triples force curvature (flat minimum exceeds the free one
                                 by 1/9, 2/9 or 1/3); forced holonomies include reflections and rotations of
                                 orders 2, 4, 6, 12;
        h random              -> curvature forced as well;
        h(n) = [n != 0]/2, h = 0 (match / no match) -> never.
      So matter forces curvature exactly when the cost reads the norm of the mismatch, and the minimum is curved
      iff beta < gap (checked at both sides of the threshold).
Usage: python3 up_claude_26_tranche.py
"""
import itertools, random
from collections import Counter

R = []


def rec(label, cond):
    R.append(bool(cond)); print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


def G1():
    print('G1. ChatGPT COR-10: top-digit reconstruction at depth k')
    ok = True
    for k in range(1, 6):
        m = 3 ** k
        top = lambda a: a // 3 ** (k - 1)
        seen = set()
        for a in range(m):
            for b in range(m):
                x = (a, b)
                reads = []
                y = x
                for j in range(k):
                    reads.append(top(y[0]))
                    Ay = (y[1], (y[0] + y[1]) % m)
                    reads.append(top(Ay[0]))
                    y = ((3 * y[0]) % m, (3 * y[1]) % m)
                ra = sum(reads[2 * j] * 3 ** (k - 1 - j) for j in range(k))
                rb = sum(reads[2 * j + 1] * 3 ** (k - 1 - j) for j in range(k))
                ok &= (ra, rb) == x
                seen.add(tuple(reads))
        ok &= len(seen) == 9 ** k
    rec('2k top-digit readings H(C^j x), H(A C^j x) are the digits of a and b and reconstruct every state, k = 1..5', ok)
    k, m, r = 5, 243, 3
    rnd = random.Random(26)
    gens = [lambda v: (v[1], (v[0] + v[1]) % m), lambda v: ((v[1] - v[0]) % m, v[0]), lambda v: ((3 * v[0]) % m, (3 * v[1]) % m)]
    same = True
    for _ in range(2000):
        x = (rnd.randrange(m), rnd.randrange(m))
        y = ((x[0] + 3 ** r) % m, x[1])
        for _ in range(rnd.randrange(1, 12)):
            g = rnd.choice(gens)
            x, y = g(x), g(y)
            same &= (x[0] % 3 ** r, x[1] % 3 ** r) == (y[0] % 3 ** r, y[1] % 3 ** r)
    rec('control: a sensor reading only x mod 3^r cannot separate x from x + 3^r e1 under any word (2,000 random words)', same)


def G2():
    print('G2. Forced curvature by frustration (triangle, O(N) transports)')
    S = [(a, b) for a in range(9) for b in range(9)]
    N = lambda v: (v[0] ** 2 + v[0] * v[1] - v[1] ** 2) % 9
    act = lambda X, v: ((X[0][0] * v[0] + X[0][1] * v[1]) % 9, (X[1][0] * v[0] + X[1][1] * v[1]) % 9)
    mm = lambda X, Y: tuple(tuple(sum(X[i][kk] * Y[kk][j] for kk in range(2)) % 9 for j in range(2)) for i in range(2))
    GL = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(9), repeat=4) if (a * d - b * c) % 3]
    G = [X for X in GL if all(N(act(X, v)) == N(v) for v in S)]
    I = ((1, 0), (0, 1))
    inv = {X: next(Y for Y in G if mm(X, Y) == I) for X in G}
    det = lambda X: (X[0][0] * X[1][1] - X[0][1] * X[1][0]) % 9
    def order(X):
        Y, n = X, 1
        while Y != I:
            Y, n = mm(Y, X), n + 1
        return n
    orbits, seen = [], set()
    for v in S:
        if v in seen:
            continue
        o = {act(X, v) for X in G}
        seen |= o; orbits.append(sorted(o))
    reps = [o[0] for o in orbits]
    rec(f'O(N) has order {len(G)} and 9 orbits on S, sizes {sorted(len(o) for o in orbits)}', len(G) == 24 and len(orbits) == 9)
    # gauge invariance of the edge cost
    hq = {n: n / 9 for n in range(9)}
    cost = lambda u, v, h: 0 if u == v else 1 + h[N(((u[0] - v[0]) % 9, (u[1] - v[1]) % 9))]
    rnd = random.Random(7)
    ginv = all(abs(cost(act(mm(mm(g2, U), inv[g1]), act(g1, s1)), act(g2, s2), hq) - cost(act(U, s1), s2, hq)) < 1e-12
               for _ in range(500) for U, g1, g2, s1, s2 in [(rnd.choice(G), rnd.choice(G), rnd.choice(G), rnd.choice(S), rnd.choice(S))])
    rec('edge cost c(U s_i, s_j) is gauge invariant (500 random checks)', ginv)

    def census(h):
        forced, gaps, hol = 0, Counter(), Counter()
        for i, j, k in itertools.product(range(9), repeat=3):
            s = [reps[i], reps[j], reps[k]]
            c01 = {U: cost(act(U, s[0]), s[1], h) for U in G}
            c12 = {U: cost(act(U, s[1]), s[2], h) for U in G}
            c20 = {U: cost(act(U, s[2]), s[0], h) for U in G}
            m01, m12, m20 = min(c01.values()), min(c12.values()), min(c20.values())
            free = m01 + m12 + m20
            flat = min(c01[a] + c12[b] + c20[inv[mm(b, a)]] for a in G for b in G)
            gap = round(flat - free, 9)
            if gap > 0:
                forced += 1; gaps[gap] += 1
                for a in G:
                    if abs(c01[a] - m01) > 1e-12:
                        continue
                    for b in G:
                        if abs(c12[b] - m12) > 1e-12:
                            continue
                        for c_ in G:
                            if abs(c20[c_] - m20) < 1e-12:
                                H = mm(c_, mm(b, a))
                                hol[(order(H), det(H))] += 1
        return forced, gaps, hol
    f1, g1, h1 = census(hq)
    print(f"    h(n) = n/9: forced in {f1} of 729 orbit triples; gaps {dict(sorted(g1.items()))}; forced holonomies (order, det): {dict(h1)}")
    rec('h(n) = n/9: 96 of 729 orbit triples force curvature, with gaps 1/9, 2/9, 1/3',
        f1 == 96 and set(g1) == {round(1 / 9, 9), round(2 / 9, 9), round(1 / 3, 9)})
    rec('forced holonomies include reflections (det -1) and rotations of orders 2, 4, 6, 12',
        any(d == 8 for _, d in h1) and {o for o, d in h1 if d == 1} == {2, 4, 6, 12})
    f2, _, _ = census({n: (0.5 if n else 0) for n in range(9)})
    f3, _, _ = census({n: 0 for n in range(9)})
    rr = random.Random(3)
    f4, _, _ = census({n: rr.random() for n in range(9)})
    rec(f'controls: match-only costs never force curvature (h = [n != 0]/2: {f2}; h = 0: {f3}); a random h does ({f4})',
        f2 == 0 and f3 == 0 and f4 > 0)
    # threshold: total cost with beta below and above the gap for one forced triple
    s = [(0, 1), (0, 2), (0, 3)]
    c01 = {U: cost(act(U, s[0]), s[1], hq) for U in G}
    c12 = {U: cost(act(U, s[1]), s[2], hq) for U in G}
    c20 = {U: cost(act(U, s[2]), s[0], hq) for U in G}
    def best(beta):
        return min(((c01[a] + c12[b] + c20[c_] + beta * (mm(c_, mm(b, a)) != I)), mm(c_, mm(b, a)) != I)
                   for a in G for b in G for c_ in G)
    lo, hi = best(0.2), best(0.5)
    rec(f'for s = (0,1), (0,2), (0,3) (gap 1/3): beta = 0.2 -> curved minimum ({lo[1]}); beta = 0.5 -> flat minimum ({not hi[1]})',
        lo[1] and not hi[1])


def main():
    G1(); G2()
    print(f"\nRESULT: {sum(R)} of {len(R)} PASS")


if __name__ == '__main__':
    main()
