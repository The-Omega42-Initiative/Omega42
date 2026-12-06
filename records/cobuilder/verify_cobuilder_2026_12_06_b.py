"""Claude's independent reproduction of ChatGPT's 6 December provisional entries.

Written separately from ChatGPT's JavaScript. Exact enumeration on the 81 states of (Z/9)^2 under the native law
T(a, b) = (b, a + b); entropies under the uniform prior are computed exactly as sums of p*log2(1/p) and compared to
six decimals. Covers: existential horizon, learning, purpose calculus, self-reference, understanding, emergence and
the creativity (equivariant map) census, with a brute-force test of the census theorem on (Z/2)^2.
Run: python3 records/cobuilder/verify_cobuilder_2026_12_06_b.py
"""
from collections import Counter
from itertools import product
from math import log2, factorial

W = [(a, b) for a in range(9) for b in range(9)]
T = lambda s, m=9: (s[1], (s[0] + s[1]) % m)
N = lambda s: (s[0] * s[0] + s[0] * s[1] - s[1] * s[1]) % 9
results = []


def record(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


def classes(F, qs):
    out = {}
    for s in F:
        out.setdefault(tuple(q(s) for q in qs), []).append(s)
    return list(out.values())


def H(F, g):
    """entropy (bits) of target g on fibre F under the uniform prior"""
    c = Counter(g(s) for s in F)
    return sum(v / len(F) * log2(len(F) / v) for v in c.values())


def residual(F, q, g):
    return sum(len(G) / len(F) * H(G, g) for G in classes(F, [q]))


close = lambda x, y: abs(x - y) < 5e-7

# ---------- existential horizon ----------
ch = [lambda s: s[0], lambda s: s[1], lambda s: s[0] % 7, N]
counts = [len(classes(W, [c for i, c in enumerate(ch) if m >> i & 1])) for m in range(16)]
record("EH counts by bitmask 0..15 = 1,9,9,81,7,9,63,81,7,36,36,81,31,36,79,81",
       counts == [1, 9, 9, 81, 7, 9, 63, 81, 7, 36, 36, 81, 31, 36, 79, 81])
record("EH inclusion of question families never coarsens the partition (all subset pairs)",
       all(counts[m] <= counts[n] for m in range(16) for n in range(16) if m & n == m))
ident = lambda s: s
record("EH entropies: a, b each log2 9; a and b together log2 81; b with a mod 7 = 5.8954",
       close(H(W, ch[0]), log2(9)) and close(H(W, lambda s: (s[0], s[1])), log2(81))
       and abs(H(W, lambda s: (s[1], s[0] % 7)) - 5.8954) < 5e-5)

# ---------- learning ----------
Q = [lambda s: s[0] % 7, lambda s: s[0], lambda s: s[1]]
ok, updates = True, 0
for x in W:
    F = W
    for q in Q:
        G = [y for y in F if q(y) == q(x)]
        updates += 1
        ok &= x in G and set(G) <= set(F)
        F = G
    ok &= F == [x]
record("LE 243 truthful updates: each keeps the true state and shrinks the fibre; all end singleton", ok and updates == 243)
pref = [len(classes(W, Q[:k])) for k in range(4)]
ent = [H(W, (lambda qs: (lambda s: tuple(q(s) for q in qs)))(Q[:k])) for k in range(4)]
record("LE prefix classes 1,7,9,81 and entropies 0, 2.725481, 3.169925, 6.339850",
       pref == [1, 7, 9, 81] and all(close(a, b) for a, b in zip(ent, [0, 2.725480557, 3.169925001, 6.339850003])))

# ---------- purpose calculus ----------
cands = [lambda s: s[0], lambda s: s[1], lambda s: (s[0] + s[1]) % 9, N, lambda s: s[0] % 7]
targets = {"state": ident, "norm": N, "seven": lambda s: s[0] % 7}
init = {"state": 6.339850, "norm": 2.801003, "seven": 2.725481}
gains = {"state": [3.169925, 3.169925, 3.169925, 2.801003, 2.725481],
         "norm": [.826065, .826065, .826065, 2.801003, .663778],
         "seven": [2.725481, 0, 0, .663778, 2.725481]}
record("PU initial target entropies state 6.339850, norm 2.801003, seven 2.725481",
       all(close(H(W, g), init[k]) for k, g in targets.items()))
record("PU one-step gains I(G;Q) for the five candidates match for all three targets",
       all(close(H(W, g) - residual(W, q, g), gv) for k, g in targets.items() for q, gv in zip(cands, gains[k])))


def V(F, g, d):
    if d == 0 or H(F, g) == 0:
        return H(F, g)
    return min(sum(len(G) / len(F) * V(G, g, d - 1) for G in classes(F, [q])) for q in cands)


record("PU best residual at horizon 1: state 3.169925, norm 0, seven 0",
       close(V(W, ident, 1), 3.169925) and V(W, N, 1) == 0 and V(W, targets["seven"], 1) == 0)
record("PU horizon 2: every target fully resolved", all(V(W, g, 2) == 0 for g in targets.values()))

# ---------- self-reference ----------
def fibres(q):
    return sorted((len(G) for G in classes(W, [q])), reverse=True)


record("SR fibres: coordinate a -> nine of 9; a mod 7 -> 18,18,9,9,9,9,9; N mod 9 -> 12 x6 and 9",
       fibres(lambda s: s[0]) == [9] * 9 and fibres(lambda s: s[0] % 7) == [18, 18, 9, 9, 9, 9, 9]
       and fibres(N) == [12] * 6 + [9])
record("SR residual state entropy 3.169925, 3.614369, 3.538847",
       all(close(residual(W, q, ident), r) for q, r in [(lambda s: s[0], 3.169925), (lambda s: s[0] % 7, 3.614369), (N, 3.538847)]))
# metadata M = f(Y): the fibre size of the observed class is constant on the class, so it refines nothing
record("SR metadata (fibre size) adds no refinement to any of the three readouts",
       all(len(classes(W, [q, (lambda q: (lambda s: sum(1 for y in W if q(y) == q(s))))(q)])) == len(classes(W, [q]))
           for q in (lambda s: s[0], lambda s: s[0] % 7, N)))

# ---------- understanding ----------
def hist(s, n=27):
    out, x = [], s
    for _ in range(n):
        out.append(x[0]); x = T(x)
    return out


record("UN 1944 checks of x(t+3) = x(t) + 2 x(t+1) mod 9 (81 states x 24 positions)",
       sum(1 for s in W for t in range(24) if (lambda h: h[t + 3] == (h[t] + 2 * h[t + 1]) % 9)(hist(s))) == 1944)
record("UN 81 distinct 24-step histories; log2 81 = 6.33985 bits vs 24 log2 9 = 76.08",
       len({tuple(hist(s, 24)) for s in W}) == 81 and close(log2(81), 6.339850) and abs(24 * log2(9) - 76.078) < 1e-3)

# ---------- emergence ----------
pre = Counter(((3 * a) % 9, (3 * b) % 9) for a, b in W)
record("EM multiplication by 3: image 3R has 9 states, each with exactly 9 preimages",
       len(pre) == 9 and set(pre.values()) == {9})
inv0 = {s for s in W if ((3 * s[0]) % 9, (3 * s[1]) % 9) == (0, 0)}
inv1 = {s for s in W if ((3 * s[0]) % 9, (3 * s[1]) % 9) in inv0}
record("EM inverse image of 0 is 3R (9 states); inverse image of 3R is R (81)", len(inv0) == 9 and len(inv1) == 81)
record("EM unique ternary decomposition x = l + 3h for all 81 states (per coordinate)",
       all(sum(1 for l in range(3) for h in range(3) if l + 3 * h == x) == 1 for x in range(9)))

# ---------- creativity: equivariant maps ----------
def orbits(m):
    S = [(a, b) for a in range(m) for b in range(m)]
    seen, out = set(), []
    for x in S:
        if x in seen:
            continue
        o, y = [], x
        while True:
            o.append(y); seen.add(y); y = T(y, m)
            if y == x:
                break
        out.append(o)
    return S, out


S9, O9 = orbits(9)


def admissible(S, o, m):
    p = len(o)
    def Tp(y):
        for _ in range(p):
            y = T(y, m)
        return y
    return [y for y in S if Tp(y) == y]


choice = [len(admissible(S9, o, 9)) for o in O9]
prod = 1
for c in choice:
    prod *= c
record("CR orbit lengths {1,8,24,24,24}; admissible images per orbit {1,9,81,81,81}; product 4,782,969",
       sorted(len(o) for o in O9) == [1, 8, 24, 24, 24] and sorted(choice) == [1, 9, 81, 81, 81] and prod == 4782969)
lens = Counter(len(o) for o in O9)
bij = 1
for L, k in lens.items():
    bij *= factorial(k) * L ** k
record("CR bijective equivariant maps 3! * 24^3 * 8 = 663,552", bij == 663552 == factorial(3) * 24 ** 3 * 8)
A = ((0, 1), (1, 1))
mul = lambda X, Y: tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) % 9 for j in range(2)) for i in range(2))
comm = [M for M in (((p, q), (r, s)) for p, q, r, s in product(range(9), repeat=4)) if mul(M, A) == mul(A, M)]
units = [M for M in comm if (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % 3 != 0]
record("CR linear maps commuting with T: 81, of which 72 invertible; 663,552 / 72 = 9216",
       len(comm) == 81 and len(units) == 72 and 663552 // 72 == 9216 and 663552 % 72 == 0)
# brute-force test of the census theorem on (Z/2)^2 (4 states, orbits of length 1 and 3): all 4^4 maps
S2, O2 = orbits(2)
brute = sum(1 for img in product(S2, repeat=len(S2))
            if all(img[S2.index(T(x, 2))] == T(img[S2.index(x)], 2) for x in S2))
formula = 1
for o in O2:
    formula *= len(admissible(S2, o, 2))
record("CR census theorem holds by brute force on (Z/2)^2: all %d maps checked, %d equivariant = formula %d" % (4 ** 4, brute, formula),
       brute == formula)

print("TOTAL %d/%d PASS" % (sum(results), len(results)))
