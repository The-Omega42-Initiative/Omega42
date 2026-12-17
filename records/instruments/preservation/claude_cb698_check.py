#!/usr/bin/env python3
"""CB-698 (Claude): which masks let the clock reconstruct a hidden fiber? Reading sum_j w_j x_(i+j) for every shift i of a cyclic fiber
of 3^r values over Z/3^k is reversible exactly when the sum of the mask w is not divisible by 3. Exact integers only."""
import itertools as it, random
from math import prod


def det(M):
    """Exact determinant (Bareiss)."""
    M = [list(r) for r in M]; n = len(M); s = 1; d = 1
    for i in range(n-1):
        if M[i][i] == 0:
            j = next((j for j in range(i+1, n) if M[j][i]), None)
            if j is None: return 0
            M[i], M[j] = M[j], M[i]; s = -s
        for a in range(i+1, n):
            for b in range(i+1, n): M[a][b] = (M[a][b]*M[i][i] - M[a][i]*M[i][b])//d
        d = M[i][i]
    return s*M[-1][-1]


circ = lambda w: [[w[(j-i) % len(w)] for j in range(len(w))] for i in range(len(w))]

if __name__ == "__main__":
    # CB-696: pair sums, parity relation, and the distance of the four-reading code
    assert det([[1, 1, 0], [0, 1, 1], [1, 0, 1]]) == 2 and abs(det([[1, 1, 1], [1, -1, 0], [0, 1, -1]])) == 3
    for m in (3, 9):
        C = {((a+b) % m, (b+c) % m, (c+a) % m, (a+b+c) % m) for a, b, c in it.product(range(m), repeat=3)}; zero = (0,)*4
        assert len(C) == m**3 and min(sum(x != 0 for x in c) for c in C if c != zero) == 2
    print("CB-696: determinants 2 and 3; four-reading code has distance 2 modulo 3 and 9")
    for m in (3, 9):
        good = 0
        for w in it.product(range(m), repeat=3):
            u = det(circ(w)) % 3 != 0; assert u == (sum(w) % 3 != 0); good += u
        print(f"fiber of 3, modulo {m}: {good} of {m**3} masks reversible, exactly those whose sum is not divisible by 3")
    good = sum(1 for w in it.product(range(3), repeat=9) if (det(circ(w)) % 3 != 0) == (sum(w) % 3 != 0)); assert good == 3**9
    print(f"fiber of 9, modulo 3: rule holds for all {good} masks")
    rng = random.Random(698)
    for _ in range(200): w = [rng.randrange(81) for _ in range(27)]; assert (det(circ(w)) % 3 != 0) == (sum(w) % 3 != 0)
    print("fiber of 27, entries modulo 81: rule holds for 200 random masks")
    # CB-697: its six readings are two masks, each turned by the clock
    for k in (1, 2, 3):
        m = 3**k
        for a, b, c in it.product(range(m), repeat=3):
            u, v, w = a+b, b+c, c+a; x = (a, b, c); turn = lambda M: {sum(M[j]*x[(i+j) % 3] for j in range(3)) % m for i in range(3)}
            assert turn((1, 1, 0)) == {u % m, v % m, w % m} and turn((1, 2, 1)) == {(u+v) % m, (u+w) % m, (v+w) % m}
    G = [[1, 1, 0], [0, 1, 1], [1, 0, 1], [1, 2, 1], [2, 1, 1], [1, 1, 2]]; W = [sum(sum(g[j]*x[j] for j in range(3)) % 3 != 0 for g in G) for x in it.product(range(3), repeat=3) if any(x)]
    assert min(W) == 3 and 27*(1+2*5) > 3**5; print("CB-697: the six readings are the masks (1,1,0) and (1,2,1) under the clock; distance 3 modulo 3; five readings cannot do it")
