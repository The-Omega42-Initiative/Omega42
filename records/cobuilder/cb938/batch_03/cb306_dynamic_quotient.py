# CB-306: dynamic three-class common quotient over F9 with graph bit g (mode 0 edges 01,02; mode 1 edges 01,12),
# x' = p + (1+S)x per cell, g' = g XOR [sum of new class sums = 0]. Own solver: quotient cycles, per-class
# return matrices, lcm convolution of return-vector periods over (size-1) copies per class.
import json, itertools
from math import gcd
from collections import Counter
ADD = [[0]*9 for _ in range(9)]; MUL = [[0]*9 for _ in range(9)]
for u in range(9):
    for v in range(9):
        a, b, c, d = u % 3, u//3, v % 3, v//3
        ADD[u][v] = (a+c) % 3 + 3*((b+d) % 3); MUL[u][v] = (a*c+b*d) % 3 + 3*((a*d+b*c+b*d) % 3)
ADJ = [[[1, 2], [0], [0]], [[1], [0, 2], [1]]]
def coef(X, g):
    out = []
    for c in range(3):
        S = 0
        for d in ADJ[g][c]: S = ADD[S][X[d]]
        out.append(ADD[1][S])
    return out
def enc(P, X, g):
    r = g
    for v in P + X: r = r*9 + v
    return r
NS = 2*9**6
succ = [0]*NS; CO = [None]*NS
for g in (0, 1):
    for st in itertools.product(range(9), repeat=6):
        P, X = list(st[:3]), list(st[3:])
        a = coef(X, g); Y = [ADD[P[c]][MUL[a[c]][X[c]]] for c in range(3)]
        h = g ^ (1 if ADD[ADD[Y[0]][Y[1]]][Y[2]] == 0 else 0)
        s = enc(P, X, g); succ[s] = enc(X, Y, h); CO[s] = a
assert len(set(succ)) == NS
def mm(A, B): return (ADD[MUL[A[0]][B[0]]][MUL[A[1]][B[2]]], ADD[MUL[A[0]][B[1]]][MUL[A[1]][B[3]]],
                      ADD[MUL[A[2]][B[0]]][MUL[A[3]][B[2]]], ADD[MUL[A[2]][B[1]]][MUL[A[3]][B[3]]])
def per(M):
    c = Counter()
    for p in range(9):
        for x in range(9):
            v0 = (p, x); v = v0; d = 0
            while True:
                v = (ADD[MUL[M[0]][v[0]]][MUL[M[1]][v[1]]], ADD[MUL[M[2]][v[0]]][MUL[M[3]][v[1]]]); d += 1
                if v == v0: break
            c[d] += 1
    return c
seen = bytearray(NS); orbits = []; cache = {}
for s in range(NS):
    if seen[s]: continue
    Ms = [(1, 0, 0, 1)]*3; t = s; L = 0
    while not seen[t]:
        seen[t] = 1; a = CO[t]
        Ms = [mm((0, 1, 1, a[c]), Ms[c]) for c in range(3)]
        t = succ[t]; L += 1
    for M in Ms:
        if M not in cache: cache[M] = per(M)
    orbits.append((L, [cache[M] for M in Ms]))
def lcm(a, b): return a*b // gcd(a, b)
def conv(d1, d2):
    r = Counter()
    for a, x in d1.items():
        for b, y in d2.items(): r[lcm(a, b)] += x*y
    return r
out = []
for sizes in ([1, 1, 1], [1, 1, 6], [2, 2, 4], [3, 3, 2], [2, 2, 2], [1, 1, 2]):
    cyc = Counter()
    for L, ps in orbits:
        dist = Counter({1: 1})
        for c in range(3):
            for _ in range(sizes[c]-1): dist = conv(dist, ps[c])
        for d, k in dist.items():
            assert k % d == 0; cyc[L*d] += k // d
    states = sum(L*k for L, k in cyc.items()); assert states == NS * 81**(sum(sizes)-3)
    pp = sum(sz*(sz-1)//2 for sz in sizes)
    out.append({"sizes": sizes, "persistentPairs": pp, "states": str(states), "cycles": str(sum(cyc.values())), "longest": max(cyc), "distinctPeriods": len(cyc)})
print(json.dumps({"quotient_cycles": len(orbits), "quotient_longest": max(L for L, _ in orbits), "table": out}))
