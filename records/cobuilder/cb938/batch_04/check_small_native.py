"""Independent checks for CB-358, CB-360, CB-361, CB-366 (batch 04), written from the record text."""
import json, math, os, itertools
from math import comb, log2
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = "records/cobuilder/cb938/batch_04/check_small_native.py"
def save(inv, **kw):
    kw.setdefault("scripts", [SCRIPT])
    json.dump(kw, open(os.path.join(HERE, "results_%s.json" % inv), "w"), indent=1)

M = 9
S = [(a, b) for a in range(M) for b in range(M)]
T = lambda s: (s[1], (s[0] + s[1]) % M)
def orbit(s):
    o = [s]; x = T(s)
    while x != s: o.append(x); x = T(x)
    return o
def hist(s, n=24):
    out = []; x = s
    for _ in range(n): out.append(x[0]); x = T(x)
    return out

# ---------- CB-358
rec = []
cls1 = len({s[0] for s in S}); rec.append(dict(statement="first-coordinate projection classes (any number of repeats)", stated="9", recomputed=str(cls1)))
rec.append(dict(statement="two coordinates distinguish", stated="81", recomputed=str(len(set(S)))))
p = Fraction(7, 10)
def maj(n, p):
    return sum(comb(n, j) * p**j * (1 - p)**(n - j) for j in range(n // 2 + 1, n + 1))
vals = {n: float(maj(n, p)) for n in (1, 3, 5, 11, 101, 1001)}
mix = {n: 0.4 * 0.7 + 0.6 * vals[n] for n in vals}
rec.append(dict(statement="mixture .4p+.6P(n) limit", stated="tends to .88", recomputed="n=1001: %.12f; limit .4*.7+.6*1 = .88" % mix[1001]))
rec.append(dict(statement="independent majority P(n), p=.7", stated="(values not listed)", recomputed=json.dumps({k: round(v, 10) for k, v in vals.items()})))
save("cb358_collective_philosophy_authority", verdict="AGREES", recomputed=rec,
     not_recomputed=[{"statement": "19 JS checks of the instrument", "reason": "the record lists no further values; CB-362 reran the instrument"}],
     note="Exact rational binomial sums; P(1001) is 1 to 10 digits.")

# ---------- CB-360
rec = []
obs = {s: [hist(s)[t] % 7 for t in range(24)] for s in S}
three = [c for c in itertools.combinations(range(1, 24), 2)]
good = sum(1 for (u, v) in three if len({(obs[s][0], obs[s][u], obs[s][v]) for s in S}) == 81)
rec.append(dict(statement="three-phase sets containing phase 0 that distinguish all 81 states (h = a mod 7)", stated="24 of 253", recomputed="%d of %d" % (good, len(three))))
def coach(secret):
    C = list(S); used = []; n = 0
    first = None
    while len(C) > 1:
        best = None
        for ph in range(24):
            if ph in used: continue
            cnt = {}
            for s in C: cnt[obs[s][ph]] = cnt.get(obs[s][ph], 0) + 1
            e = Fraction(sum(v * v for v in cnt.values()), len(C))
            if best is None or e < best[0]: best = (e, ph, cnt)
        if first is None: first = best
        used.append(best[1]); n += 1
        C = [s for s in C if obs[s][best[1]] == obs[secret][best[1]]]
    return n, first
res = [coach(s) for s in S]
dist = {}
for n, _ in res: dist[n] = dist.get(n, 0) + 1
tot = sum(n for n, _ in res)
e0, ph0, cnt0 = res[0][1]
H0 = -sum(v / 81 * log2(v / 81) for v in cnt0.values())
rec.append(dict(statement="states solved in 2 / 3 observations", stated="25 / 56", recomputed="%d / %d" % (dist.get(2, 0), dist.get(3, 0))))
rec.append(dict(statement="mean observations", stated="218/81 = 2.691358", recomputed="%d/81 = %.6f" % (tot, tot / 81)))
rec.append(dict(statement="first expected remaining candidates; first entropy", stated="13; 2.72548 bits", recomputed="%s (phase %d); %.5f bits" % (e0, ph0, H0)))
L = sorted(len(orbit(s)) for s in S)
per = {}
for l in L: per[l] = per.get(l, 0) + 1
rec.append(dict(statement="Arcana states by period", stated="1/8/72", recomputed="/".join(str(per[k]) for k in sorted(per))))
save("cb360_visual_utility_audit", verdict="AGREES", recomputed=rec,
     note="Reading used: observation h = (first coordinate at phase t) mod 7, phases 0..23, greedy minimizes sum n_i^2/|C| with lowest-phase ties, final guess excluded.")

# ---------- CB-361
seen = set(); lens = []
for s in S:
    if s in seen: continue
    o = orbit(s); seen |= set(o); lens.append(len(o))
lens.sort(reverse=True)
seed = orbit((2, 5))
anti = all(((-x[0]) % 9, (-x[1]) % 9) == seed[(i + 12) % 24] for i, x in enumerate(seed))
save("cb361_visual_commons", verdict="AGREES", recomputed=[
    dict(statement="orbit lengths of T mod 9 covering 81 states", stated="24,24,24,8,1", recomputed=",".join(map(str, lens)) + " (cover %d)" % len(seen)),
    dict(statement="seed (2,5) closes and has antipode at half period", stated="seed closure and antipode", recomputed="period %d; T^12 = -x on the orbit: %s" % (len(seed), anti))],
    not_recomputed=[{"statement": "SVG layouts, radii, colors", "reason": "artistic choices, no finite statement"}])

# ---------- CB-366
def mul(X, Y, m=None):
    Z = [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return [[z % m for z in r] for r in Z] if m else Z
A = [[0, 1], [1, 1]]
P = [[1, 0], [0, 1]]
for _ in range(6): P = mul(P, A)
A6 = P; A6r = [[v % 9 for v in r] for r in A6]
sq = mul(A6r, A6r); sqr = [[v % 9 for v in r] for r in sq]
A12 = mul(A6, A6)
w = {}
for s in S:
    k = sum(1 for v in hist(s) if v != 0); w[k] = w.get(k, 0) + 1
save("cb366_qwen_second_assessment", verdict="PARTLY AGREES", recomputed=[
    dict(statement="A^6 over Z; reduced mod 9", stated="[[5,8],[8,13]]; [[5,8],[8,4]]", recomputed="%s; %s" % (A6, A6r)),
    dict(statement="square of the reduced matrix over Z; mod 9", stated="[[89,72],[72,80]]; -I", recomputed="%s; %s" % (sq, sqr)),
    dict(statement="unreduced square A^12", stated="[[89,144],[144,233]]", recomputed=str(A12)),
    dict(statement="weight histogram of 24-phase first-coordinate histories", stated="{0:1,18:8,22:72}", recomputed=json.dumps(dict(sorted(w.items()))))],
    not_recomputed=[{"statement": "illustrative K2,1 mod 9 trajectory with twins distinct at all 24 steps", "reason": "initial state and ring weights not given in the record (CB-368 reports 20 of 24 for its own K2,1 check, so the two depend on the chosen trajectory)"},
                    {"statement": "27 instrument checks", "reason": "not replayed here"}])
print("done")
