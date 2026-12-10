#!/usr/bin/env python3
"""CB-329 (Claude, 10 December 2026): independent examination and extension of CB-325 and CB-326.

Standard library plus numpy (vectorized lift ensembles). Exact integer arithmetic throughout.

  A  CB-326 re-implemented: the CRT / balanced-ternary coordinates of the rotation exponent at depths 1..8,
     truncation = projection, reflection = negation; each digit gate is left multiplication by one fixed rotation
     (no carries), so the gates are group operations; additive and first-detection costs.
  B  Visibility gap, exhaustive to depth 7: any rotation whose projection to depth j is nontrivial costs at least
     3^-(j-1) (additive and first-detection alike); the cheap fluxes are exactly the ones that depth j sees as flat.
  C  Ring dynamics never carry depth downward. Any law built from ring operations on Z[phi]/3^k (the native law,
     the network law of B-05) commutes with reduction to every shallower depth, so CB-326's causal invisibility
     already holds for the native law itself. Upward influence is generic: shallow digits steer deep ones (carries),
     whereas CB-326's layers are fully independent.
  D  Pathway A exists natively. A network law whose geometry is selected by a condition on deep digits does not
     commute with reduction; over the 531,441 depth-2 lifts of one depth-1 state, the depth-1 histories separate,
     until every hidden bit is revealed (19.02 bits, step 234). The pure ring law and a shallow selection reveal 0 bits.

    python3 claude_causal_depth_cb329.py
"""
import itertools, json, math, random, sys
import numpy as np

checks = 0
def ck(c, msg):
    global checks
    if not c:
        print('FAIL:', msg); sys.exit(1)
    checks += 1

# ---------------------------------------------------------------- A: CB-326 coordinates and gates
L = lambda k: 4 * 3**(k - 1)
def digits(k, a):
    z, d = a % 3**(k - 1), [a % 4]
    for _ in range(1, k):
        t = z % 3; t = -1 if t == 2 else t; d.append(t); z = (z - t) // 3
    return d
def encode(d):
    m = 3**(len(d) - 1); a3 = sum(x * 3**i for i, x in enumerate(d[1:])) % m
    for a in range(a3, 4 * m, m):
        if a % 4 == d[0]: return a
add_cost = lambda d: sum(3.0**-i for i, x in enumerate(d) if x)                 # CB-326, in units of the depth-1 cost
first_cost = lambda d: next((3.0**-i for i, x in enumerate(d) if x), 0.0)       # CB-325 first detection
for k in range(1, 9):
    n = L(k)
    for a in range(n):
        d = digits(k, a)
        ck(encode(d) == a, 'A CRT / balanced-ternary bijection')
        ck(all(digits(j, a % L(j)) == d[:j] for j in range(1, k)), 'A projection is truncation')
        nd = digits(k, (-a) % n)
        ck(nd == [(-d[0]) % 4] + [-x for x in d[1:]], 'A reflection negates every digit')
    # each digit move 0 -> +-1 is a ~ a + c_i with one fixed c_i: a group operation, never a carry
    for i in range(k):
        for sgn in (1, -1):
            unit = [0] * k
            unit[i] = sgn % 4 if i == 0 else sgn
            c = encode(unit)
            for a in range(n):
                d = digits(k, a)
                if d[i] == 0:
                    e = list(d); e[i] = unit[i]
                    ck(encode(e) == (a + c) % n, 'A the digit gate is multiplication by r^c_i')
    mins = min(add_cost(digits(k, a)) for a in range(1, n))
    ck(abs(mins - 3.0**-(k - 1)) < 1e-15, 'A minimum flux cost 3^-(k-1), loop 8/3^(k-1)')

# ---------------------------------------------------------------- B: the visibility gap
for k in range(2, 8):
    n = L(k)
    for a in range(1, n):
        d = digits(k, a)
        for j in range(1, k + 1):
            if any(d[:j]):                         # visible at depth j
                ck(add_cost(d) >= 3.0**-(j - 1) - 1e-15 and first_cost(d) >= 3.0**-(j - 1) - 1e-15, 'B visible flux is not cheap')
    cheap = [a2 for a2 in range(1, n) if add_cost(digits(k, a2)) < 3.0**-(k - 2) - 1e-15]
    ck(all(not any(digits(k, a2)[:k - 1]) for a2 in cheap), 'B the cheapest fluxes are flat one depth up')

# ---------------------------------------------------------------- C: ring dynamics commute with reduction
def mul(x, y, m): return ((x[0]*y[0] + x[1]*y[1]) % m, (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % m)
def addm(x, y, m): return ((x[0] + y[0]) % m, (x[1] + y[1]) % m)
def net_step(prev, cur, adj, m):
    out = []
    for i in range(len(cur)):
        S = (0, 0)
        for j in adj[i]: S = addm(S, cur[j], m)
        out.append(addm(prev[i], mul(cur[i], addm((1, 0), S, m), m), m))
    return cur, out
red = lambda xs, m: [(a % m, b % m) for a, b in xs]
rng = random.Random(329)
graphs = {'path3': [[1], [0, 2], [1]], 'triangle': [[1, 2], [0, 2], [0, 1]], 'K4': [[1, 2, 3], [0, 2, 3], [0, 1, 3], [0, 1, 2]]}
for M, m in ((9, 3), (27, 9), (27, 3), (81, 27)):
    for name, adj in graphs.items():
        for _ in range(3000):
            N = len(adj)
            p = [(rng.randrange(M), rng.randrange(M)) for _ in range(N)]; c = [(rng.randrange(M), rng.randrange(M)) for _ in range(N)]
            p2, c2 = net_step(p, c, adj, M)
            q2, d2 = net_step(red(p, m), red(c, m), adj, m)
            ck(red(c2, m) == d2, 'C the network law commutes with reduction mod %d -> %d' % (M, m))
# upward influence: the deep digit of the next state depends on the shallow digit of the present one
up = 0; tot = 0
for a, b in itertools.product(range(9), repeat=2):
    x = (a, b); y = ((a + 1) % 3 + 3 * (a // 3), b)      # same deep digit, different shallow digit
    fx, fy = mul((0, 1), x, 9), mul((0, 1), y, 9)
    tot += 1; up += (fx[0] // 3, fx[1] // 3) != (fy[0] // 3, fy[1] // 3)
ck(up > 0, 'C shallow digits steer deep digits (carries)')

# ---------------------------------------------------------------- D: a deep selection rule couples depths
def ensemble(shallow_prev, shallow_cur, adjA, adjB, T, select):
    """all depth-2 lifts of one depth-1 state of 3 cells; returns revealed bits per step"""
    N = 3
    lifts = np.array(list(itertools.product(range(3), repeat=4 * N)), dtype=np.int64)   # deep digits of a and b, prev and cur
    cnt = lifts.shape[0]
    def build(sh, off):
        A = np.empty((cnt, N), np.int64); B = np.empty((cnt, N), np.int64)
        for i in range(N):
            A[:, i] = sh[i][0] + 3 * lifts[:, off + 2 * i]; B[:, i] = sh[i][1] + 3 * lifts[:, off + 2 * i + 1]
        return A % 9, B % 9
    pa, pb = build(shallow_prev, 0); ca, cb = build(shallow_cur, 2 * N)
    keys = np.zeros(cnt, dtype=np.int64); bits = []
    mats = {}
    for nm_, adj in (('A', adjA), ('B', adjB)):
        Mx = np.zeros((N, N), np.int64)
        for i, nb in enumerate(adj):
            for j in nb: Mx[i, j] = 1
        mats[nm_] = Mx
    for t in range(T):
        use_B = select(ca, cb) if select else np.zeros(cnt, bool)
        Sa = np.where(use_B[:, None], ca @ mats['B'].T, ca @ mats['A'].T) % 9
        Sb = np.where(use_B[:, None], cb @ mats['B'].T, cb @ mats['A'].T) % 9
        fa, fb = (1 + Sa) % 9, Sb % 9                                  # 1 + S
        na = (pa + ca * fa + cb * fb) % 9                               # (a + b phi)(c + d phi) = ac + bd + (ad + bc + bd) phi
        nb_ = (pb + ca * fb + cb * fa + cb * fb) % 9
        pa, pb, ca, cb = ca, cb, na, nb_
        obs = ((ca % 3) * 3 + (cb % 3)) @ (9 ** np.arange(N))            # the depth-1 view of the new state
        keys = keys * 729 + obs
        keys = np.unique(keys, return_inverse=True)[1].astype(np.int64)  # relabel histories compactly
        _, counts = np.unique(keys, return_counts=True)
        p = counts / cnt
        bits.append(float(-(p * np.log2(p)).sum()))
    return bits, cnt
adjA, adjB = graphs['path3'], graphs['triangle']
sp = [(1, 0), (0, 1), (1, 1)]; sc = [(2, 1), (1, 2), (0, 1)]
deep_select = lambda ca, cb: (ca.sum(axis=1) % 9) == 0                  # a condition only depth 2 can read
shallow_select = lambda ca, cb: (ca.sum(axis=1) % 3) == 0               # a condition depth 1 can read
b_ring, cnt = ensemble(sp, sc, adjA, adjB, 40, None)
b_shallow, _ = ensemble(sp, sc, adjA, adjB, 40, shallow_select)
b_deep, _ = ensemble(sp, sc, adjA, adjB, 1500, deep_select)
ck(cnt == 3**12, 'D all 531,441 depth-2 lifts')
ck(max(b_ring) == 0 and max(b_shallow) == 0, 'D ring law and shallow selection: the depth-1 history reveals nothing (causal invisibility)')
ck(b_deep[-1] > 1 and b_deep[-1] <= math.log2(cnt), 'D deep selection: hidden digits influence the depth-1 history')
ck(all(b_deep[i] <= b_deep[i + 1] + 1e-12 for i in range(len(b_deep) - 1)), 'D revealed information never decreases')

print(json.dumps({'checks': checks,
                  'D_revealed_bits_deep_selection_at': {t: round(b_deep[t - 1], 4) for t in (1, 10, 40, 100, 200, 500, 1000, 1500)},
                  'D_ceiling_bits': round(b_deep[-1], 4), 'D_ceiling_reached_at_step': 1 + next(i for i, x in enumerate(b_deep) if abs(x - b_deep[-1]) < 1e-12),
                  'D_revealed_bits_ring_law': max(b_ring), 'D_revealed_bits_shallow_selection': max(b_shallow),
                  'D_hidden_bits_total': math.log2(cnt), 'C_upward_influence_fraction_native_law': up / tot}, indent=1))
print('CB-329 PASS (%d checks)' % checks)
