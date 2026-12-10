#!/usr/bin/env python3
"""CB-347 (Claude, 10 December 2026): independent examination and extension of CB-344 and CB-346.

Standard library plus numpy (for the depth-2 censuses). Exact integer arithmetic.

  A  CB-344 re-implemented: m' = Jm + Dx, x' = Ax + Em' over F3 for all 81 feedback matrices E; accessibility
     fraction census; the five nonzero E with 7/8. New: for each, whether the joint 4x4 map is similar over F3 to
     the passive one (E = 0), by the rank sequences of f(M)^k for every monic irreducible f of degree <= 4.
  B  CB-346 recounted by brute force: the reading at which the memory history first pins down E (3 or 4) or never,
     for every E and every nonzero x0, at depths 1 and 2.
  C  Law discovery through one coordinate (new). An observer that sees only the first coordinate a_t of an
     unknown linear law x -> Lx (all 2x2 matrices L, all starting states) can predict all future readings after
     at most four readings over F3; over Z/9 the census shows how many readings each case needs. The matrix itself
     is not identifiable this way: only its observable action, which is the law up to change of coordinates.

    python3 claude_reciprocal_law_cb347.py
"""
import itertools, json, sys
import numpy as np

checks = 0
def ck(c, msg):
    global checks
    if not c:
        print('FAIL:', msg); sys.exit(1)
    checks += 1

def matmul(X, Y, m):
    n = len(X); q = len(Y[0]); r = len(Y)
    return [[sum(X[i][k] * Y[k][j] for k in range(r)) % m for j in range(q)] for i in range(n)]
def rank_mod_p(M, p=3):
    M = [row[:] for row in M]; r = 0; rows = len(M); cols = len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, p)
        M[r] = [(v * inv) % p for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r

A = [[0, 1], [1, 1]]; J = [[0, 1], [1, 0]]; D = [[0, 1], [1, 0]]   # CB-344: D = J (the 7/8 coupling of CB-343)
def joint(E, m=3):
    # state (a, b, u, v): m' = J m + D x ; x' = A x + E m'
    M = [[0] * 4 for _ in range(4)]
    for col in range(4):
        e = [1 if i == col else 0 for i in range(4)]
        x, mm_ = e[:2], e[2:]
        m1 = [(sum(J[i][k] * mm_[k] for k in range(2)) + sum(D[i][k] * x[k] for k in range(2))) % m for i in range(2)]
        x1 = [(sum(A[i][k] * x[k] for k in range(2)) + sum(E[i][k] * m1[k] for k in range(2))) % m for i in range(2)]
        for i, v in enumerate(x1 + m1): M[i][col] = v
    return M

# ---------------------------------------------------------------- A: the accessibility census and similarity
def access(E, m=3):
    M = joint(E, m); I4 = [[int(i == j) for j in range(4)] for i in range(4)]
    P, Mt, full = 0, I4, 0
    while True:
        # memory block of M^t applied to (x0, 0): rows 2,3 cols 0,1
        K = [[Mt[2][0], Mt[2][1]], [Mt[3][0], Mt[3][1]]]
        full += ((K[0][0] * K[1][1] - K[0][1] * K[1][0]) % 3) != 0
        Mt = matmul(Mt, M, m); P += 1
        if Mt == I4: return full, P
# monic irreducible polynomials over F3 of degree <= 4
def polys(deg):
    for coeffs in itertools.product(range(3), repeat=deg): yield list(coeffs) + [1]   # c0 + c1 x + ... + x^deg
def has_root(p): return any(sum(c * x**i for i, c in enumerate(p)) % 3 == 0 for x in range(3))
def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i + j] = (r[i + j] + a * b) % 3
    return r
irr = [p for d in (1, 2, 3) for p in polys(d) if d == 1 or not has_root(p)]
red4 = set()
for p in irr:
    for q in irr:
        if len(p) + len(q) - 2 == 4: red4.add(tuple(pmul(p, q)))
irr += [p for p in polys(4) if not has_root(p) and tuple(p) not in red4]
ck(sum(1 for p in irr if len(p) - 1 == 1) == 3 and sum(1 for p in irr if len(p) - 1 == 2) == 3 and sum(1 for p in irr if len(p) - 1 == 3) == 8 and sum(1 for p in irr if len(p) - 1 == 4) == 18, 'A irreducible polynomials over F3: 3, 3, 8, 18')
def poly_at(p, M):
    n = len(M); R = [[0] * n for _ in range(n)]; Pw = [[int(i == j) for j in range(n)] for i in range(n)]
    for c in p:
        R = [[(R[i][j] + c * Pw[i][j]) % 3 for j in range(n)] for i in range(n)]; Pw = matmul(Pw, M, 3)
    return R
def similarity_invariant(M):
    inv = []
    for p in irr:
        F = poly_at(p, M); Fk = F; seq = []
        for _ in range(4): seq.append(rank_mod_p(Fk)); Fk = matmul(Fk, F, 3)
        inv.append(tuple(seq))
    return tuple(inv)
base_inv = similarity_invariant(joint([[0, 0], [0, 0]]))
census = {}; good = []
for e in itertools.product(range(3), repeat=4):
    E = [[e[0], e[1]], [e[2], e[3]]]
    full, P = access(E)
    census[(full, P)] = census.get((full, P), 0) + 1
    if full * 8 == 7 * P and any(e): good.append((e, similarity_invariant(joint(E)) == base_inv))
ck(len(good) == 5, 'A five nonzero feedback matrices keep 7/8 (CB-344)')
ck(access([[0, 1], [2, 0]], 9) == (21, 24) and access([[0, 1], [2, 0]], 27) == (63, 72), 'A E = [[0,1],[2,0]] keeps 7/8 at depths 2 and 3')
A_res = {'good': [{'E': list(e), 'similar_to_passive': s} for e, s in good],
         'census': {'%d/%d' % k: v for k, v in sorted(census.items(), key=lambda kv: kv[0][0] / kv[0][1])}}

# ---------------------------------------------------------------- B: CB-346 recounted by brute force
def recount(m):
    Es = np.array(list(itertools.product(range(m), repeat=4)), dtype=np.int64)       # E as (e00, e01, e10, e11)
    xs = [x for x in itertools.product(range(m), repeat=2) if x != (0, 0)]
    first = {3: 0, 4: 0, 'never': 0}
    for x0 in xs:
        a = np.full(len(Es), x0[0]); b = np.full(len(Es), x0[1]); u = np.zeros(len(Es), np.int64); v = np.zeros(len(Es), np.int64)
        hist = []
        for t in range(8):
            u, v = (v + b) % m, (u + a) % m                                   # m' = J m + D x
            a, b = (b + Es[:, 0] * u + Es[:, 1] * v) % m, (a + b + Es[:, 2] * u + Es[:, 3] * v) % m
            hist.append(u * m + v)
        H = np.stack(hist, axis=1)
        done = np.full(len(Es), -1)
        for T in range(1, 9):
            keys = H[:, :T] @ (m * m) ** np.arange(T)
            _, inv, cnt = np.unique(keys, return_inverse=True, return_counts=True)
            uniq = cnt[inv] == 1
            done[(done < 0) & uniq] = T
        for d in done:
            if d < 0: first['never'] += 1
            else: first[int(d)] = first.get(int(d), 0) + 1
    return first
B3 = recount(3)
ck(B3 == {3: 432, 4: 162, 'never': 54}, 'B depth 1: 432 at the third reading, 162 at the fourth, 54 never (CB-346)')
B9 = recount(9)
ck(B9 == {3: 314928, 4: 118098, 'never': 91854}, 'B depth 2: 314,928 / 118,098 / 91,854 (CB-346)')

# ---------------------------------------------------------------- C: discovering a law through one coordinate
def one_coordinate(m, T):
    """keys are exact base-m encodings of reading prefixes (m^T < 2^63); 'the future' means the first T readings"""
    Ls = np.array(list(itertools.product(range(m), repeat=4)), dtype=np.int64)
    keys = []
    for x0 in itertools.product(range(m), repeat=2):
        a = np.full(len(Ls), x0[0]); b = np.full(len(Ls), x0[1]); pref = []; k = np.zeros(len(Ls), np.int64)
        for t in range(T):
            k = k * m + a; pref.append(k.copy())
            a, b = (Ls[:, 0] * a + Ls[:, 1] * b) % m, (Ls[:, 2] * a + Ls[:, 3] * b) % m
        keys.append(np.stack(pref, axis=1))
    K = np.concatenate(keys)
    full = np.unique(K[:, -1], return_inverse=True)[1].ravel()
    need = np.full(len(K), -1)
    for r in range(1, T + 1):
        pre = np.unique(K[:, r - 1], return_inverse=True)[1].ravel()
        pairs = np.unique(pre * (full.max() + 1) + full)
        per_prefix = np.bincount(pairs // (full.max() + 1), minlength=pre.max() + 1)
        newly = (need < 0) & (per_prefix[pre] == 1)
        need[newly] = r
        if (need >= 0).all(): break
    hist = {int(k): int(v) for k, v in zip(*np.unique(need, return_counts=True))}
    return hist, int(full.max() + 1), len(K)
C3, cls3, n3 = one_coordinate(3, 39)
ck(max(C3) <= 4 and -1 not in C3, 'C over F3 four readings always suffice to predict every future reading')
C9, cls9, n9 = one_coordinate(9, 19)
ck(-1 not in C9, 'C over Z/9 every case is predictable within the 19 readings examined')
print(json.dumps({'checks': checks, 'A_cb344': A_res, 'B_cb346_depth1': B3, 'B_cb346_depth2': B9,
                  'C_one_coordinate_F3': {'readings_needed': C3, 'observable_laws': cls3, 'cases': n3},
                  'C_one_coordinate_Z9': {'readings_needed': C9, 'observable_laws': cls9, 'cases': n9}}, indent=1, default=str))
print('CB-347 PASS (%d checks)' % checks)
