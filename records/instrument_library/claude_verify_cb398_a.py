# CB-398 — Claude. Independent verification of CB-379 to CB-397, part A.
# Run: python3 -I records/instrument_library/claude_verify_cb398_a.py OUT.json
"""CB-398 independent verification, part A: CB-379, CB-380, CB-381, CB-383, CB-384.
Written from the reports' statements only (Python, standard library); the ChatGPT instruments were not consulted."""
import itertools, math, json, sys
from functools import lru_cache
from collections import Counter

N = 9
S = [(a, b) for a in range(N) for b in range(N)]
T = lambda s: (s[1], (s[0] + s[1]) % N)
P = 24
orbit = {}
for s in S:
    seq, x = [], s
    for _ in range(P):
        seq.append(x); x = T(x)
    assert x == s, 'period 24'
    orbit[s] = seq
R = {}
out = {}

def obs(mask):            # bit a-1 encodes O(a)=1 for a=1..8; O(0)=0
    return lambda a: (mask >> (a - 1)) & 1 if a else 0
REF = lambda a: int(a in (0, 2, 3, 4))
def sig(f, s, phases):
    return tuple(f(orbit[s][p][0]) for p in phases)

# ---------- CB-379 ----------
def fiber(f, seed, d):
    return sum(1 for s in S if sig(f, s, range(d)) == sig(f, seed, range(d)))
out['379_seed_fibers'] = [fiber(REF, (2, 5), d) for d in range(10)]
R['379 seed (2,5) fibers 81,36,20,12,5,2,1,1,1,1'] = out['379_seed_fibers'] == [81, 36, 20, 12, 5, 2, 1, 1, 1, 1]
box = list(itertools.product(range(5), repeat=3))
inner = [[x for x in box if x[0] == x[1] == x[2]], [x for x in box if x[0] == x[1]], box]
feas = lambda X, w: [x for x in X if sum(x) == 4 and x[0] + 2 * x[1] + 3 * x[2] == w]
out['379_inner'] = [len(X) for X in inner], [len(feas(X, 10)) for X in inner], feas(box, 10)
R['379 inner sizes 5,25,125; feasible 0,0,2; witnesses (0,2,2),(1,0,3)'] = out['379_inner'] == ([5, 25, 125], [0, 0, 2], [(0, 2, 2), (1, 0, 3)])
R['379 target 13 impossible at every depth'] = all(not feas(X, 13) for X in inner)
outer = [len(box), sum(1 for x in box if sum(x) == 4), len(feas(box, 10))]
R['379 outer relaxation counts 125,15,2'] = outer == [125, 15, 2]

# ---------- CB-380 ----------
def first_id_depth(f, s):
    for d in range(1, P + 1):
        if fiber(f, s, d) == 1: return d
    return None
dep = [first_id_depth(REF, s) for s in S]
out['380_consecutive_hist'] = dict(sorted(Counter(dep).items()))
R['380 consecutive histogram 5:5,6:26,7:28,8:18,9:4; total 557'] = out['380_consecutive_hist'] == {5: 5, 6: 26, 7: 28, 8: 18, 9: 4} and sum(dep) == 557
val = {s: [REF(orbit[s][p][0]) for p in range(P)] for s in S}
def separates(ph):
    return len({tuple(val[s][p] for p in ph) for s in S}) == 81
seven = sum(1 for c in itertools.combinations(range(P), 7) if separates(c))
first8, k = None, 0
for c in itertools.combinations(range(P), 8):
    k += 1
    if separates(c): first8 = c; break
out['380_fixed'] = dict(seven_subsets_separating=seven, total_seven=math.comb(24, 7), first8=first8, index=k)
R['380 no 7-phase schedule (of 346104) separates'] = seven == 0 and math.comb(24, 7) == 346104
R['380 first 8-phase witness [0,1,2,4,5,9,14,20] at subset 5258'] = first8 == (0, 1, 2, 4, 5, 9, 14, 20) and k == 5258

def adaptive(vals):
    idx = list(vals)
    bits = [sum(1 << i for i, s in enumerate(idx) if vals[s][p]) for p in range(P)]
    full = (1 << len(idx)) - 1
    @lru_cache(None)
    def W(m):                     # minimax depth
        n = bin(m).count('1')
        if n <= 1: return 0
        best = 99
        for b in bits:
            m1 = m & b; m0 = m & ~b
            if m1 and m0:
                best = min(best, 1 + max(W(m0), W(m1)))
        return best
    @lru_cache(None)
    def A(m):                     # minimum total leaf depth
        n = bin(m).count('1')
        if n <= 1: return 0
        best = 10 ** 9
        for b in bits:
            m1 = m & b; m0 = m & ~b
            if m1 and m0:
                best = min(best, n + A(m0) + A(m1))
        return best
    return W, A, bits, full
W, A, bits, full = adaptive(val)
roots = [1 + max(W(full & ~b), W(full & b)) for b in bits if (full & b) and (full & ~b)]
out['380_adaptive'] = dict(worst=W(full), roots=roots, total=A(full), memo=W.cache_info().currsize)
R['380 adaptive worst 7, every root phase attains 7'] = W(full) == 7 and len(roots) == 24 and set(roots) == {7}
R['380 optimal total depth 520 (mean 6.419753)'] = A(full) == 520
R['380 Kraft: 47 leaves at 6 and 34 at 7 give 520 and sum 1'] = 47 * 6 + 34 * 7 == 520 and 47 / 64 + 34 / 128 == 1

# ---------- CB-381 ----------
cons, adap, joint, complete_masks, mean557 = Counter(), Counter(), Counter(), [], []
for m in range(256):
    f = obs(m)
    v = {s: [f(orbit[s][p][0]) for p in range(P)] for s in S}
    if len({tuple(x) for x in v.values()}) < 81: continue
    complete_masks.append(m)
    d = []
    for s in S:
        for k in range(1, P + 1):
            if sum(1 for t in S if v[t][:k] == v[s][:k]) == 1: d.append(k); break
    c = max(d); Wm = adaptive(v)[0]; a = Wm((1 << 81) - 1)
    cons[c] += 1; adap[a] += 1; joint[(c, a)] += 1
    if sum(d) == 557: mean557.append(m)
out['381'] = dict(complete=len(complete_masks), consecutive=dict(sorted(cons.items())), adaptive=dict(sorted(adap.items())),
                  joint={'%d/%d' % k: n for k, n in sorted(joint.items())}, mean557=mean557)
R['381 120 complete rules of 256'] = len(complete_masks) == 120
R['381 consecutive histogram {9:24,10:30,11:12,14:42,17:12}'] = dict(cons) == {9: 24, 10: 30, 11: 12, 14: 42, 17: 12}
R['381 adaptive histogram {7:66,8:42,10:6,11:6}'] = dict(adap) == {7: 66, 8: 42, 10: 6, 11: 6}
R['381 joint histogram as reported'] = {'%d/%d' % k: n for k, n in joint.items()} == {'9/7': 24, '10/7': 24, '10/8': 6, '11/7': 6, '11/8': 6, '14/7': 12, '14/8': 30, '17/10': 6, '17/11': 6}
R['381 every complete rule improves adaptively'] = all(c > a for (c, a) in joint)
R['381 mean 557/81 masks 59,87,143,220,234,241'] = mean557 == [59, 87, 143, 220, 234, 241]
R['381 mask 241 is the complement of {0,2,3,4}'] = all(obs(241)(a) == 1 - REF(a) for a in range(9))
R['381 132 of 512 rules optimal (66 x 2)'] = adap[7] * 2 == 132

# ---------- CB-383 ----------
def classes(f):
    return Counter(tuple(f(orbit[s][p][0]) for p in range(P)) for s in S)
c3 = sorted(classes(lambda a: a % 3).values())
H = sum(n / 81 * math.log2(n) for n in c3)
out['383'] = dict(fibers=c3, residual_bits=H, full=len(classes(lambda a: a)))
R['383 full channel identifies all 81'] = len(classes(lambda a: a)) == 81
R['383 mod-3 fibers [9,18,18,18,18], residual 4.058813890 bits'] = c3 == [9, 18, 18, 18, 18] and abs(H - 4.058813890) < 1e-9

# ---------- CB-384 ----------
def partition(m):
    f = obs(m); g = {}
    for s in S: g.setdefault(tuple(f(orbit[s][p][0]) for p in range(P)), []).append(s)
    return frozenset(frozenset(v) for v in g.values())
parts = {m: partition(m) for m in range(256)}
inc = [m for m in range(1, 256) if len(parts[m]) < 81]
def meet(*ps):
    lab = {}
    for i, p in enumerate(ps):
        for j, blk in enumerate(p):
            for s in blk: lab.setdefault(s, []).append(j)
    return len({tuple(v) for v in lab.values()})
pairs = list(itertools.combinations(inc, 2))
jh = Counter(meet(parts[a], parts[b]) for a, b in pairs)
ih = Counter(len(parts[m]) for m in inc)
distinct = {}
for m in inc: distinct.setdefault(parts[m], []).append(m)
reps = sorted(min(v) for v in distinct.values())
mult = {min(v): len(v) for v in distinct.values()}
P12 = {min(v): k for k, v in distinct.items()}
edges = sorted((a, b) for a, b in itertools.combinations(reps, 2) if meet(P12[a], P12[b]) == 81)
# minimal successful coalitions over the 12 partitions
succ = []
for r in range(1, 13):
    for c in itertools.combinations(reps, r):
        if any(set(x) <= set(c) for x in succ): continue
        if meet(*[P12[m] for m in c]) == 81: succ.append(c)
def Hres(p): return sum(len(b) / 81 * math.log2(len(b)) for b in p)
out['384'] = dict(incomplete=len(inc), pairs=len(pairs), complete_pairs=jh[81], joint_hist=dict(sorted(jh.items())),
                  individual_hist=dict(sorted(ih.items())), reps=reps, rep_classes=[len(P12[m]) for m in reps],
                  multiplicities=[mult[m] for m in reps], edges=edges, minimal=succ, H4=Hres(parts[4]), H24=Hres(parts[24]))
R['384 135 incomplete nonconstant rules'] = len(inc) == 135
R['384 9045 pairs, 960 complete'] = len(pairs) == 9045 and jh[81] == 960
R['384 joint histogram as reported'] = dict(jh) == {9: 3, 17: 3, 29: 15, 33: 84, 37: 21, 41: 81, 73: 1929, 77: 5949, 81: 960}
R['384 individual histogram as reported'] = dict(ih) == {5: 1, 9: 2, 17: 2, 29: 2, 31: 3, 33: 8, 37: 3, 41: 6, 73: 54, 77: 54}
R['384 12 distinct partitions with reported masks, classes, multiplicities'] = (reps == [1, 4, 24, 36, 37, 60, 66, 73, 90, 109, 129, 219]
    and [len(P12[m]) for m in reps] == [73, 33, 31, 17, 77, 41, 31, 9, 37, 29, 31, 5] and [mult[m] for m in reps] == [54, 8, 1, 2, 54, 6, 1, 2, 3, 2, 1, 1])
R['384 complete edges form a star at mask 4'] = edges == [(1, 4), (4, 24), (4, 37), (4, 60), (4, 66), (4, 90), (4, 129)]
R['384 exactly seven minimal successful coalitions, all pairs'] = len(succ) == 7 and all(len(c) == 2 for c in succ)
R['384 residual entropies 1.4088555562 and 1.5373990742 bits'] = abs(Hres(parts[4]) - 1.4088555562) < 1e-9 and abs(Hres(parts[24]) - 1.5373990742) < 1e-9
R['384 pair count 8*(54+1+54+6+1+3+1) = 960'] = 8 * (54 + 1 + 54 + 6 + 1 + 3 + 1) == 960

json.dump(dict(results=R, values=out), open(sys.argv[1] if len(sys.argv) > 1 else 'verify_a.json', 'w'), indent=1, default=str)
for k, v in R.items(): print('PASS' if v else 'FAIL', k)
print('A: %d/%d' % (sum(R.values()), len(R)))
