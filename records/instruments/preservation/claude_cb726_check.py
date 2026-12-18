#!/usr/bin/env python3
"""claude_cb726_check.py -- Claude's recomputation of CB-723 (sections 3 and 6), CB-724 and CB-725.

Standard library only. Exhaustive wherever the space is finite; every line printed is a check that
either passes (OK) or fails (FAIL), and the exit code is the number of failures.

  CB-723 s3: A = [[0,1],[1,1]] mod 9: det A = -1, A^6, A^12 = -I, A^24 = I, A^8 != I; N(Tx) = -N(x)
             for all 81 states; the orbit-length census of T on (Z/9)^2 (24 is not every first return).
  CB-723 s6: pi(a,b) = a is not injective, (pi(x), pi(Tx)) is (all 81 states).
  CB-724:    the CB-724 witness replayed in Python (729 pairs, 27 traces, 27 per trace); the semantic
             channel is unchanged by every rhetorical stream; s_t = b_(t+1) - a_t - b_t recovers s;
             endpoint fibres have q^(n-2) members (q = 3, n = 2..6; q = 9, n = 2..3; every start).
  CB-725:    two observations p1 = s + r, p2 = s + c r over Z/3^k: candidates per observation pair are
             3^min(k, v3(c-1)) for every c (brute force k = 1..3 over all (s, r, c); kernel count k = 4);
             the mod-9 table (unique for c in {0,2,3,5,6,8}; 3 for c in {4,7}; 9 for c = 1);
             injectivity over Z/9 of 2x2 and 3x2 matrices equals full column rank mod 3 (exhaustive).
Run: python3 records/instruments/preservation/claude_cb726_check.py
"""
import itertools, sys

FAIL = 0
def check(label, ok):
    global FAIL
    print(('OK   ' if ok else 'FAIL ') + label)
    if not ok:
        FAIL += 1

def matmul(X, Y, m):
    return [[sum(X[i][t] * Y[t][j] for t in range(2)) % m for j in range(2)] for i in range(2)]
def matpow(X, e, m):
    R = [[1, 0], [0, 1]]
    for _ in range(e):
        R = matmul(R, X, m)
    return R

# ---------------- CB-723 section 3 ----------------
A = [[0, 1], [1, 1]]
check('CB-723 s3: det A = -1', A[0][0] * A[1][1] - A[0][1] * A[1][0] == -1)
check('CB-723 s3: A^6 = [[5,8],[8,13]] over Z', matpow(A, 6, 10**9) == [[5, 8], [8, 13]])
check('CB-723 s3: A^6 = [[5,8],[8,4]] mod 9', matpow(A, 6, 9) == [[5, 8], [8, 4]])
check('CB-723 s3: A^12 = -I mod 9', matpow(A, 12, 9) == [[8, 0], [0, 8]])
check('CB-723 s3: A^24 = I mod 9', matpow(A, 24, 9) == [[1, 0], [0, 1]])
check('CB-723 s3: 24 is the least e > 0 with A^e = I mod 9',
      [e for e in range(1, 25) if matpow(A, e, 9) == [[1, 0], [0, 1]]] == [24])
check('CB-725 control: A^8 != I mod 9 (A^8 = [[4,3],[3,7]])', matpow(A, 8, 9) == [[4, 3], [3, 7]])
T = lambda a, b, m=9: (b, (a + b) % m)
N = lambda a, b, m=9: (a * a + a * b - b * b) % m
check('CB-723 s3: N(Tx) = -N(x) mod 9 for all 81 states',
      all(N(*T(a, b)) == (-N(a, b)) % 9 for a in range(9) for b in range(9)))
census = {}
for a in range(9):
    for b in range(9):
        x, n = T(a, b), 1
        while x != (a, b):
            x, n = T(*x), n + 1
        census[n] = census.get(n, 0) + 1
print('     orbit-length census of T on (Z/9)^2 (first-return length: number of states):', dict(sorted(census.items())))
check('CB-723 s3: (0,0) fixed; every first return divides 24; not all equal 24',
      census.get(1) == 1 and all(24 % L == 0 for L in census) and set(census) != {24})

# ---------------- CB-723 section 6 ----------------
pi = lambda x: x[0]
check('CB-723 s6: pi(2,5) = pi(2,6) = 2, pi(T(2,5)) = 5, pi(T(2,6)) = 6',
      pi((2, 5)) == pi((2, 6)) == 2 and pi(T(2, 5)) == 5 and pi(T(2, 6)) == 6)
pairs = {(pi((a, b)), pi(T(a, b))) for a in range(9) for b in range(9)}
check('CB-723 s6: (pi(x), pi(Tx)) is injective on all 81 states', len(pairs) == 81)

# ---------------- CB-724 ----------------
def step(state, v, q):
    a, b = state
    return (b, (a + b + v) % q)
def trace(u, q, start=(0, 0)):
    out, st = [], start
    for v in u:
        st = step(st, v, q)
        out.append(st)
    return tuple(out)
S3 = list(itertools.product(range(3), repeat=3))
counts = {}
for s in S3:
    for r in S3:
        u = tuple((x + y) % 3 for x, y in zip(s, r))
        counts[trace(u, 3)] = counts.get(trace(u, 3), 0) + 1
check('CB-724 witness: 729 pairs, 27 distinct mixed traces, 27 decompositions each',
      sum(counts.values()) == 729 and len(counts) == 27 and set(counts.values()) == {27})
# semantic channel invariance: joint system (x driven by s, y driven by r); x-trace unchanged by every r
def joint(s, r, q, x0, y0):
    x, y, out = x0, y0, []
    for a, b in zip(s, r):
        x, y = step(x, a, q), step(y, b, q)
        out.append(x)
    return tuple(out)
inv = all(len({joint(s, r, 3, x0, (1, 2)) for r in S3}) == 1
          for s in S3 for x0 in itertools.product(range(3), repeat=2))
check('CB-724: semantic trace x unchanged under all 27 rhetorical streams r (q = 3, n = 3, all starts)', inv)
# recovery s_t = b_(t+1) - a_t - b_t, all starts and streams, q = 9, n = 3
rec = True
for x0 in itertools.product(range(9), repeat=2):
    for s in itertools.product(range(9), repeat=3):
        tr = (x0,) + trace(s, 9, x0)
        if tuple((tr[t + 1][1] - tr[t][0] - tr[t][1]) % 9 for t in range(3)) != s:
            rec = False
check('CB-724: s_t = b_(t+1) - a_t - b_t recovers s exactly (q = 9, n = 3, all 81 starts)', rec)
def fibres_ok(q, n):
    for x0 in itertools.product(range(q), repeat=2):
        f = {}
        for s in itertools.product(range(q), repeat=n):
            e = trace(s, q, x0)[-1]
            f[e] = f.get(e, 0) + 1
        if len(f) != q * q or set(f.values()) != {q ** (n - 2)}:
            return False
    return True
for q, n in [(3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (9, 2), (9, 3)]:
    check('CB-724: endpoint fibres have q^(n-2) members, q = %d, n = %d, every start' % (q, n), fibres_ok(q, n))
check('CB-724: det [AB B] = 1 with AB = (1,1), B = (0,1)', 1 * 1 - 0 * 1 == 1)
# mixed-stream gauge: every mixed stream u has q^n decompositions (s, r) with s + r = u (q = 9, n = 2)
dec = {}
for s in itertools.product(range(9), repeat=2):
    for r in itertools.product(range(9), repeat=2):
        u = tuple((x + y) % 9 for x, y in zip(s, r))
        dec[u] = dec.get(u, 0) + 1
check('CB-724: each mixed stream of length 2 over Z/9 has 81 = q^n decompositions', set(dec.values()) == {81} and len(dec) == 81)

# ---------------- CB-725 ----------------
def v3(x):
    if x == 0:
        return 10**9
    v = 0
    while x % 3 == 0:
        x //= 3; v += 1
    return v
for k in (1, 2, 3):
    m = 3 ** k
    good = True
    for c in range(m):
        d = min(k, v3((c - 1) % m))
        for s in range(m):
            for r in range(m):
                p1, p2 = (s + r) % m, (s + c * r) % m
                cand = [(s2, r2) for r2 in range(m) for s2 in [(p1 - r2) % m] if (s2 + c * r2) % m == p2]
                if len(cand) != 3 ** d:
                    good = False
                mod = 3 ** (k - d)
                if any((s2 - s) % mod or (r2 - r) % mod for s2, r2 in cand):
                    good = False
    check('CB-725: k = %d, all (s, r, c): 3^min(k, v3(c-1)) candidates, all equal (s, r) mod 3^(k-d)' % k, good)
m, k = 81, 4
good = all(sum(1 for h in range(m) if ((c - 1) * h) % m == 0) == 3 ** min(k, v3((c - 1) % m)) for c in range(m))
check('CB-725: k = 4, kernel of (c-1) on Z/81 has 3^min(4, v3(c-1)) elements for all 81 c', good)
table = {c: sum(1 for h in range(9) if ((c - 1) * h) % 9 == 0) for c in range(9)}
print('     mod-9 candidate counts by c:', table)
check('CB-725 mod-9 table: unique for c in {0,2,3,5,6,8}; 3 for {4,7}; 9 for c = 1',
      all(table[c] == 1 for c in (0, 2, 3, 5, 6, 8)) and table[4] == table[7] == 3 and table[1] == 9)
# injectivity over Z/9 equals full column rank mod 3 (exhaustive 2x2 and 3x2)
def rank_mod3(M):
    rows = [list(r) for r in M]; rk = 0; ncol = len(rows[0])
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] % 3), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = 1 if rows[rk][col] % 3 == 1 else 2
        rows[rk] = [(x * inv) % 3 for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] % 3:
                f = rows[i][col]
                rows[i] = [(x - f * y) % 3 for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
NZ = [v for v in itertools.product(range(9), repeat=2) if v != (0, 0)]
for nrows in (2, 3):
    agree = True; inj_count = 0
    for entries in itertools.product(range(9), repeat=2 * nrows):
        M = [entries[2 * i:2 * i + 2] for i in range(nrows)]
        full = rank_mod3(M) == 2
        inj = not any(all((row[0] * v[0] + row[1] * v[1]) % 9 == 0 for row in M) for v in NZ)
        inj_count += inj
        if inj != full:
            agree = False; break
    check('CB-725: %dx2 over Z/9 (all %d matrices): injective iff full column rank mod 3 (%d injective)'
          % (nrows, 9 ** (2 * nrows), inj_count), agree)

print('failures:', FAIL)
sys.exit(FAIL)
