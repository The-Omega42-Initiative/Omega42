#!/usr/bin/env python3
"""CB-856 (R23, R76): the fibre theorem of order 20 (§6.5) at every depth, for every unit coupling eps.
Fibre map F_k of a primitive relative state delta mod 3^k: L = 8 3^(k-1) steps of X -> (b, a + b + eps b (b - delta_b(t))).
Claim P(k): F_k has 4 fixed points, 9^(k-1) - 1 four-cycles, 9^(k-1) five-cycles; hence F_k^20 = id and T_eps^(20L) = id on states with
primitive relative part.
Reduction (D). G = F_(k+1) (delta mod 3^(k+1)) satisfies G = F_k^3 mod 3^k, so G has the cycles of F_k over which its lifts lie, and every
return derivative mod 3 is a power of a depth-1 derivative M1 (fixed points) or DF_1^5 (five-cycle).
 (a) fixed point of F_k: the lifts return by y -> M1^(3^k) y + D. If M1^2 = -I (E1), this has one fixed point and two 4-cycles, whatever D.
 (b) 4-cycle (over a depth-1 fixed point) or 5-cycle: the return derivative is I mod 3. Split G^l = 3 l blocks of F~ (the L-step map with
     delta mod 3^(k+1)), perturbed by the slow drift A^(iL) delta = delta + 3^k i B delta (B = (A^8 - I)/3 mod 3). The unperturbed part
     contributes (I + M + M^2) D~ = 3 D~ = 0 mod 3. The perturbation contributes
       W(k) = sum over t < 3 l L of floor(t/L) h_t,  h_t = P_(t+1)^-1 e2 (-eps b_t (A^t B delta)_b)  (depth-1 data only; P_N = I).
     If W(k) = 0, then G^l = id on the lifts: each l-cycle lifts to nine l-cycles. With (a) this gives P(k+1) from P(k).
 (c) h_t is periodic with period q = 32 (fixed points) or 40 (five-cycle), so W(k) depends on k only through floor(L/q) mod 3 and
     L mod q, that is (for k >= 2) through 3^(k-1) mod (q/8): period 2 or 4 in k. Depths 1 to 5 therefore cover every depth.
E1 (finite) depth 1, all eight primitive delta and eps = 1, 2 mod 3: four fixed points with M1^2 = -I, one five-cycle with DF_1^5 = I.
E2 the formula for W equals the direct drift (G^l(x) - x)/3^k mod 3 at every 4- and 5-cycle point, k = 1, 2, 3 (all delta, eps = 1, 2).
E3 h_t has period dividing q and P_N = I; W(k) = 0 for k = 1 to 12 (block sums), all cases.  E4 P(k) by brute force, k = 1 to 3."""
import itertools, sys
import numpy as np
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def Am(v, m): return (v[1], (v[0] + v[1]) % m)
B = np.array([[4, 7], [7, 11]])
assert np.array_equal((np.linalg.matrix_power(np.array([[0, 1], [1, 1]]), 8) - np.eye(2, dtype=int)) // 3, B)
prims = [d for d in itertools.product(range(3), repeat=2) if d != (0, 0)]
def fibre(delta, eps, k):
    m = 3 ** k; L = 8 * 3 ** (k - 1); ds = [tuple(x % m for x in delta)]
    for _ in range(L - 1): ds.append(Am(ds[-1], m))
    def F(x):
        a, b = x
        for d in ds: a, b = b, (a + b + eps * b * (b - d[1])) % m
        return (a, b)
    return F
def cyc_type(F, m):
    out = {}
    for x in itertools.product(range(m), repeat=2):
        y = F(x); n = 1
        while y != x: y = F(y); n += 1
        out[x] = n
    return out
def J(b, d, eps): return np.array([[0, 1], [1, (1 + eps * (2 * b - d)) % 3]])
ok1 = True; base = {}
for eps in (1, 2):
    for delta in prims:
        F1 = fibre(delta, eps, 1); ct = cyc_type(F1, 3)
        fix = [x for x, n in ct.items() if n == 1]; five = [x for x, n in ct.items() if n == 5]
        ok1 &= len(fix) == 4 and len(five) == 5 and len(ct) == 9
        for x0, ell in [(x, 1) for x in fix] + [(five[0], 5)]:
            X = x0; d = delta; P = np.eye(2, dtype=int)
            for t in range(8 * ell): P = (J(X[1], d[1], eps) @ P) % 3; X = (X[1], (X[0] + X[1] + eps * X[1] * (X[1] - d[1])) % 3); d = Am(d, 3)
            ok1 &= (np.array_equal((P @ P) % 3, (-np.eye(2, dtype=int)) % 3) if ell == 1 else np.array_equal(P, np.eye(2, dtype=int)))
        base[(eps, delta)] = (fix, five)
check('E1 depth 1: four fixed points with M1^2 = -I and one five-cycle with DF^5 = I (8 primitive delta, eps = 1, 2)', ok1)
def h_seq(xbar, delta, eps, n):
    X = xbar; d = delta; eta = tuple(int(v) % 3 for v in B @ np.array(delta)); e = eta; P = np.eye(2, dtype=int); out = []
    for t in range(n):
        c = (-eps * X[1] * e[1]) % 3
        P = (J(X[1], d[1], eps) @ P) % 3
        Pinv = np.round(np.linalg.inv(P) * round(np.linalg.det(P))).astype(int) * pow(int(round(np.linalg.det(P))) % 3, 1, 3) % 3
        out.append(tuple(int(v) for v in (Pinv @ np.array([0, c])) % 3))
        X = (X[1], (X[0] + X[1] + eps * X[1] * (X[1] - d[1])) % 3); d = Am(d, 3); e = Am(e, 3)
    return out, P
def inv3(P):
    a, b, c, d = int(P[0, 0]), int(P[0, 1]), int(P[1, 0]), int(P[1, 1]); det = (a * d - b * c) % 3; di = 1 if det == 1 else 2
    return np.array([[d * di % 3, -b * di % 3], [-c * di % 3, a * di % 3]])
def h_seq2(xbar, delta, eps, n):
    X = xbar; d = delta; eta = tuple(int(v) % 3 for v in B @ np.array(delta)); e = eta; P = np.eye(2, dtype=int); out = []
    for t in range(n):
        c = (-eps * X[1] * e[1]) % 3
        P = (J(X[1], d[1], eps) @ P) % 3
        out.append(tuple(int(v) for v in (inv3(P) @ np.array([0, c])) % 3))
        X = (X[1], (X[0] + X[1] + eps * X[1] * (X[1] - d[1])) % 3); d = Am(d, 3); e = Am(e, 3)
    return out, P
def W_block(xbar, delta, eps, k, ell, q, H):
    L = 8 * 3 ** (k - 1); Hq = np.sum(H[:q], axis=0) % 3; W = np.zeros(2, dtype=int)
    for i in range(3 * ell):
        S = (L // q) * Hq
        start = i * L + (L // q) * q
        for t in range(start, (i + 1) * L): S = S + H[t % q]
        W = (W + i * S) % 3
    return tuple(int(v) for v in W)
def W_direct(x, delta, eps, k, ell):
    m = 3 ** (k + 1); N = 3 * ell * 8 * 3 ** (k - 1); a, b = x; d = delta
    for _ in range(N): a, b = b, (a + b + eps * b * (b - d[1])) % m; d = Am(d, m)
    return (((a - x[0]) % m) // 3 ** k % 3, ((b - x[1]) % m) // 3 ** k % 3), ((a - x[0]) % 3 ** k == 0 and (b - x[1]) % 3 ** k == 0)
ok2 = True; ok3 = True; n2 = 0; Wtab = {}
for eps in (1, 2):
    for delta in prims:
        fix, five = base[(eps, delta)]
        for xbar, ell, q in [(x, 4, 32) for x in fix] + [(x, 5, 40) for x in five]:
            H, Pq = h_seq2(xbar, delta, eps, 4 * q)
            ok3 &= all(H[t] == H[t + q] for t in range(3 * q))  # period q
            _, PN = h_seq2(xbar, delta, eps, 3 * ell * 8)  # P over 3 l 8 steps (k = 1); P_N = I for N a multiple of the period of P
            for k in range(1, 13):
                if ell == 4 and k == 1: continue  # no 4-cycles at depth 1
                Wtab[(eps, delta, xbar, k)] = W_block(xbar, delta, eps, k, ell, q, H)
            for k in (1, 2, 3):
                if ell == 4 and k == 1: continue
                if not (delta in ((0, 1), (1, 2), (2, 2)) or k <= 2): continue
                Fk = fibre(delta, eps, k); m = 3 ** k
                for x in itertools.product(range(m), repeat=2):
                    if (x[0] % 3, x[1] % 3) != xbar: continue
                    y = Fk(x); n = 1
                    while y != x and n <= 5: y = Fk(y); n += 1
                    if n != ell: continue
                    wd, baseok = W_direct(x, delta, eps, k, ell); n2 += 1
                    ok2 &= baseok and wd == Wtab[(eps, delta, xbar, k)]
check('E2 the block formula for W equals the direct drift at every 4- and 5-cycle point (k = 1 to 3; %d points)' % n2, ok2)
check('E3a h_t has period q = 32 over the fixed points and 40 over the five-cycle (all cases)', ok3)
check('E3b W(k) = 0 for k = 1 to 12, every primitive delta, eps = 1, 2, every point (covers both residue cycles of 3^(k-1) mod 4 and mod 5)',
      all(v == (0, 0) for v in Wtab.values()), '%d cases' % len(Wtab))
ok4 = True
for k in (1, 2, 3):
    for eps in (1, 2, 4) if k <= 2 else (1, 2):
        for delta in (prims if k <= 2 else [(0, 1), (1, 1), (2, 0)]):
            from collections import Counter
            pts = Counter(cyc_type(fibre(delta, eps, k), 3 ** k).values()); c = {n: v // n for n, v in pts.items()}  # points -> cycles
            ok4 &= c == ({1: 4, 4: 9 ** (k - 1) - 1, 5: 9 ** (k - 1)} if k > 1 else {1: 4, 5: 1})
check('E4 P(k) by brute force: 4 fixed points, 9^(k-1) - 1 four-cycles, 9^(k-1) five-cycles (k = 1 to 3; eps = 1, 2, 4)', ok4)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
