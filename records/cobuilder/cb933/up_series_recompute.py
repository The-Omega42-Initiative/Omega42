"""CB-933: independent recomputation of the exact statements of UP128, UP129,
UP139 and UP140 (retired mailbox, 1 December 2026), whose certificate scripts
were never deposited. Standard library only."""
from fractions import Fraction as Fr
from itertools import product
from collections import Counter

V = list(product(range(3), repeat=3))
add = lambda a, b: tuple((x + y) % 3 for x, y in zip(a, b))
neg = lambda a: tuple((-x) % 3 for x in a)
wt = lambda k: sum(1 for x in k if x)          # Laplacian eigenvalue of k is 3*wt(k)

# UP128: ordered momentum-compatible quartets k1+k2 = k3+k4, dispersion w = 3 wt
quart = [(a, b, c, add(a, add(b, neg(c)))) for a in V for b in V for c in V]
res = [q for q in quart if wt(q[0]) + wt(q[1]) == wt(q[2]) + wt(q[3])]
chg = [q for q in res if sorted((wt(q[0]), wt(q[1]))) != sorted((wt(q[2]), wt(q[3])))]
chan = set()
for a, b, c, d in res:
    p, r = tuple(sorted((a, b))), tuple(sorted((c, d)))
    if p != r:
        chan.add(frozenset([p, r]))
idx = {k: i for i, k in enumerate(V)}
rows = []
for ch in chan:
    p, r = sorted(ch)
    v = [0] * 27
    for k in p: v[idx[k]] += 1
    for k in r: v[idx[k]] -= 1
    rows.append([Fr(x) for x in v])
def rank(M):
    M = [r[:] for r in M]; rk = 0
    for c in range(27):
        piv = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
rk = rank(rows)
print("UP128 quartets", len(quart), "resonant", len(res), "sector-changing", len(chg),
      "channels", len(chan), "rank", rk, "nullity", 27 - rk)

# UP129: Laplacian spectrum and unstable mode counts of the blocks -lambda(lambda+2h)
spec = Counter(3 * wt(k) for k in V)
def unstable(h): return sum(m for lam, m in spec.items() if lam > 0 and lam + 2 * h < 0)
print("UP129 spectrum", sorted(spec.items()), "unstable counts",
      [unstable(h) for h in (Fr(-1), Fr(-2), Fr(-4), Fr(-5))])

# UP139: coordinate triangles (affine lines of H(3,3)) and based oriented walks
lines = set()
for x in V:
    for d in range(3):
        lines.add(frozenset(tuple((x[i] + t) % 3 if i == d else x[i] for i in range(3)) for t in range(3)))
print("UP139 triangles", len(lines), "based oriented walks", len(lines) * 3 * 2,
      "phase (-i)^3 =", (-1j) ** 3)

# UP140: F27 = F3[g]/(g^3 - g + 1), i.e. g^3 = g - 1 (the project's convention)
def mul(a, b):
    c = [0] * 5
    for i in range(3):
        for j in range(3): c[i + j] += a[i] * b[j]
    for e in (4, 3):                      # g^3 = g - 1
        t = c[e]; c[e] = 0; c[e - 3 + 1] += t; c[e - 3] -= t
    return tuple(x % 3 for x in c[:3])
g = (0, 1, 0); pw = [(1, 0, 0)]
for _ in range(25): pw.append(mul(pw[-1], g))
assert len(set(pw)) == 26, "g is not primitive"
nz = [v for v in V if any(v)]
odd = lambda q: all(q[neg(d)] == (-q[d]) % 24 for d in nz)
# flat (additive) odd assignments: homomorphisms F3^3 -> Z24, image in {0,8,16}
flat = 0
for img in product((0, 8, 16), repeat=3):
    q = {d: sum(i * x for i, x in zip(img, d)) % 24 for d in nz}
    assert odd(q); flat += 1
# multiplier invariance: q constant on nonzero elements and odd
const = [c for c in range(24) if (c + c) % 24 == 0]
q = {pw[i]: (1 if i < 13 else -1) % 24 for i in range(26)}
assert odd(q)
H = Counter((q[a] + q[b] - q[add(a, b)]) % 24 for a in nz for b in nz if any(add(a, b)))
print("UP140 flat", flat, "multiplier-invariant constants", const,
      "pairs", sum(H.values()), "histogram", dict(sorted(H.items())))
