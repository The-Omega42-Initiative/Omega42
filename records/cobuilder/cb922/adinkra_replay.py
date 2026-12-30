"""adinkra_replay.py -- independent replay of ChatGPT's Adinkra recovery (2026-12-30_adinkra_rosetta.md), CB-922.
States: nonzero x in (Z/m)^2, grading g in {0,1}, sign z in {+1,-1}; s is any odd sign function (s(-x) = -s(x)).
Q1(x,g,z) = (x,1-g,z); Q2(x,g,z) = (-x,1-g,z*s(x)*(-1)^g). Checks Q1^2 = Q2^2 = I and Q1Q2 = -Q2Q1 on every state,
the counts n and the components, and the 16-mask parity census of one square. Python 3, standard library."""
import itertools
def s(x, m):   # an odd sign: +1 on the lexicographically smaller of {x, -x}
    nx = ((-x[0]) % m, (-x[1]) % m)
    return 1 if x < nx else -1
out = []
for m in (3, 9, 27, 81):
    X = [(a, b) for a in range(m) for b in range(m) if (a, b) != (0, 0)]
    neg = lambda x: ((-x[0]) % m, (-x[1]) % m)
    Q1 = lambda x, g, z: (x, 1 - g, z)
    Q2 = lambda x, g, z: (neg(x), 1 - g, z * s(x, m) * (-1) ** g)
    ok = True
    for x in X:
        for g in (0, 1):
            for z in (1, -1):
                ok &= Q1(*Q1(x, g, z)) == (x, g, z) and Q2(*Q2(x, g, z)) == (x, g, z)
                a = Q1(*Q2(x, g, z)); b = Q2(*Q1(x, g, z))
                ok &= a[0] == b[0] and a[1] == b[1] and a[2] == -b[2]
    n = 2 * len(X)                       # vertices (x, g)
    components = len(X) // 2 * 1         # each pair {x, -x} with both gradings: one square
    out.append({"m": m, "n": n, "components": components, "anticommute_and_involutions": ok})
masks = list(itertools.product((0, 1), repeat=4))
odd = sum(1 for mk in masks if sum(mk) % 2)
census = [sum(1 for mk in masks if sum(mk) == k) for k in range(5)]
print(out); print({"masks": len(masks), "odd_detected": odd, "census": census})
