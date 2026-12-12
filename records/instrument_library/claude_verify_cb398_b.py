# CB-398 — Claude. Independent verification of CB-379 to CB-397, part B.
# Run: python3 -I records/instrument_library/claude_verify_cb398_b.py OUT.json   (imports numpy)
"""CB-398 independent verification, part B: CB-385 to CB-389.
Written from the reports' statements (Python + NumPy); the ChatGPT instruments were not consulted."""
import itertools, math, json, sys
from collections import Counter, defaultdict
import numpy as np

R, out = {}, {}

# ---------- CB-385 (mod 9, 24 phases) ----------
S = [(a, b) for a in range(9) for b in range(9)]
T = lambda s: (s[1], (s[0] + s[1]) % 9)
orb = {}
for s in S:
    x, q = s, []
    for _ in range(24): q.append(x[0]); x = T(x)
    orb[s] = q
def hist(m, s): return tuple(((m >> (a - 1)) & 1) if a else 0 for a in orb[s])
def coll(m):
    g = defaultdict(list)
    for s in S: g[hist(m, s)].append(s)
    return {frozenset(p) for v in g.values() for p in itertools.combinations(v, 2)}
masks = [1, 4, 24, 36, 37, 60, 66, 73, 90, 109, 129, 219]
C = {m: coll(m) for m in masks}
out['385_counts'] = [len(C[m]) for m in masks]
R['385 collision counts 36,72,96,184,4,40,96,324,72,76,96,648'] = out['385_counts'] == [36, 72, 96, 184, 4, 40, 96, 324, 72, 76, 96, 648]
inter = set.intersection(*[C[m] for m in masks if m != 4])
want = {frozenset(p) for p in [((0, 3), (0, 6)), ((3, 0), (6, 0)), ((3, 3), (6, 6)), ((3, 6), (6, 3))]}
R['385 intersection of all but the hub = four antipodal pairs of 3W minus 0'] = inter == want
leaves, nonleaves = [1, 24, 37, 60, 66, 90, 129], [36, 73, 109, 219]
R['385 hub collisions disjoint from the seven leaves'] = all(not (C[4] & C[m]) for m in leaves)
R['385 hub collisions contained in the four non-leaves'] = all(C[4] <= C[m] for m in nonleaves)
same4 = [m for m in range(256) if coll(m) == C[4]]
out['385_hub_rules'] = same4
R['385 hub rules 4,32,77,105,150,178,223,251'] = same4 == [4, 32, 77, 105, 150, 178, 223, 251]
scal = lambda s, c: ((s[0] * c) % 9, (s[1] * c) % 9)
prim = [s for s in S if s[0] % 3 or s[1] % 3]
trip = {frozenset(p) for s in prim for p in itertools.combinations({scal(s, c) for c in (1, 4, 7)}, 2)}
R['385 hub collisions = the 72 pairs inside primitive {1,4,7}-scalar triples'] = C[4] == trip and len(trip) == 72

# ---------- CB-386 / CB-387 (mod 3^k, L = 8*3^(k-1)) ----------
def histories(k, channels):
    m = 3 ** k; L = 8 * 3 ** (k - 1)
    a = np.repeat(np.arange(m, dtype=np.int64), m); b = np.tile(np.arange(m, dtype=np.int64), m)
    H = [np.zeros(m * m, dtype=np.uint64) for _ in channels]   # rolling 64-bit hash of each channel's history
    H2 = [np.zeros(m * m, dtype=np.uint64) for _ in channels]
    first = {}
    prefix = None
    for t in range(L):
        for i, ch in enumerate(channels):
            o = ch(a, m).astype(np.uint64)
            H[i] = H[i] * np.uint64(1000003) + o + np.uint64(1)
            H2[i] = H2[i] * np.uint64(998244353) + o * np.uint64(7) + np.uint64(3)
        a, b = b, (a + b) % m
    return [np.stack([H[i], H2[i]], 1) for i in range(len(channels))]
def ncls(arrs):
    return len(np.unique(np.concatenate(arrs, 1), axis=0))
eq = lambda tgt: (lambda a, m: a == tgt)
rows = {}
for k in range(1, 6):
    tg = [3 ** v for v in range(k)]
    hs = histories(k, [eq(t) for t in tg])
    rows[k] = dict(highest=ncls([hs[-1]]), unit=ncls([hs[0]]), unit_highest=ncls([hs[0], hs[-1]]), all=ncls(hs),
                   omit=[ncls([h for j, h in enumerate(hs) if j != i]) for i in range(k)] if k == 5 else None)
out['386'] = rows
R['386 highest-target counts 9,33,105,321,969 = 4m-3'] = [rows[k]['highest'] for k in range(1, 6)] == [9, 33, 105, 321, 969] == [4 * 3 ** k - 3 for k in range(1, 6)]
R['386 unit-target counts 9,73,649,5833,52489'] = [rows[k]['unit'] for k in range(1, 6)] == [9, 73, 649, 5833, 52489]
R['386 unit+highest counts 9,81,681,5937,52809'] = [rows[k]['unit_highest'] for k in range(1, 6)] == [9, 81, 681, 5937, 52809]
R['386 all valuation targets identify every state, k=1..5'] = all(rows[k]['all'] == 9 ** k for k in range(1, 6))
R['386 k5 omission counts [24057,55161,58617,59001,59041]'] = rows[5]['omit'] == [24057, 55161, 58617, 59001, 59041]

# CB-387: one compressed channel a in {1,3,...,3^(k-1)}
def compressed(k):
    tg = [3 ** v for v in range(k)]
    return lambda a, m: np.isin(a, tg)
def prefix_min(k):
    m = 3 ** k; L = 8 * 3 ** (k - 1)
    a = np.repeat(np.arange(m, dtype=np.int64), m); b = np.tile(np.arange(m, dtype=np.int64), m)
    h1 = np.zeros(m * m, np.uint64); h2 = np.zeros(m * m, np.uint64); f = compressed(k)
    for t in range(L):
        o = f(a, m).astype(np.uint64)
        h1 = h1 * np.uint64(1000003) + o + np.uint64(1); h2 = h2 * np.uint64(998244353) + o * np.uint64(7) + np.uint64(3)
        if len(np.unique(np.stack([h1, h2], 1), axis=0)) == m * m: return t + 1, True
        a, b = b, (a + b) % m
    return None, False
c387 = {k: ncls(histories(k, [compressed(k)])) for k in range(1, 6)}
p387 = {k: prefix_min(k)[0] for k in range(1, 6)}
mod3 = ncls(histories(3, [lambda a, m: a % 3 == 1]))
out['387'] = dict(classes=c387, min_prefix=p387, control_mod3_eq1_k3=mod3)
R['387 compressed channel injective k=1..5 (9,81,729,6561,59049)'] = all(c387[k] == 9 ** k for k in range(1, 6))
R['387 minimal consecutive prefixes 5,17,46,138,426'] = [p387[k] for k in range(1, 6)] == [5, 17, 46, 138, 426]
R['387 control a mod 3 = 1 gives exactly 9 classes'] = mod3 == 9
A = np.array([[0, 1], [1, 1]], dtype=object)
def mpow(M, e, mod):
    Rm = np.array([[1, 0], [0, 1]], dtype=object); B = M.copy()
    while e:
        if e & 1: Rm = (Rm @ B) % mod
        B = (B @ B) % mod; e >>= 1
    return Rm
A8 = mpow(A, 8, 10 ** 9); Bm = (A8 - np.eye(2, dtype=object)) // 3
R['387 A^8 = I + 3B with B = [[4,7],[7,11]]'] = Bm.tolist() == [[4, 7], [7, 11]] and ((A8 - np.eye(2, dtype=object)) % 3 == 0).all()
R['387 A^(8*3^s) = I + 3^(s+1) B mod 3^(s+2), s=0..6'] = all(
    (mpow(A, 8 * 3 ** s, 3 ** (s + 2)) % 3 ** (s + 2) == (np.eye(2, dtype=object) + 3 ** (s + 1) * Bm) % 3 ** (s + 2)).all() for s in range(7))
rot = lambda X: {frozenset((x + r) % 8 for x in X) for r in range(8)}
R['387 the 16 rotations of {0,1,2,5} and {0,1,2,3,5} are distinct; {0,2,3} has 8'] = len(rot({0, 1, 2, 5}) | rot({0, 1, 2, 3, 5})) == 16 and len(rot({0, 2, 3})) == 8

# minimal history period of primitive states at depth j equals L_j (checked j = 1..4)
def periods_ok(j):
    m = 3 ** j; L = 8 * 3 ** (j - 1); f = compressed(j); ok = True
    for a0 in range(m):
        for b0 in range(m):
            if a0 % 3 == 0 and b0 % 3 == 0: continue
            x, h = (a0, b0), []
            for _ in range(L): h.append(bool(f(np.array([x[0]]), m)[0])); x = (x[1], (x[0] + x[1]) % m)
            per = next(p for p in range(1, L + 1) if L % p == 0 and h == h[p:] + h[:p])
            ok &= per == L
    return ok
R['387 primitive histories have minimal period L_j (j=1..4)'] = all(periods_ok(j) for j in range(1, 5))

# ---------- CB-388 ----------
code4 = lambda d, e: (d % 3, e % 3, (d + e) % 3, (d + 2 * e) % 3)
W4 = [code4(d, e) for d in range(3) for e in range(3)]
dist = lambda x, y: sum(p != q for p, q in zip(x, y))
R['388 rows of A^t (t=0..3) first coordinate (1,0),(0,1),(1,1),(1,2)'] = [mpow(A, t, 10 ** 6)[0].tolist() for t in range(4)] == [[1, 0], [0, 1], [1, 1], [1, 2]]
R['388 code (d,e,d+e,d+2e) has minimum distance 3'] = min(dist(x, y) for x, y in itertools.combinations(W4, 2)) == 3
R['388 perfect: 9*(1+4*2) = 81 covers the space'] = len({tuple(w) for c in W4 for w in itertools.product(range(3), repeat=4) if dist(c, w) <= 1}) == 81
miss = 0
for c in W4:
    for pos in itertools.combinations(range(4), 2):
        for vals in itertools.product((1, 2), repeat=2):
            w = list(c)
            for p, v in zip(pos, vals): w[p] = (w[p] + v) % 3
            dec = [x for x in W4 if dist(x, w) <= 1]
            miss += (len(dec) == 1 and dec[0] != c)
R['388 all 216 weight-two corruptions miscorrect under radius-1 decoding'] = miss == 216
cost = lambda w: sum(1 if s == 0 else 2 for s in w)
costs = [cost(c) for c in W4]
R['388 clean query cost: zero pair 4, nonzero 7, mean 20/3'] = costs[0] == 4 and set(costs[1:]) == {7} and abs(sum(costs) / 9 - 20 / 3) < 1e-12
R['388 two-trit digit query: worst 4k, mean 10k/3, distribution C(2k,t)2^t'] = all(
    sum(math.comb(2 * k, t) * 2 ** t for t in range(2 * k + 1)) == 9 ** k and
    abs(sum((2 * k + t) * math.comb(2 * k, t) * 2 ** t for t in range(2 * k + 1)) / 9 ** k - 10 * k / 3) < 1e-9 for k in range(1, 8))
R['388 information bound ceil(5 log2 9) = 16; 20 vs 426 is 95.305 % fewer'] = math.ceil(5 * math.log2(9)) == 16 and abs((1 - 20 / 426) * 100 - 95.305) < 5e-4
# digit-lifting reconstruction with one injected symbol error per layer (all states, k = 1..4; every error position, one value)
def lift_ok(k):
    m = 3 ** k; ok = True
    rowsA = [mpow(A, t, 10 ** 9)[0] for t in range(4)]
    for a0 in range(m):
        for b0 in range(m):
            for errpos in range(4):
                ra, rb = 0, 0
                for j in range(k):
                    q = 3 ** j
                    obs = []
                    for t in range(4):
                        f0, f1 = rowsA[t]
                        true = (f0 * a0 + f1 * b0) % (3 * q)
                        pred = (f0 * ra + f1 * rb) % (3 * q)
                        sym = ((true - pred) % (3 * q)) // q
                        if t == errpos: sym = (sym + 1 + (a0 + b0 + j) % 2) % 3
                        obs.append(sym)
                    dec = [(d, e) for d in range(3) for e in range(3) if dist(code4(d, e), obs) <= 1]
                    if len(dec) != 1: ok = False; break
                    d, e = dec[0]; ra += d * q; rb += e * q
                ok &= (ra, rb) == (a0, b0)
    return ok
R['388 lift-and-decode recovers every state with one symbol error per layer (k=1..4)'] = all(lift_ok(k) for k in range(1, 5))

# ---------- CB-389 ----------
code6 = lambda a, b: (a % 3, b % 3, (a + b) % 3, (a + 2 * b) % 3, (2 * a) % 3, (2 * b) % 3)
W6 = {(a, b): code6(a, b) for a in range(3) for b in range(3)}
R['389 rows of A^t (t=0..7) mod 3 as listed'] = [tuple(x % 3 for x in mpow(A, t, 10 ** 6)[0]) for t in range(8)] == [(1, 0), (0, 1), (1, 1), (1, 2), (2, 0), (0, 2), (2, 2), (2, 1)]
R['389 six-phase code minimum distance 4, weights 4 or 5'] = min(dist(x, y) for x, y in itertools.combinations(W6.values(), 2)) == 4 and \
    {sum(1 for s in code6(a, b) if s) for a in range(3) for b in range(3) if (a, b) != (0, 0)} == {4, 5}
rows8 = [tuple(x % 3 for x in mpow(A, t, 10 ** 6)[0]) for t in range(8)]
def code_from(sub): return [tuple((r[0] * a + r[1] * b) % 3 for r in sub) for a in range(3) for b in range(3)]
R['389 all 28 six-subsets of the 8 phases have distance 4'] = all(min(dist(x, y) for x, y in itertools.combinations(code_from(s), 2)) == 4 for s in itertools.combinations(rows8, 6))
R['389 Plotkin count: 36 pairs need 144; length 5 gives at most 5*27 = 135'] = math.comb(9, 2) * 4 == 144 and 5 * 27 == 135 and \
    max(sum(x * y for x, y in itertools.combinations(p, 2)) for p in [(a, b, 9 - a - b) for a in range(10) for b in range(10 - a)]) == 27
def dec6(w):
    c = [m for m, x in W6.items() if dist(x, w) <= 1]
    return c[0] if len(c) == 1 else None
single = sum(1 for m, x in W6.items() for i in range(6) for v in (1, 2) if dec6(tuple((s + v) % 3 if j == i else s for j, s in enumerate(x))) == m)
double = sum(1 for m, x in W6.items() for i, j in itertools.combinations(range(6), 2) for v in itertools.product((1, 2), repeat=2)
             if dec6(tuple((s + v[0]) % 3 if q == i else (s + v[1]) % 3 if q == j else s for q, s in enumerate(x))) is None)
R['389 108 single corruptions corrected, 540 doubles rejected'] = single == 108 and double == 540
era = all(len({m for m, x in W6.items() if all(x[q] == W6[m0][q] for q in range(6) if q not in E)}) == 1 for m0 in W6 for E in itertools.combinations(range(6), 3))
R['389 all 180 known three-erasure patterns reconstruct'] = era and 9 * math.comb(6, 3) == 180
def policies(p):
    res = {'fixed': Counter(), 'adaptive': Counter()}; symbols = 0.0
    for m, x in W6.items():
        for err in itertools.product(range(3), repeat=6):    # added error per symbol
            pr = 1.0
            for e in err: pr *= (1 - p) if e == 0 else p / 2
            pr /= 9
            w = tuple((s + e) % 3 for s, e in zip(x, err))
            d = dec6(w); res['fixed']['correct' if d == m else 'reject' if d is None else 'wrong'] += pr
            pre = [mm for mm, xx in W6.items() if xx[:4] == w[:4]]
            if pre:
                res['adaptive']['correct' if pre[0] == m else 'wrong'] += pr; symbols += 4 * pr
            else:
                res['adaptive']['correct' if d == m else 'reject' if d is None else 'wrong'] += pr; symbols += 6 * pr
    return res, symbols
pp = {}
for p in (0.01, 0.05, 0.10):
    r, sy = policies(p); pp[p] = dict(fixed=dict(r['fixed']), adaptive=dict(r['adaptive']), mean_symbols=sy)
out['389'] = pp
f, a = pp[0.01]['fixed'], pp[0.01]['adaptive']
close = lambda x, y, tol=1e-12: abs(x - y) < tol
R['389 p=.01 fixed correct/reject/wrong as reported'] = close(f['correct'], .998539552395) and close(f['reject'], .001458482380625) and close(f['wrong'], .000001965224375)
R['389 p=.01 adaptive correct/reject/wrong and 4.078806 symbols'] = close(a['correct'], .998635611996) and close(a['reject'], .001361927792) and close(a['wrong'], .000002460212) and close(pp[0.01]['mean_symbols'], 4.078806, 1e-6)
R['389 p=.05 and p=.10 wrong-accept and mean symbols'] = close(pp[0.05]['fixed']['wrong'], .000228818359375) and close(pp[0.05]['adaptive']['wrong'], .00028815625) and \
    close(pp[0.05]['mean_symbols'], 4.37075, 1e-6) and close(pp[0.10]['fixed']['wrong'], .001671875) and close(pp[0.10]['adaptive']['wrong'], .00212075) and close(pp[0.10]['mean_symbols'], 4.686, 1e-6)
p = .01
R['389 closed forms: fixed (1-p)^6+6p(1-p)^5; early (1-p)^4+p^3(1-p); mean 6-2P(early)'] = close(f['correct'], (1 - p) ** 6 + 6 * p * (1 - p) ** 5) and close(pp[p]['mean_symbols'], 6 - 2 * ((1 - p) ** 4 + p ** 3 * (1 - p)))
R['389 saving 32.02 % symbols; wrong-accept up 25.19 %'] = close((1 - pp[p]['mean_symbols'] / 6) * 100, 32.02, 5e-3) and close((a['wrong'] / f['wrong'] - 1) * 100, 25.19, 5e-3)

json.dump(dict(results={k: bool(v) for k, v in R.items()}, values=out), open(sys.argv[1] if len(sys.argv) > 1 else 'verify_b.json', 'w'), indent=1, default=str)
for k, v in R.items(): print('PASS' if v else 'FAIL', k)
print('B: %d/%d' % (sum(R.values()), len(R)))
