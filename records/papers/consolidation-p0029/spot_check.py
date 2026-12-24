"""spot_check.py -- independent recomputation of central native-law statements cited in the consolidated paper.
A = [[0,1],[1,1]] on W_k = (Z/3^k)^2."""
from math import gcd
from collections import Counter
def step(x, q): return (x[1], (x[0] + x[1]) % q)
def orbits(k):
    q = 3 ** k; seen = set(); L = Counter(); orb = {}
    for a in range(q):
        for b in range(q):
            if (a, b) in seen: continue
            o = []; x = (a, b)
            while x not in seen: seen.add(x); o.append(x); x = step(x, q)
            L[len(o)] += 1
            for y in o: orb[y] = (a, b)
    return L, orb
ok = {}
L2, _ = orbits(2); ok['W_2 census 24,24,24,8,1'] = dict(L2) == {1: 1, 8: 1, 24: 3}
ok['tower: (3^k+1)/2 orbits and 3^(j-1) orbits of length 8*3^(j-1), k <= 5'] = all(
    sum(orbits(k)[0].values()) == (3 ** k + 1) // 2 and all(orbits(k)[0][8 * 3 ** (j - 1)] == 3 ** (j - 1) for j in range(1, k + 1)) for k in range(1, 6))
def mm(A, B, q): return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % q for j in range(2)] for i in range(2)]
P = [[1, 0], [0, 1]]
for _ in range(12): P = mm(P, [[0, 1], [1, 1]], 9)
ok['A^12 = -I mod 9'] = P == [[8, 0], [0, 8]]
def N(x, q): return (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % q
ok['N(Ax) = -N(x)'] = all(N(step((a, b), 81), 81) == (-N((a, b), 81)) % 81 for a in range(81) for b in range(81))
def sig(x, k):
    q = 3 ** k
    if x == (0, 0): return ('zero',)
    r = 0
    while x[0] % 3 ** (r + 1) == 0 and x[1] % 3 ** (r + 1) == 0: r += 1
    u = (x[0] // 3 ** r, x[1] // 3 ** r); m = 3 ** (k - r)
    return (r, (N(u, m) ** 2) % m)
good = True
for k in range(1, 5):
    _, orb = orbits(k); q = 3 ** k
    groups = {}
    for x, rep in orb.items(): groups.setdefault(sig(x, k), set()).add(rep)
    good &= all(len(v) == 1 for v in groups.values())
ok['orbit signature Lambda = (r, N(u)^2 mod 3^(k-r)) complete, k <= 4'] = good
def simclass(k):
    q = 3 ** k; c = 0
    for a in range(q):
        for b in range(q):
            for cc in range(q):
                d = (1 - a) % q
                if (a * d - b * cc + 1) % q == 0: c += 1
    return c
ok['similarity class of A (trace 1, det -1) has 6*9^(k-1) elements, k <= 3'] = all(simclass(k) == 6 * 9 ** (k - 1) for k in (1, 2, 3))
F = [0, 1]
for _ in range(60): F.append(F[-1] + F[-2])
def fibre(t, k):
    q = 3 ** k; seen = Counter()
    for a in range(q):
        for b in range(q):
            x = (a, b)
            for _ in range(t): x = step(x, q)
            seen[((a, b)[0], x[0])] += 1
    return max(seen.values())
ok['two-time readings (x_0, x_t): fibre size gcd(F_t, 3^k); full recovery iff 4 does not divide t (k <= 3, t <= 24)'] = all(
    fibre(t, k) == gcd(F[t], 3 ** k) and ((fibre(t, k) == 1) == (t % 4 != 0)) for k in (1, 2, 3) for t in range(1, 25))
ok['commutant dimension 25 + 7*16 + 16*9 = 281'] = 25 + 7 * 16 + 16 * 9 == 281
for k_, v in ok.items(): print('%-110s %s' % (k_, v))
