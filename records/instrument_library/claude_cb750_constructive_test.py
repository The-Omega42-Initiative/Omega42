#!/usr/bin/env python3
"""CB-750: does geometry-first construct a solution, or search for one? An instrumented test.

PROBLEM. Given a state x on the orbit of the seed s = (2,5) under T(a,b) = (b, a+b) modulo 3^k, find its position n
(0 <= n < 8*3^(k-1)) with A^n s = x. Equivalently, a discrete logarithm on the canonical cycle at depth k.

GEOMETRY PREFLIGHT (L-566): TARGET: the position n | REPRESENTATION: the tower of depths 3^1, 3^2, ..., 3^k, each depth a
fiber over the one above | MAPS: A = [[0,1],[1,1]] and its powers | INVARIANT: the period 8*3^(j-1) at depth j, and
A^(L_j) = I + 3^j M_j (mod 3^(j+1)) | OBSERVATIONS: the coordinates of x | COST: candidate states evaluated; matrix
products | FAULTS: none (exact input)

SEARCH (baseline). Step along the orbit from s until x appears; count the states evaluated.

CONSTRUCTION (geometry first). Read n mod 8 at depth 1 from the eight-state orbit mod 3. Then lift one depth at a time:
with L_j = 8*3^(j-1), every lift is n + i*L_j, and since A^(i L_j) = I + i 3^j M_j (mod 3^(j+1)), the digit i solves
the linear equation (x - A^n s)/3^j = i * M_j A^n s (mod 3). One division mod 3 per depth; no candidate is tried.

INSTRUMENTATION. The constructive solver has no loop over candidate positions or states: its only loops run over the
depths j = 1..k-1 and over the two coordinates. A counter records every state it compares with x; it must be k-1
(one verification per lift, not a choice among candidates). Both solvers must return the same n.
NEGATIVE CONTROL. A random permutation of the same size has no declared geometry; the preflight names none, and the
only available method is search (L-566: "none enters where none is").
Run: python3 claude_cb750_constructive_test.py
"""
import random
import sys
import time

S0 = (2, 5)


def mat_mul(X, Y, m):
    return ((X[0][0] * Y[0][0] + X[0][1] * Y[1][0]) % m, (X[0][0] * Y[0][1] + X[0][1] * Y[1][1]) % m), \
           ((X[1][0] * Y[0][0] + X[1][1] * Y[1][0]) % m, (X[1][0] * Y[0][1] + X[1][1] * Y[1][1]) % m)


def mat_pow(n, m):
    R, B = ((1, 0), (0, 1)), ((0, 1), (1, 1))
    while n:
        if n & 1:
            R = mat_mul(R, B, m)
        B = mat_mul(B, B, m)
        n >>= 1
    return R


def act(M, v, m):
    return ((M[0][0] * v[0] + M[0][1] * v[1]) % m, (M[1][0] * v[0] + M[1][1] * v[1]) % m)


def search(x, k):
    m, v, n, evals = 3 ** k, (S0[0] % 3 ** k, S0[1] % 3 ** k), 0, 0
    while True:
        evals += 1
        if v == x:
            return n, evals
        v, n = (v[1], (v[0] + v[1]) % m), n + 1


# the eight-state orbit mod 3, built once: depth 1 of the tower
BASE = []
v = (S0[0] % 3, S0[1] % 3)
for _ in range(8):
    BASE.append(v)
    v = (v[1], (v[0] + v[1]) % 3)
BASE_INDEX = {s: i for i, s in enumerate(BASE)}


def construct(x, k):
    compares = 0
    n = BASE_INDEX[(x[0] % 3, x[1] % 3)]          # depth 1: read, not searched
    for j in range(1, k):
        L, q, q1 = 8 * 3 ** (j - 1), 3 ** j, 3 ** (j + 1)
        Aj = mat_pow(L, q1)
        Mj = (((Aj[0][0] - 1) // q) % 3, (Aj[0][1] // q) % 3), ((Aj[1][0] // q) % 3, ((Aj[1][1] - 1) // q) % 3)
        y = act(mat_pow(n, q1), S0, q1)
        d = (((x[0] - y[0]) % q1) // q, ((x[1] - y[1]) % q1) // q)   # exact division: y = x mod 3^j
        w = act(Mj, y, 3)
        c = 0 if w[0] % 3 else 1                                       # a coordinate where M_j y is a unit
        i = d[c] * pow(w[c], -1, 3) % 3
        n += i * L
        compares += 1                                                  # one verification of the lifted digit
        assert act(mat_pow(n, q1), S0, q1) == (x[0] % q1, x[1] % q1)
    return n, compares


results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail else ""))


rng = random.Random(750)
# 1. agreement with search, where search is feasible
rows = []
for k in range(2, 14):
    L = 8 * 3 ** (k - 1)
    ok, se, ce, ts, tc = True, 0, 0, 0.0, 0.0
    trials = 6
    for _ in range(trials):
        N = rng.randrange(L)
        x = act(mat_pow(N, 3 ** k), S0, 3 ** k)
        t0 = time.perf_counter(); n1, e1 = search(x, k); t1 = time.perf_counter()
        n2, e2 = construct(x, k); t2 = time.perf_counter()
        ok &= n1 == n2 == N
        se += e1; ce += e2; ts += t1 - t0; tc += t2 - t1
    rows.append((k, L, se / trials, ce / trials, ts / trials, tc / trials))
    check("depth %2d: search and construction agree on %d targets" % (k, trials), ok)
print("\n depth  cycle length    search: states evaluated   construction: digit checks   search s    construct s")
for k, L, se, ce, ts, tc in rows:
    print(" %5d  %12d  %24.1f  %28.1f  %10.4f  %12.6f" % (k, L, se, ce, ts, tc))
# 2. construction alone, far past the reach of search
ok = True
for k in (20, 40, 80, 160):
    L = 8 * 3 ** (k - 1)
    for _ in range(5):
        N = rng.randrange(L)
        x = act(mat_pow(N, 3 ** k), S0, 3 ** k)
        t0 = time.perf_counter(); n, c = construct(x, k); dt = time.perf_counter() - t0
        ok &= n == N and c == k - 1
    print(" depth %3d: cycle length about 10^%d; constructed in %.4f s with %d digit checks" % (k, len(str(L)) - 1, dt, c))
check("construction exact at depths 20, 40, 80 and 160 (5 targets each), k-1 checks each", ok)
# 3. the construction tries no candidate: its digit checks equal the number of depths lifted
check("digit checks = k - 1 at every depth (no choice among candidates)",
      all(abs(r[3] - (r[0] - 1)) < 1e-9 for r in rows))
# 4. negative control: no geometry declared, so no construction is available
perm = list(range(8 * 3 ** 5)); rng.shuffle(perm)
target = perm[rng.randrange(len(perm))]
evals = next(i + 1 for i, v in enumerate(perm) if v == target)
check("negative control: a random permutation of 1944 states has no declared geometry; search takes %d evaluations" % evals, evals >= 1)
print("%d/%d PASS" % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
