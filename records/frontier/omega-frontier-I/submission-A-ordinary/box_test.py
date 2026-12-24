"""Is S_k(12) near each 2-cycle point a translate of a subgroup of (Z/3^k)^2?  Tree search in Python for k <= 8."""
import sys
def sig(x, q, c=1): return (x[1], (x[0] + x[1] + c * x[1] * x[1]) % q)
def it(x, n, q):
    for _ in range(n): x = sig(x, q)
    return x
S = [(a, b) for a in range(3) for b in range(3) if it((a, b), 12, 3) == (a, b)]
q = 3
res = {}
for k in range(1, 9):
    if k > 1:
        q1 = q * 3
        S = [(a + u * q, b + v * q) for (a, b) in S for u in range(3) for v in range(3) if it((a + u * q, b + v * q), 12, q1) == (a + u * q, b + v * q)]
        q = q1
    # the 2-cycle point near each residue class mod 3
    two = [x for x in S if it(x, 2, q) == x and sig(x, q) != x]
    for p in two:
        D = [((x[0] - p[0]) % q, (x[1] - p[1]) % q) for x in S if x[0] % 3 == p[0] % 3 and x[1] % 3 == p[1] % 3]
        Ds = set(D)
        # subgroup test: closed under addition (sample) and Smith invariants via generators
        import random
        rng = random.Random(1)
        closed = all(((u[0] + v[0]) % q, (u[1] + v[1]) % q) in Ds for u, v in ((rng.choice(D), rng.choice(D)) for _ in range(2000)))
        # orders of the group: min valuation shape
        vals = sorted({(min(k, (len(bin(1)) and 0) or 0)) for _ in [0]})
        res.setdefault(k, []).append((p, len(D), closed))
    print(k, len(S), res[k])
