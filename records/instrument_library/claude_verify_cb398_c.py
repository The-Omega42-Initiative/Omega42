# CB-398 — Claude. Independent verification of CB-379 to CB-397, part C.
# Run: python3 -I records/instrument_library/claude_verify_cb398_c.py OUT.json
"""CB-398 independent verification, part C: CB-390 to CB-397.
Written from the reports' statements (Python, standard library); the ChatGPT instruments were not consulted."""
import itertools, math, json, sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr

R, out = {}, {}
F3 = range(3)
dist = lambda x, y: sum(p != q for p, q in zip(x, y))
def rank3(rows):                      # rank over F3 of a list of 2-vectors or n-vectors
    M = [list(r) for r in rows]; rk = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % 3), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = 1 if M[rk][c] % 3 == 1 else 2
        M[rk] = [(x * inv) % 3 for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % 3:
                f = M[i][c]; M[i] = [(x - f * y) % 3 for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
ROWS8 = [(1, 0), (0, 1), (1, 1), (1, 2), (2, 0), (0, 2), (2, 2), (2, 1)]
X = [(a, b) for a in F3 for b in F3]
enc = lambda x, rows: tuple((r[0] * x[0] + r[1] * x[1]) % 3 for r in rows)

# ---------- CB-390 ----------
r6 = ROWS8[:6]
add = lambda x, d: ((x[0] + d[0]) % 3, (x[1] + d[1]) % 3)
nz = [d for d in X if d != (0, 0)]
R['390 a common shift gives 72 wrong but valid codewords'] = sum(1 for x in X for d in nz
    if tuple((p + q) % 3 for p, q in zip(enc(x, r6), enc(d, r6))) == enc(add(x, d), r6) and add(x, d) != x) == 72
R['390 one trusted anchor detects 54/72 (6/8 per state); two independent anchors 72/72'] = all(
    sum(1 for x in X for d in nz if enc(d, [l])[0]) == 54 for l in nz) and all(
    sum(1 for x in X for d in nz if any(enc(d, [l])[0] for l in ls)) == 72 for ls in itertools.combinations(nz, 2) if rank3(ls) == 2)
def pairings(items):
    if not items: yield []; return
    a = items[0]
    for i in range(1, len(items)):
        for rest in pairings(items[1:i] + items[i + 1:]): yield [(a, items[i])] + rest
pr = list(pairings(list(range(6))))
full = [p for p in pr if all(rank3([r6[i], r6[j]]) == 2 for i, j in p)]
R['390 15 pairings of six phases, 10 with all blocks full rank'] = len(pr) == 15 and len(full) == 10
R['390 groups [0,1],[2,3],[4,5] are each invertible'] = ((0, 1), (2, 3), (4, 5)) in [tuple(p) for p in full]
cen = Counter()
for x in X:
    for cands in itertools.product(X, repeat=3):
        faults = sum(c != x for c in cands); cnt = Counter(cands); top, n = cnt.most_common(1)[0]
        res = ('correct' if top == x else 'wrong') if n >= 2 else 'reject'
        cen[(faults, res)] += 1
R['390 census: 9 clean and 216 one-fault correct; two faults 216 wrong, 1512 reject, 0 correct'] = (
    cen[(0, 'correct')] == 9 and cen[(1, 'correct')] == 216 and cen[(2, 'wrong')] == 216 and cen[(2, 'reject')] == 1512 and cen[(2, 'correct')] == 0)
def group_probs(p):
    p = Fr(p); res = Counter(); mean = Fr(0)
    x = (0, 0)
    for cands in itertools.product(X, repeat=3):
        pr_ = Fr(1)
        for c in cands: pr_ *= (1 - p) if c == x else p / 8
        cnt = Counter(cands); top, n = cnt.most_common(1)[0]
        res[('correct' if top == x else 'wrong') if n >= 2 else 'reject'] += pr_
        mean += pr_ * (2 if cands[0] == cands[1] else 3)
    return res, mean
for p in ('0.01', '0.05'):
    res, mean = group_probs(Fr(p)); pf = Fr(p)
    out['390_%s' % p] = {k: float(v) for k, v in res.items()} | {'mean_groups': float(mean)}
    R['390 p=%s: correct 1-3p^2+2p^3, wrong 3p^2/8-p^3/32, mean 2+2p-9p^2/8 (exact)' % p] = (
        res['correct'] == 1 - 3 * pf ** 2 + 2 * pf ** 3 and res['wrong'] == 3 * pf ** 2 / 8 - pf ** 3 / 32 and mean == 2 + 2 * pf - Fr(9, 8) * pf ** 2)
R['390 p=.01 values .999702, .00003746875, .00026053125, 2.0198875'] = (
    abs(out['390_0.01']['correct'] - .999702) < 1e-12 and abs(out['390_0.01']['wrong'] - .00003746875) < 1e-15 and
    abs(out['390_0.01']['reject'] - .00026053125) < 1e-15 and abs(out['390_0.01']['mean_groups'] - 2.0198875) < 1e-12)
R['390 p=.05 values .99275, .00093359375, .00631640625, 2.0971875'] = (
    abs(out['390_0.05']['correct'] - .99275) < 1e-12 and abs(out['390_0.05']['wrong'] - .00093359375) < 1e-15 and
    abs(out['390_0.05']['reject'] - .00631640625) < 1e-14 and abs(out['390_0.05']['mean_groups'] - 2.0971875) < 1e-12)

# ---------- CB-391 ----------
scen = {'single': [1 << i for i in range(8)], 'pairs': [3, 12, 48, 192], 'shared4': [3, 12, 48, 192, 15], 'shared6': [3, 12, 48, 192, 63], 'global': [255]}
cost8 = [1, 1, 2, 2, 1, 1, 3, 3]
def rows_of(m): return [ROWS8[i] for i in range(8) if m >> i & 1]
def can_detect(S, faults): return all(rank3(rows_of(S & ~F)) == 2 if S & ~F else False for F in [0] + faults)
def can_correct(S, faults):
    FF = [0] + faults
    return all((S & ~(F | G)) and rank3(rows_of(S & ~(F | G))) == 2 for F in FF for G in FF)
# cross-check: rank criterion vs explicit pair-difference criterion
def explicit_correct(S, faults):
    FF = [0] + faults
    for x, z in itertools.combinations(X, 2):
        D = sum(1 << i for i in range(8) if enc(x, [ROWS8[i]]) != enc(z, [ROWS8[i]])) & S
        if any(D & ~(F | G) == 0 for F in FF for G in FF): return False
    return True
res391 = {}
cross = True
for name, faults in scen.items():
    det = [S for S in range(1, 256) if can_detect(S, faults)]
    cor = [S for S in range(1, 256) if can_correct(S, faults)]
    cross &= all(can_correct(S, faults) == explicit_correct(S, faults) for S in range(1, 256))
    pc = lambda L: (min(bin(S).count('1') for S in L), sum(1 for S in L if bin(S).count('1') == min(bin(T).count('1') for T in L))) if L else None
    mc = lambda L: min(sum(cost8[i] for i in range(8) if S >> i & 1) for S in L) if L else None
    hist = Counter()
    for y in itertools.product(F3, repeat=8):
        K = {x for x in X for F in [0] + faults if all(enc(x, [ROWS8[i]])[0] == y[i] for i in range(8) if not F >> i & 1)}
        hist[len(K)] += 1
    res391[name] = dict(detect=pc(det), correct=pc(cor), n_correct=len(cor), cost_correct=mc(cor), cost_detect=mc(det), hist=dict(sorted(hist.items())))
out['391'] = res391
R['391 rank criterion agrees with explicit pair-difference criterion (all 255 selections, 5 scenarios)'] = cross
exp = {'single': ((3, 32), (4, 16), 109), 'pairs': ((3, 16), (4, 4), 53), 'shared4': ((3, 8), (6, 6), 11), 'shared6': ((4, 13), None, 0), 'global': (None, None, 0)}
R['391 detection / correction minima and counts, five scenarios'] = all((res391[k]['detect'], res391[k]['correct'], res391[k]['n_correct']) == v for k, v in exp.items())
R['391 costs: correction 6,7,10,-,-; detection 4,4,4,8,-'] = [res391[k]['cost_correct'] for k in scen] == [6, 7, 10, None, None] and [res391[k]['cost_detect'] for k in scen] == [4, 4, 4, 8, None]
R['391 candidate histograms over 6561 received words'] = [res391[k]['hist'] for k in scen] == [{0: 6408, 1: 153}, {0: 6264, 1: 297}, {0: 5688, 1: 873}, {1: 6489, 2: 72}, {9: 6561}]
y = (0, 1, 1, 2, 0, 2, 0, 0)
R['391 witness y=(0,1,1,2,0,2,0,0) fits x=(0,0) (first six faulty) and z=(0,1) (last two faulty)'] = (
    all(enc((0, 0), [ROWS8[i]])[0] == y[i] for i in range(6, 8)) and all(enc((0, 1), [ROWS8[i]])[0] == y[i] for i in range(6)))
# anchor repair: two new rows in their own fault domain (bits 8, 9)
def can_correct10(rows, faults):
    FF = [0] + faults; S = (1 << len(rows)) - 1
    return all((S & ~(F | G)) and rank3([rows[i] for i in range(len(rows)) if (S & ~(F | G)) >> i & 1]) == 2 for F in FF for G in FF)
f6 = [3, 12, 48, 192, 63]
R['391 repair: two independent anchors in a separate domain suffice; one row or two proportional rows fail'] = (
    all(can_correct10(ROWS8 + [u, v], f6 + [768]) for u, v in itertools.combinations(nz, 2) if rank3([u, v]) == 2) and
    not any(can_correct10(ROWS8 + [u], f6 + [256]) for u in nz) and
    not any(can_correct10(ROWS8 + [u, v], f6 + [768]) for u, v in itertools.combinations(nz, 2) if rank3([u, v]) == 1))

# ---------- CB-392 ----------
laws = [(c, d) for c in (1, 2) for d in F3]
def traj(law, s, n=8):
    c, d = law; a, b = s; h = []
    for _ in range(n): h.append(a); a, b = b, (c * a + d * b) % 3
    return tuple(h)
nzs = [s for s in X if s != (0, 0)]
mind = {law: min(dist(traj((1, 1), s), traj(law, z)) for s in nzs for z in nzs) for law in laws if law != (1, 1)}
out['392_mindist'] = {str(k): v for k, v in mind.items()}
R['392 native vs alternatives: min distances (1,0):4 (1,2):2 (2,0):4 (2,1):3 (2,2):3'] = mind == {(1, 0): 4, (1, 2): 2, (2, 0): 4, (2, 1): 3, (2, 2): 3}
R['392 every clean nonzero alternative is rejected by the native radius-1 decoder'] = all(
    min(dist(traj((1, 1), s), traj(law, z)) for s in nzs) >= 2 for law in mind for z in nzs)
pairs48 = [(law, s) for law in laws for s in nzs]
cls = {n: Counter(traj(l, s)[:n] for l, s in pairs48) for n in range(2, 9)}
out['392_passive'] = {n: (len(c), sum(1 for v in c.values() if v == 1)) for n, c in cls.items()}
R['392 passive prefixes 2,3,4..8: classes 8,22,44; unique 0,0,40'] = (
    [len(cls[n]) for n in (2, 3)] == [8, 22] and all(len(cls[n]) == 44 for n in range(4, 9)) and
    [sum(1 for v in cls[n].values() if v == 1) for n in (2, 3)] == [0, 0] and all(sum(1 for v in cls[n].values() if v == 1) == 40 for n in range(4, 9)))
R['392 reset probes: phase 2 of (1,0) reads c, of (0,1) reads d'] = all(traj(l, (1, 0))[2] == l[0] and traj(l, (0, 1))[2] == l[1] for l in laws)
rec = {l: traj(l, (1, 0)) + traj(l, (0, 1)) for l in laws}
mins = {}
for k in range(1, 5):
    best = None; cnt = 0
    for S in range(1, 1 << 16):
        sz = bin(S).count('1')
        if best is not None and sz > best: continue
        idx = [i for i in range(16) if S >> i & 1]
        if min(sum(rec[u][i] != rec[v][i] for i in idx) for u, v in itertools.combinations(laws, 2)) >= k:
            if best is None or sz < best: best, cnt = sz, 1
            elif sz == best: cnt += 1
    mins[k] = (best, cnt)
out['392_controlled'] = mins
R['392 two-probe minimum selections for distance 1..4: sizes 2,4,7,10, counts 6,6,16,1'] = [mins[k] for k in range(1, 5)] == [(2, 6), (4, 6), (7, 16), (10, 1)]
dmin = lambda idx: min(sum(rec[u][i] != rec[v][i] for i in idx) for u, v in itertools.combinations(laws, 2))
R['392 witnesses: distance-3 and distance-4 selections as reported'] = dmin([2, 3, 5, 6, 7, 8 + 2, 8 + 3]) == 3 and dmin([2, 3, 5, 6, 7, 8 + 2, 8 + 3, 8 + 4, 8 + 6, 8 + 7]) == 4
R['392 full two-probe prefixes 3..8: minimum distances 1,2,2,2,3,4'] = [dmin(list(range(n)) + [8 + i for i in range(n)]) for n in range(3, 9)] == [1, 2, 2, 2, 3, 4]

# ---------- CB-393 ----------
def gen(coef, seed, L):
    y = list(seed)
    while len(y) < L: y.append(sum(c * y[-1 - i] for i, c in enumerate(coef)) % 3)
    return y
def fits(y, r):                        # all coefficient vectors of order r fitting the whole of y (lexicographic order)
    return [c for c in itertools.product(F3, repeat=r) if all(y[t] == sum(c[i] * y[t - 1 - i] for i in range(r)) % 3 for t in range(r, len(y)))]
def hankel_rank(y, n): return rank3([[y[i + j] for j in range(n)] for i in range(n)])
hist393, ok393, fail_short, multi_short = {}, True, {}, {}
for n in range(1, 5):
    h = Counter(); fs = mm = 0
    for coef in itertools.product(F3, repeat=n):
        if coef[-1] == 0: continue
        for seed in itertools.product(F3, repeat=n):
            y = gen(coef, seed, 4 * n + 8)
            for r in range(n + 1):
                fit = fits(y[:2 * n], r)
                if fit: break
            h[r] += 1
            ok393 &= len(fit) == 1 and hankel_rank(y, n) == r and gen(fit[0], y[:r], 4 * n + 8) == y if r else (len(fit) == 1 and not any(y))
            for r2 in range(n + 1):
                fit2 = fits(y[:2 * n - 1], r2)
                if fit2: break
            mm += len(fit2) > 1
            fs += gen(fit2[0], y[:r2], 4 * n + 8) != y if r2 else any(y)
    hist393[n] = dict(sorted(h.items())); fail_short[n] = fs; multi_short[n] = mm
out['393'] = dict(hist=hist393, fail_short_lexicographic=fail_short, multi_short=multi_short)
R['393 law-seed counts 6,54,486,4374 = 2*3^(2n-1)'] = all(sum(hist393[n].values()) == 2 * 3 ** (2 * n - 1) for n in range(1, 5))
R['393 minimal-order histograms as reported'] = hist393 == {1: {0: 2, 1: 4}, 2: {0: 6, 1: 8, 2: 40}, 3: {0: 18, 1: 24, 2: 80, 3: 364}, 4: {0: 54, 1: 72, 2: 240, 3: 728, 4: 3280}}
R['393 every minimal fit unique, Hankel rank = order, all withheld symbols correct'] = ok393
R['393 with 2n-1 symbols, multiple minimal fits in 4,40,364,3280 cases'] = [multi_short[n] for n in range(1, 5)] == [4, 40, 364, 3280]
R['393 with 2n-1 symbols, first lexicographic fit fails 4,32,256,2224 (order-dependent)'] = [fail_short[n] for n in range(1, 5)] == [4, 32, 256, 2224]
y = gen((1, 1, 1), (1, 0, 0), 20)
R['393 example (1,1,1) seed (1,0,0): training, unique order 3, Hankel det, held-out'] = (
    y[:6] == [1, 0, 0, 1, 1, 2] and not fits(y[:6], 1) and not fits(y[:6], 2) and fits(y[:6], 3) == [(1, 1, 1)] and
    [[y[i + j] for j in range(3)] for i in range(3)] == [[1, 0, 0], [0, 0, 1], [0, 1, 1]] and hankel_rank(y, 3) == 3 and
    y[6:] == [1, 1, 1, 0, 2, 0, 2, 1, 0, 0, 1, 1, 2, 1])

# ---------- CB-394 ----------
perms = list(itertools.permutations(F3))
LAWS = [cols for cols in itertools.product(perms, repeat=3)]        # cols[b][a] = f(a,b)
def orbit(cols, s):
    o, x = [], s
    while True:
        o.append(x); x = (x[1], cols[x[1]][x[0]])
        if x == s: return o
def kind(cols):
    for c in (1, 2):
        for d in F3:
            for e in F3:
                if all(cols[b][a] == (c * a + d * b + e) % 3 for a in F3 for b in F3): return 'linear' if e == 0 else 'affine'
    return 'nonlinear'
kinds = Counter(kind(c) for c in LAWS)
def cyc_rank(h):
    L = len(h); return rank3([[h[(i + j) % L] for j in range(L)] for i in range(L)]) if any(h) else 0
rk, per, rk_nl, law_hi = Counter(), Counter(), Counter(), 0
for cols in LAWS:
    hi = False
    for s in X:
        o = orbit(cols, s); h = [x[0] for x in o]; r = cyc_rank(h)
        rk[r] += 1; per[len(o)] += 1; hi |= r > 2
        if kind(cols) == 'nonlinear': rk_nl[r > 2] += 1
    law_hi += hi
out['394'] = dict(kinds=dict(kinds), ranks=[rk[r] for r in range(9)], periods=[per[l] for l in range(1, 10)], nonlinear_gt2=rk_nl[True], laws_with_rank_gt2=law_hi)
R['394 216 reversible laws: 6 linear, 12 affine, 198 nonlinear'] = len(LAWS) == 216 and kinds == {'linear': 6, 'affine': 12, 'nonlinear': 198}
R['394 Hankel-rank histogram [72,192,206,390,156,160,232,332,204]'] = [rk[r] for r in range(9)] == [72, 192, 206, 390, 156, 160, 232, 332, 204]
R['394 1474/1944 above order 2; nonlinear 1384/1782; 208 laws; max rank 8'] = sum(rk[r] for r in range(3, 9)) == 1474 and rk_nl[True] == 1384 and law_hi == 208 and max(rk) == 8
R['394 period histogram [216,144,264,216,240,192,168,288,216]'] = [per[l] for l in range(1, 10)] == [216, 144, 264, 216, 240, 192, 168, 288, 216]
ex = ((1, 2, 0), (1, 2, 0), (0, 1, 2))
o = orbit(ex, (0, 0)); h = [x[0] for x in o]
R['394 example columns: seed (0,0) history [0,0,1,1,2,1,0,2], period 8, rank 8, misses only the fixed (2,2)'] = (
    h == [0, 0, 1, 1, 2, 1, 0, 2] and cyc_rank(h) == 8 and set(X) - set(o) == {(2, 2)} and ex[2][2] == 2)
poly_report = lambda a, b: (a + 1 + b + 2 * b * b) % 3
poly_true = lambda a, b: (a + 1 + 2 * b + b * b) % 3
R['394 FINDING: the stated polynomial a+1+b+2b^2 does NOT give the example columns (a+1+2b+b^2 does)'] = (
    any(poly_report(a, b) != ex[b][a] for a in F3 for b in F3) and all(poly_true(a, b) == ex[b][a] for a in F3 for b in F3))
# passive discovery from 18-symbol histories
def hist18(cols, s):
    x, hh = s, []
    for _ in range(18): hh.append(x[0]); x = (x[1], cols[x[1]][x[0]])
    return tuple(hh)
H18 = defaultdict(list)
for i, cols in enumerate(LAWS):
    for s in X: H18[hist18(cols, s)].append(i)
mult = Counter()
prod_ok = True
for hh, ids in H18.items():
    seen = defaultdict(set)
    for t in range(16): seen[hh[t + 1]].add(hh[t])
    prod = math.prod(math.factorial(3 - len(seen[b])) for b in F3)
    prod_ok &= prod == len(ids)
    mult[len(ids)] += len(ids)
out['394_passive'] = dict(distinct=len(H18), multiplicities=dict(sorted(mult.items())))
R['394 963 distinct 18-symbol histories; 720 unique; multiplicities as reported'] = (
    len(H18) == 963 and mult[1] == 720 and dict(mult) == {1: 720, 2: 264, 4: 264, 6: 72, 8: 48, 12: 216, 24: 144, 72: 216})
R['394 compatible-law count equals the product of (3-k_b)!'] = prod_ok
cells = [(a, b) for b in F3 for a in F3]
ident = lambda S: len({tuple(c[b][a] for (a, b) in S) for c in LAWS}) == 216
idsets = [S for r in range(10) for S in itertools.combinations(cells, r) if ident(S)]
minimal = [S for S in idsets if not any(set(T) < set(S) for T in idsets)]
R['394 exactly 27 minimal identifying transition sets, all of six cells'] = len(minimal) == 27 and all(len(S) == 6 for S in minimal) and min(len(S) for S in idsets) == 6

# ---------- CB-395 ----------
def interp(vals):                      # degree <= 2 polynomial in b through vals[b], coefficients (c0,c1,c2)
    for c in itertools.product(F3, repeat=3):
        if all((c[0] + c[1] * b + c[2] * b * b) % 3 == vals[b] for b in F3): return c
def poly(cols):
    Bv = [cols[b][0] for b in F3]; Av = [(cols[b][1] - cols[b][0]) % 3 for b in F3]
    u, v = interp(Av), interp(Bv)       # u: coefficients of a*b^i, v: coefficients of b^i
    s = sum(1 for x in u + v if x); d = max([1 + i for i, x in enumerate(u) if x] + [i for i, x in enumerate(v) if x] + [0])
    return u, v, s, d
info = []
for cols in LAWS:
    u, v, s, d = poly(cols)
    ol = sorted(len(o) for o in {frozenset(orbit(cols, x)) for x in X})
    info.append(dict(cols=cols, u=u, v=v, s=s, d=d, L=max(ol), cyc=ol))
sd = Counter('%d/%d' % (i['s'], i['d']) for i in info)
R['395 s/d histogram as reported'] = dict(sd) == {'1/1': 2, '2/1': 8, '2/2': 4, '2/3': 2, '3/1': 8, '3/2': 16, '3/3': 16, '4/2': 16, '4/3': 48, '5/3': 64, '6/3': 32}
dom = lambda p, q: p['s'] <= q['s'] and p['d'] <= q['d'] and p['L'] >= q['L'] and (p['s'], p['d'], p['L']) != (q['s'], q['d'], q['L'])
front = [i for i in info if not any(dom(j, i) for j in info)]
R['395 Pareto frontier: five laws, triples (1,1,4),(2,1,8),(3,3,9)'] = len(front) == 5 and sorted({(i['s'], i['d'], i['L']) for i in front}) == [(1, 1, 4), (2, 1, 8), (3, 3, 9)]
fe = {(i['s'], i['d'], i['L']): i['cyc'] for i in front}
R['395 frontier cycle censuses [1,4,4], [1,8], [9]'] = fe[(1, 1, 4)] == [1, 4, 4] and fe[(2, 1, 8)] == [1, 8] and fe[(3, 3, 9)] == [9]
fz = [i for i in info if i['cols'][0][0] == 0]
fz8 = [i for i in fz if 8 in i['cyc']]
neg = lambda c: all(c[(-b) % 3][(-a) % 3] == (-c[b][a]) % 3 for a in F3 for b in F3)
R['395 24 nine-cycle laws; 72 fix zero; 12 fix zero with an 8-cycle; 4 with two terms; 2 preserve negation'] = (
    sum(1 for i in info if i['L'] == 9) == 24 and len(fz) == 72 and len(fz8) == 12 and
    sum(1 for i in fz8 if i['s'] == min(j['s'] for j in fz8) == 2) == 4 and sum(1 for i in fz8 if neg(i['cols'])) == 2)
def winners(lam):
    sc = [i['L'] - lam * (i['s'] + i['d']) for i in info]; m = max(sc)
    return sorted({(info[k]['s'], info[k]['d'], info[k]['L']) for k in range(len(info)) if sc[k] == m}), sum(1 for x in sc if x == m)
w = {str(l): winners(l) for l in (Fr(0), Fr(1, 6), Fr(1, 3), Fr(1), Fr(4), Fr(5))}
out['395_winners'] = {k: v for k, v in w.items()}
R['395 selection sensitivity: 0 -> 24 nine-cycle tie; (0,1/3) cubic pair; 1/3 tie; (1/3,4) a+-b; 4 tie with 2a; >4 2a'] = (
    w['0'][1] == 24 and w['1/6'] == ([(3, 3, 9)], 2) and w['1/3'] == ([(2, 1, 8), (3, 3, 9)], 4) and w['1'] == ([(2, 1, 8)], 2) and
    w['4'] == ([(1, 1, 4), (2, 1, 8)], 3) and w['5'] == ([(1, 1, 4)], 1))
def period(M, s, m):
    x, t = s, 0
    while True:
        x = ((M[0][0] * x[0] + M[0][1] * x[1]) % m, (M[1][0] * x[0] + M[1][1] * x[1]) % m); t += 1
        if x == s: return t
Ap, Am = ((0, 1), (1, 1)), ((0, 1), (1, -1))
R['395 seed (1,0) periods 8,24,72,216,648 under a-b (k=1..5)'] = [period(Am, (1, 0), 3 ** k) for k in range(1, 6)] == [8, 24, 72, 216, 648]
J = ((1, 0), (0, -1)); mul = lambda P, Q: tuple(tuple(sum(P[i][k] * Q[k][j] for k in range(2)) for j in range(2)) for i in range(2))
R['395 A_- = -J A_+ J'] = mul(mul(J, Ap), J) == tuple(tuple(-x for x in r) for r in Am)
ok = True
for a0 in range(81):
    for b0 in range(81):
        x = (a0, b0); yv = (a0, (-b0) % 81)
        for t in range(216):
            ok &= yv[0] == ((-1) ** t * x[0]) % 81
            x = (x[1], (x[0] + x[1]) % 81); yv = (yv[1], (yv[0] - yv[1]) % 81)
R['395 y_t = (-1)^t x_t first coordinates, all 6561 states mod 81, full period'] = ok
R['395 periods of a+b and a-b agree for every state mod 3^k, k=1..4'] = all(period(Ap, (a, b), 3 ** k) == period(Am, (a, (-b) % 3 ** k), 3 ** k)
    for k in range(1, 5) for a in range(3 ** k) for b in range(3 ** k) if (a, b) != (0, 0))

# ---------- CB-396 ----------
Ainv = ((-1, 1), (1, 0)); Sw = ((0, 1), (1, 0))
R['396 B = S A^-1 S over the integers; traces +1 and -1'] = mul(mul(Sw, Ainv), Sw) == Am and mul(Ap, Ainv) == ((1, 0), (0, 1))
def cycletype(M, m): return sorted(Counter(period(M, (a, b), m) for a in range(m) for b in range(m)).items())
R['396 cycle types of A and B agree mod 3..243'] = all(cycletype(Ap, 3 ** k) == cycletype(Am, 3 ** k) for k in range(1, 6))
dr = lambda v: v if v else 9
def hist_(M, s, m, n=24):
    x, h = s, []
    for _ in range(n): h.append(dr(x[0])); x = ((M[0][0] * x[0] + M[0][1] * x[1]) % m, (M[1][0] * x[0] + M[1][1] * x[1]) % m)
    return h
R['396 seed (2,5) mod 9 histories of A and B as reported (digit 9 for 0)'] = (
    hist_(Ap, (2, 5), 9) == [2, 5, 7, 3, 1, 4, 5, 9, 5, 5, 1, 6, 7, 4, 2, 6, 8, 5, 4, 9, 4, 4, 8, 3] and
    hist_(Am, (2, 5), 9) == [2, 5, 6, 8, 7, 1, 6, 4, 2, 2, 9, 2, 7, 4, 3, 1, 2, 8, 3, 5, 7, 7, 9, 7])
def is_prime(n): return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))
def mpowm(M, e, m):
    Rm = ((1, 0), (0, 1)); B = M
    while e:
        if e & 1: Rm = tuple(tuple(x % m for x in r) for r in mul(Rm, B))
        B = tuple(tuple(x % m for x in r) for r in mul(B, B)); e >>= 1
    return Rm
passing = []
for p in [q for q in range(3, 60) if is_prime(q)]:
    inert = p % 5 in (2, 3)
    r = period(Ap, (1, 0), p)
    anti = r % 2 == 0 and mpowm(Ap, r // 2, p) == ((p - 1, 0), (0, p - 1))
    if inert and anti: passing.append((p, r))
R['396 P1-P4 passing primes < 60: 3,7,13,17,23,37,43,47,53 with periods 8,16,28,36,48,76,88,32,108'] = passing == list(zip(
    [3, 7, 13, 17, 23, 37, 43, 47, 53], [8, 16, 28, 36, 48, 76, 88, 32, 108]))
ct = [i for i in info if i['cyc'] == [1, 8]]
R['396 36 laws of cycle type [1,8] mod 3; 12 fix zero; 2 commute with negation; 2 homogeneous linear'] = (
    len(ct) == 36 and sum(1 for i in ct if i['cols'][0][0] == 0) == 12 and sum(1 for i in ct if neg(i['cols'])) == 2 and sum(1 for i in ct if kind(i['cols']) == 'linear') == 2)
rho = lambda tr, det: (abs(tr) + math.sqrt(tr * tr - 4 * det)) / 2
hyp = lambda tr, det: tr * tr - 4 * det > 0 and int(math.isqrt(tr * tr - 4 * det)) ** 2 != tr * tr - 4 * det
R['396 det -1: min hyperbolic spectral radius phi at tr +-1; det +1: needs |tr| >= 3, min (3+sqrt5)/2'] = (
    min(rho(t, -1) for t in range(-20, 21) if hyp(t, -1)) == rho(1, -1) == (1 + 5 ** .5) / 2 and
    min(abs(t) for t in range(-20, 21) if hyp(t, 1)) == 3 and abs(min(rho(t, 1) for t in range(-20, 21) if hyp(t, 1)) - (3 + 5 ** .5) / 2) < 1e-12)

# ---------- CB-397 ----------
def mm9(P, Q): return tuple(tuple(sum(P[i][k] * Q[k][j] for k in range(2)) % 9 for j in range(2)) for i in range(2))
I9 = ((1, 0), (0, 1)); negI = ((8, 0), (0, 8))
found = []
for a, b, c, d in itertools.product(range(9), repeat=4):
    det = (a * d - b * c) % 9
    if det not in (1, 8): continue
    M = ((a, b), (c, d)); P = I9; order = None
    for t in range(1, 25):
        P = mm9(P, M)
        if P == I9: order = t; break
    if order == 24:
        P12 = I9
        for _ in range(12): P12 = mm9(P12, M)
        if P12 == negI: found.append((det, (a + d) % 9))
R['397 216 matrices mod 9 of order 24 with M^12 = -I; all det -1; traces 1,2,7,8 x 54'] = (
    len(found) == 216 and all(d == 8 for d, _ in found) and Counter(t for _, t in found) == {1: 54, 2: 54, 7: 54, 8: 54})
def comp_orbits(dd):
    seen, cyc = set(), []
    for s in itertools.product(range(9), repeat=2):
        if s in seen: continue
        o, x = [], s
        while True:
            o.append(x); seen.add(x); x = (x[1], (x[0] + dd * x[1]) % 9)
            if x == s: break
        cyc.append(o)
    return cyc
oc = {}
for dd in (1, 2, 7, 8):
    cy = comp_orbits(dd)
    oc[dd] = (sorted(len(o) for o in cy), all(sorted(Counter(x[0] for x in o).values()) == [2] * 7 + [5] * 2 for o in cy if len(o) == 24))
out['397_orbits'] = oc
R['397 companions d=1,2,7,8: orbits [1,8,24,24,24]; each 24-cycle covers all 9 residues with frequencies [2^7,5^2]'] = all(v == ([1, 8, 24, 24, 24], True) for v in oc.values())
A2 = ((0, 1), (1, 2))
R['397 d=2: spectral radius 1+sqrt2 > phi; discriminant 8 nonsquare mod 3; order 8 mod 3 with A2^4 = -I mod 3'] = (
    abs(rho(2, -1) - (1 + 2 ** .5)) < 1e-12 and rho(2, -1) > (1 + 5 ** .5) / 2 and (8 % 3) not in {x * x % 3 for x in F3} and
    period(A2, (1, 0), 3) == 8 and mpowm(A2, 4, 3) == ((2, 0), (0, 2)))
R['397 d=10 and d=1 coincide mod 9; d=10 spectral radius 5+sqrt26'] = comp_orbits(10) == comp_orbits(1) and abs(rho(10, -1) - (5 + 26 ** .5)) < 1e-12
orders = set()
for a, b, c, d in itertools.product(F3, repeat=4):
    if (a * d - b * c) % 3 == 0: continue
    M = ((a, b), (c, d)); P = M; t = 1
    while P != ((1, 0), (0, 1)):
        P = tuple(tuple(sum(P[i][k] * M[k][j] for k in range(2)) % 3 for j in range(2)) for i in range(2)); t += 1
    orders.add(t)
R['397 GL2(F3) has no element of order 24 (element orders 1,2,3,4,6,8)'] = orders == {1, 2, 3, 4, 6, 8}

json.dump(dict(results={k: bool(v) for k, v in R.items()}, values=out), open(sys.argv[1] if len(sys.argv) > 1 else 'verify_c.json', 'w'), indent=1, default=str)
for k, v in R.items(): print('PASS' if v else 'FAIL', k)
print('C: %d/%d' % (sum(R.values()), len(R)))
