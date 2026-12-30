"""srh_replay.py -- independent replay of ChatGPT's SRH archives (2026-12-30_srh_viability.md, _srh_depth.md), CB-923.
M[i][j] = 1 iff (i - j) mod 24 in S = {0, 5, 8, 12, 18}. Exact Bareiss determinant; Smith normal form by an own
integer elimination (no SymPy); the same with the coordinate rows e0, e1, e2 appended; the kernel size mod 3^k; the
pairwise Hamming histogram of the 24 patterns; all 7200 one- and two-flip cases decoded by nearest neighbour.
Python 3, standard library."""
from itertools import combinations
from collections import Counter
S = {0, 5, 8, 12, 18}; N = 24
M = [[int((i - j) % N in S) for j in range(N)] for i in range(N)]

def bareiss(A):
    A = [r[:] for r in A]; n = len(A); sign = 1; prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            p = next((i for i in range(k + 1, n) if A[i][k]), None)
            if p is None: return 0
            A[k], A[p] = A[p], A[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[-1][-1]

def smith(A):
    """Invariant factors of an integer matrix by repeated row and column reduction."""
    A = [r[:] for r in A]; m, n = len(A), len(A[0]); d = []
    t = 0
    while t < min(m, n):
        nz = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n) if A[i][j]]
        if not nz: break
        _, i, j = min(nz)
        A[t], A[i] = A[i], A[t]
        for r in A: r[t], r[j] = r[j], r[t]
        while True:
            done = True
            for i in range(t + 1, m):
                q = A[i][t] // A[t][t]
                if q: A[i] = [a - q * b for a, b in zip(A[i], A[t])]
                if A[i][t]: done = False
            for j in range(t + 1, n):
                q = A[t][j] // A[t][t]
                if q:
                    for r in A: r[j] -= q * r[t]
                if A[t][j]: done = False
            if done:
                bad = [(i, j) for i in range(t + 1, m) for j in range(t + 1, n) if A[i][j] % A[t][t]]
                if not bad: break
                i, j = bad[0]; A[t] = [a + b for a, b in zip(A[t], A[i])]; continue
            nz = [(abs(A[i][t]), i, 'r') for i in range(t, m) if A[i][t]] + [(abs(A[t][j]), j, 'c') for j in range(t, n) if A[t][j]]
            _, k, kind = min(nz)
            if kind == 'r': A[t], A[k] = A[k], A[t]
            else:
                for r in A: r[t], r[k] = r[k], r[t]
        d.append(abs(A[t][t])); t += 1
    return d

def kernel_size_mod(A, q):
    """Number of x in (Z/q)^n with A x = 0 mod q, from the invariant factors: prod gcd(d_i, q) times q^(n - rank)."""
    d = smith(A); n = len(A[0]); from math import gcd; size = q ** (n - len(d))
    for x in d: size *= gcd(x, q)
    return size

det = bareiss(M); snf = smith(M)
aug = M + [[int(j == i) for j in range(N)] for i in range(3)]
snf_aug = smith(aug)
print("det", det)
print("SNF M, non-1 factors:", [x for x in snf if x != 1], "ones:", snf.count(1))
print("SNF augmented, non-1 factors:", [x for x in snf_aug if x != 1], "ones:", snf_aug.count(1), "rank", len(snf_aug))
print("kernel size mod 3^k, k = 1..6:", [kernel_size_mod(M, 3 ** k) for k in range(1, 7)])
print("augmented kernel size mod 3^k, k = 1..6:", [kernel_size_mod(aug, 3 ** k) for k in range(1, 7)])
C = [sum(1 << ((s + p) % N) for s in S) for p in range(N)]
ham = Counter(bin(C[a] ^ C[b]).count("1") for a, b in combinations(range(N), 2))
print("Hamming histogram (unordered pairs):", dict(sorted(ham.items())))
fail = cases = 0
for p in range(N):
    for k in (1, 2):
        for t in combinations(range(N), k):
            y = C[p] ^ sum(1 << i for i in t); dist = [bin(y ^ v).count("1") for v in C]; mn = min(dist)
            cases += 1; fail += not (dist[p] == mn and dist.count(mn) == 1)
print("one- and two-flip cases:", cases, "failures:", fail)
