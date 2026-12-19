#!/usr/bin/env python3
"""CB-749: independent replay of ChatGPT Geometry-First XVI to XXI.

Written from the statements in the records, not from ChatGPT's code. The
native set is S = {0,5,8,12,18} on Z/24 (anchor, Yang +5, 4D +8, Antipode +12,
Yin +18). R_s(t) counts x in s with x+t in s; C_s(t,u) counts x in s with
x+t and x+u in s. Run: python3 claude_cb749_check.py   (exit 0 when all pass)
"""
from itertools import combinations
from fractions import Fraction
import random
import sys

N = 24
S = (0, 5, 8, 12, 18)
results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail else ""))


def R(s, t):
    ss = set(s)
    return sum(1 for x in s if (x + t) % N in ss)


def C(s, t, u):
    ss = set(s)
    return sum(1 for x in s if (x + t) % N in ss and (x + u) % N in ss)


def translates(s):
    return {tuple(sorted((x + k) % N for x in s)) for k in range(N)}


ALL = list(combinations(range(N), 5))
TR = translates(S)
REFL = tuple(sorted((-x) % N for x in S))
REFL_TR = translates(REFL)
DIH = TR | REFL_TR
PAIRS = list(range(1, 13))
TRIPLES = [(3, 7), (3, 13), (3, 19)]

check("five-sets", len(ALL) == 42504, str(len(ALL)))
check("dihedral class of S has 48 members", len(DIH) == 48, str(len(DIH)))

# ---------- XVI ----------
pairsig = {s: tuple(R(s, t) for t in PAIRS) for s in ALL}
ps = pairsig[S]
d12 = {s: sum(a != b for a, b in zip(pairsig[s], ps)) for s in ALL}
near = [s for s in ALL if s not in DIH and d12[s] <= 2]
mind = min(d12[s] for s in ALL if s not in DIH)
check("XVI: 192 non-dihedral rivals at pairwise distance 2 (the minimum)",
      len(near) == 192 and mind == 2 and all(d12[s] == 2 for s in near),
      f"count {len(near)}, min {mind}")
offs = list(combinations(range(1, N), 2))
check("XVI: 253 unordered distinct nonzero offset pairs", len(offs) == 253)
sep = [q for q in offs if all(C(s, *q) != C(S, *q) for s in near)]
claimed = [(3, 7), (3, 13), (3, 19), (4, 21), (5, 8), (10, 21), (11, 14), (16, 21), (17, 20)]
check("XVI: exactly nine offset pairs separate all 192", sorted(sep) == claimed, str(sep))
check("XVI: each of the nine has native count 1, reflection 0",
      all(C(S, *q) == 1 and C(REFL, *q) == 0 for q in claimed))
CH15 = [("R", t) for t in PAIRS] + [("C", q) for q in TRIPLES]


def sig(s, chans):
    return tuple(R(s, c[1]) if c[0] == "R" else C(s, *c[1]) for c in chans)


sig15 = {s: sig(s, CH15) for s in ALL}
t15 = sig15[S]
d15 = {s: sum(a != b for a, b in zip(sig15[s], t15)) for s in ALL}
hist = {}
for s in ALL:
    if s not in TR:
        hist[d15[s]] = hist.get(d15[s], 0) + 1
want = dict(zip(range(3, 16), [24, 48, 792, 792, 3600, 4800, 8424, 8544, 8040, 4848, 1776, 552, 240]))
check("XVI: 15-channel histogram over the 42480 non-translations", hist == want, str(sorted(hist.items())))
check("XVI: the 24 at distance 3 are the reflections",
      sorted(s for s in ALL if s not in TR and d15[s] == 3) == sorted(REFL_TR))
# reflection differs from S only on triple channels, so >= 3 triple channels are needed
check("XVI: reflection agrees with S on all 12 pair channels", pairsig[REFL] == ps)

# ---------- XVII ----------
masks = set()
for s in ALL:
    if s in TR:
        continue
    m = 0
    for i, (a, b) in enumerate(zip(sig15[s], t15)):
        if a != b:
            m |= 1 << i
    masks.add(m)
minimal = [m for m in masks if not any(o != m and (o & m) == o for o in masks)]
check("XVII: 1075 distinct mismatch masks, 83 inclusion-minimal",
      len(masks) == 1075 and len(minimal) == 83, f"{len(masks)}, {len(minimal)}")
best, opts = 99, []
for q in range(1, 1 << 15):
    pc = bin(q).count("1")
    if pc > best:
        continue
    if all(bin(q & m).count("1") >= 3 for m in minimal):
        if pc < best:
            best, opts = pc, [q]
        else:
            opts.append(q)
names = [("R%d" % c[1]) if c[0] == "R" else ("C%d,%d" % c[1]) for c in CH15]
example = {"R1", "R2", "R3", "R6", "R7", "R8", "R12", "C3,7", "C3,13", "C3,19"}
optsets = [{names[i] for i in range(15) if q >> i & 1} for q in opts]
check("XVII: minimum 10 channels, four optimal schedules", best == 10 and len(opts) == 4,
      f"min {best}, {len(opts)} optima")
check("XVII: the stated example is optimal", example in optsets)
# extra: does every optimum keep all three triple channels?
check("XVII (added): every optimum keeps all three triple channels",
      all({"C3,7", "C3,13", "C3,19"} <= o for o in optsets))

# ---------- XVIII ----------
CH10 = [("R", t) for t in (1, 2, 3, 6, 7, 8, 12)] + [("C", q) for q in TRIPLES]
v = sig(S, CH10)
h18 = {}
for x in S:
    for y in range(N):
        if y in S:
            continue
        b = tuple(sorted([z for z in S if z != x] + [y]))
        d = sum(a != c for a, c in zip(sig(b, CH10), v))
        h18[d] = h18.get(d, 0) + 1
check("XVIII: 95 relocations, histogram 3:12,4:31,5:22,6:16,7:8,8:6",
      h18 == {3: 12, 4: 31, 5: 22, 6: 16, 7: 8, 8: 6}, str(sorted(h18.items())))
b01 = tuple(sorted([5, 8, 12, 18, 1]))
check("XVIII: 0->1 gives signature [0,0,1,1,3,0,0,1,1,0], distance 5",
      list(sig(b01, CH10)) == [0, 0, 1, 1, 3, 0, 0, 1, 1, 0]
      and sum(a != c for a, c in zip(sig(b01, CH10), v)) == 5)
# 2f+1 majority with f=1, by exhaustive small model over values {S, B}
ok = True
for faulty in range(3):
    reps = ["S"] * 3
    reps[faulty] = "B"
    ok &= max(set(reps), key=reps.count) == "S"
two_world_a, two_world_b = ["S", "B"], ["B", "S"]  # truth S w/ replica 2 faulty; truth B w/ replica 1 faulty
check("XVIII: 3 replicas recover one fault; 2 replicas give the same view in two worlds",
      ok and sorted(two_world_a) == sorted(two_world_b))

# ---------- XIX ----------
for q in (9, 27, 81, 243):
    rows = [(1, 0), (0, 1), (1, 1), (1, 2)]
    ok_all = True
    # distance of the code: two distinct states agree on at most one observation
    for i, j in combinations(range(4), 2):
        (a1, b1), (a2, b2) = rows[i], rows[j]
        det = (a1 * b2 - a2 * b1) % q
        ok_all &= det % 3 != 0  # a unit of Z/3^k (the pair (a, a+2b) has det 2)
    check(f"XIX q={q}: every pair of rows has a unit determinant", ok_all)
rng = random.Random(749)


def decode(y, q):
    rows = [(1, 0), (0, 1), (1, 1), (1, 2)]
    cands = set()
    for i, j in combinations(range(4), 2):
        (a1, b1), (a2, b2) = rows[i], rows[j]
        det = (a1 * b2 - a2 * b1) % q
        inv = pow(det, -1, q)
        a = (b2 * y[i] - b1 * y[j]) * inv % q
        b = (a1 * y[j] - a2 * y[i]) * inv % q
        cands.add((a, b))
    good = [c for c in cands
            if sum((r[0] * c[0] + r[1] * c[1]) % q != y[k] for k, r in enumerate(rows)) <= 1]
    return good, len(cands)


for q in (9, 27, 81, 243):
    ok, maxc = True, 0
    for pos in range(4):           # balanced: every error position equally often
        for _ in range(64):
            a, b = rng.randrange(q), rng.randrange(q)
            y = [a % q, b % q, (a + b) % q, (a + 2 * b) % q]
            y[pos] = (y[pos] + 1 + rng.randrange(q - 1)) % q
            good, nc = decode(y, q)
            maxc = max(maxc, nc)
            ok &= good == [(a, b)]
    check(f"XIX q={q}: 256 balanced one-error cases decoded uniquely", ok, f"max distinct candidates {maxc}")
check("XIX: candidate-check ratio at q=243 is 243^2/4 = 14762.25", Fraction(243 ** 2, 4) == Fraction(5904900, 400))

# ---------- XX ----------


def tomo(n, rng):
    X = [[[rng.randrange(10) for _ in range(n)] for _ in range(n)] for _ in range(n)]
    sx = [[sum(X[i][j][k] for i in range(n)) for k in range(n)] for j in range(n)]
    sy = [[sum(X[i][j][k] for j in range(n)) for k in range(n)] for i in range(n)]
    sz = [[sum(X[i][j][k] for k in range(n)) for j in range(n)] for i in range(n)]
    L = n - 1
    Y = [[[None] * n for _ in range(n)] for _ in range(n)]
    for i in range(L):
        for j in range(L):
            for k in range(L):
                Y[i][j][k] = X[i][j][k]          # measured interior
    for i in range(L):
        for j in range(L):
            Y[i][j][L] = sz[i][j] - sum(Y[i][j][k] for k in range(L))
    for i in range(L):
        for k in range(n):
            Y[i][L][k] = sy[i][k] - sum(Y[i][j][k] for j in range(L))
    for j in range(n):
        for k in range(n):
            Y[L][j][k] = sx[j][k] - sum(Y[i][j][k] for i in range(L))
    return Y == X


ok = True
for n in (2, 3, 5, 9):
    for _ in range(16):
        ok &= tomo(n, rng)
check("XX: interior plus three line-sum families reconstructs every cube (n=2,3,5,9)", ok)
check("XX: derived voxels 3n^2-3n+1 = 7,19,61,217,817",
      [3 * n * n - 3 * n + 1 for n in (2, 3, 5, 9, 17)] == [7, 19, 61, 217, 817])
# kernel dimension (n-1)^3 by rank of the line-sum map, n=3, exact rational elimination
n = 3
idx = {(i, j, k): a for a, (i, j, k) in enumerate((i, j, k) for i in range(n) for j in range(n) for k in range(n))}
rows = []
for j in range(n):
    for k in range(n):
        rows.append([1 if (jj == j and kk == k) else 0 for (ii, jj, kk) in idx])
for i in range(n):
    for k in range(n):
        rows.append([1 if (ii == i and kk == k) else 0 for (ii, jj, kk) in idx])
for i in range(n):
    for j in range(n):
        rows.append([1 if (ii == i and jj == j) else 0 for (ii, jj, kk) in idx])
M = [[Fraction(x) for x in r] for r in rows]
rank, col = 0, 0
for col in range(len(idx)):
    piv = next((r for r in range(rank, len(M)) if M[r][col] != 0), None)
    if piv is None:
        continue
    M[rank], M[piv] = M[piv], M[rank]
    for r in range(len(M)):
        if r != rank and M[r][col] != 0:
            f = M[r][col] / M[rank][col]
            M[r] = [a - f * b for a, b in zip(M[r], M[rank])]
    rank += 1
check("XX: n=3 kernel dimension 27 - rank = 8 = (n-1)^3", 27 - rank == 8, f"rank {rank}")

# ---------- XXI (arrived during CB-749) ----------
from collections import deque


def xxi(n):
    nb = lambda u: {(u + 1) % n, (u - 1) % n, (u + n // 2) % n}
    edges = sum(len(nb(u)) for u in range(n)) // 2
    cases, bad, worst = 0, 0, 0
    for a in range(-1, n):
        for b in range(a + 1, n):
            dead = {x for x in (a, b) if x >= 0}
            alive = [u for u in range(n) if u not in dead]
            cases += 1
            for src in alive:
                dist = {src: 0}
                dq = deque([src])
                while dq:
                    u = dq.popleft()
                    for w in nb(u):
                        if w not in dead and w not in dist:
                            dist[w] = dist[u] + 1
                            dq.append(w)
                if len(dist) != len(alive):
                    bad += 1
                worst = max(worst, max(dist.values()))
    return edges, cases, bad, worst


res = {n: xxi(n) for n in (8, 12, 24, 48)}
check("XXI: edges 12,18,36,72; 36,78,300,1176 one- and two-vertex deletions (1590); none disconnected",
      [res[n][0] for n in res] == [12, 18, 36, 72] and [res[n][1] for n in res] == [36, 78, 300, 1176]
      and all(res[n][2] == 0 for n in res), str(res))
check("XXI: worst diameters under faults 3,5,11,23", [res[n][3] for n in res] == [3, 5, 11, 23])

print(f"{sum(results)}/{len(results)} PASS")
sys.exit(0 if all(results) else 1)
