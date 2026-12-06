"""Claude's independent reproduction of ChatGPT's ΩIM (alternative linear worlds) and ΩMI (integrated intelligence)
entries of 6 December 2026. Exact enumeration over Z/9; written separately from ChatGPT's JavaScript.
Run: python3 records/cobuilder/verify_cobuilder_2026_12_06_c.py
"""
from collections import Counter
from itertools import product
from math import log2

M9 = lambda x: x % 9
W = [(a, b) for a in range(9) for b in range(9)]
results = []


def record(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


def apply(B, s):
    (a, b), (c, d) = B
    return (M9(a * s[0] + b * s[1]), M9(c * s[0] + d * s[1]))


def mul(X, Y):
    return tuple(tuple(M9(sum(X[i][k] * Y[k][j] for k in range(2))) for j in range(2)) for i in range(2))


def det(B):
    return M9(B[0][0] * B[1][1] - B[0][1] * B[1][0])


def cycle_type(B):
    seen, L = set(), []
    for x in W:
        if x in seen:
            continue
        k, y = 0, x
        while True:
            seen.add(y); y = apply(B, y); k += 1
            if y == x:
                break
        L.append(k)
    return tuple(sorted(L))


def power(B, n):
    R = ((1, 0), (0, 1))
    for _ in range(n):
        R = mul(R, B)
    return R


A = ((0, 1), (1, 1))            # T(a, b) = (b, a + b)
ALL = [((a, b), (c, d)) for a, b, c, d in product(range(9), repeat=4)]
INV = [B for B in ALL if det(B) % 3]
types = {B: cycle_type(B) for B in INV}
native = cycle_type(A)
same = [B for B in INV if types[B] == native]
minus_I = ((8, 0), (0, 8))
record("IM 6561 matrices, 3888 invertible, %d distinct cycle multisets (claim 20)" % len(set(types.values())),
       len(ALL) == 6561 and len(INV) == 3888 and len(set(types.values())) == 20)
record("IM native cycle type (1,8,24,24,24); 864 invertible matrices share it; all 864 satisfy B^12 = -I",
       native == (1, 8, 24, 24, 24) and len(same) == 864 and all(power(B, 12) == minus_I for B in same))
td = [B for B in same if M9(B[0][0] + B[1][1]) == 1 and det(B) == 8]
inv_of = {P: next(Q for Q in INV if mul(P, Q) == ((1, 0), (0, 1))) for P in INV}
conj = {mul(mul(P, A), inv_of[P]) for P in INV}
cent = [P for P in INV if mul(P, A) == mul(A, P)]
record("IM 54 share trace 1 and determinant 8; the conjugacy class of A has exactly 54 members, all of them; centralizer 72",
       len(td) == 54 and len(conj) == 54 and set(td) == conj and len(cent) == 72 and 3888 // 72 == 54)
B2 = ((0, 1), (1, 2))
record("IM B = [[0,1],[1,2]]: native cycle type and B^12 = -I, trace 2, so not conjugate to A",
       types[B2] == native and power(B2, 12) == minus_I and M9(B2[0][0] + B2[1][1]) == 2 and B2 not in conj)

# ---------- ΩMI: three strategies, two static observations each ----------
N = lambda s: M9(s[0] * s[0] + s[0] * s[1] - s[1] * s[1])
Q = [lambda s: s[0], lambda s: s[1], lambda s: s[0] % 7, N]
T = lambda s: (s[1], M9(s[0] + s[1]))


def H(F, q):
    c = Counter(q(x) for x in F)
    return sum(v / len(F) * log2(len(F) / v) for v in c.values())


out, checks = Counter(), 0
for x in W:
    for mode in ("adaptive", "fixed", "repeat"):
        F = W
        for t in range(2):
            if mode == "adaptive":
                hs = [H(F, q) for q in Q]
                i = next(k for k in range(len(Q)) if hs[k] >= max(hs) - 1e-10)   # maximum entropy, first index on ties
            else:
                i = t if mode == "fixed" else 0
            F = [y for y in F if Q[i](y) == Q[i](x)]
            checks += 1
        if len(F) == 1:
            out[mode] += 1
            if mode == "adaptive" and T(F[0]) == T(x):
                out["predict"] += 1
record("MI 486 updates: adaptive 81/81 and fixed 81/81 reconstruct, repeated 0/81; adaptive predicts 81/81",
       checks == 486 and out["adaptive"] == 81 and out["fixed"] == 81 and out["repeat"] == 0 and out["predict"] == 81)

print("TOTAL %d/%d PASS" % (sum(results), len(results)))
