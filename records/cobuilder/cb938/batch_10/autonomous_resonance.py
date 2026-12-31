# Independent recomputation for AUTONOMOUS RESONANCE / GENESIS III-XIV (batch 10).
from collections import Counter
from math import gcd, sqrt, cos, sin
from functools import lru_cache
import json
M = 9
S = [(a, b) for a in range(M) for b in range(M)]
def prim(x): return bool(x[0] % 3 or x[1] % 3)
P = [x for x in S if prim(x)]
def T(x): return (x[1], (x[0]+x[1]) % M)
def Tp(x, j):
    for _ in range(j % 24): x = T(x)
    return x
def Nn(x): return (x[0]**2 + x[0]*x[1] - x[1]**2) % M
orbits = []; seen = set()
for x in S:
    if x in seen: continue
    o = [x]; y = T(x)
    while y != x: o.append(y); y = T(y)
    seen |= set(o); orbits.append(o)
orb = {x: i for i, o in enumerate(orbits) for x in o}
out = {}

# I: energy conservation check of the stated exact solution (q=1 start), max exchange to r over a fine grid
rowsI = []
for k in (0, 0.1, 0.5, 1):
    w = sqrt(1+2*k); mx = 0; err = 0
    for i in range(200001):
        t = i*0.01
        q = (cos(t)+cos(w*t))/2; r = (cos(t)-cos(w*t))/2
        p = (-sin(t)-w*sin(w*t))/2; s = (-sin(t)+w*sin(w*t))/2
        H = (p*p+s*s+q*q+r*r+k*(q-r)**2)/2
        err = max(err, abs(H-0.5)); mx = max(mx, (s*s+r*r)/2/0.5 if k == 0 else (s*s+r*r)/2/0.5)
    rowsI.append({"k": k, "max_fraction_in_r_t<=2000": round(mx, 6), "H_err": err})
out["I"] = rowsI

# III: inverse and orbit histogram
out["III"] = {"inverse_ok": sum(1 for x in S if T(((x[1]-x[0]) % M, x[0])) == x),
              "hist": dict(Counter(len(orbits[orb[x]]) for x in S))}

# IV: CRT labels
labels = set(); bad = 0
for i, o in enumerate(orbits):
    if len(o) != 24: continue
    j0 = next(j for j, x in enumerate(o) if (x[0] % 3, x[1] % 3) == (1, 0))
    for n in range(24):
        x = o[(j0+n) % 24]
        labels.add((i, n % 8, n % 3))
        if (Tp(x, 0)[0] % 3, x[1] % 3) != (Tp(o[j0], n)[0] % 3, Tp(o[j0], n)[1] % 3): bad += 1
fib = Counter((x[0] % 3, x[1] % 3) for x in P)
out["IV"] = {"labels": len(labels), "bad": bad, "fine_states_per_coarse": sorted(set(fib.values()))}

# V: history refinement counts for three readouts
def hist_counts(f):
    res = []
    for n in range(1, 26):
        res.append(len({tuple(f(Tp(x, j)) for j in range(n)) for x in S}))
    return res
out["V"] = {"coordinate": hist_counts(lambda x: x[0]), "coarse": hist_counts(lambda x: x[0] % 3),
            "binary": hist_counts(lambda x: int(x[0] == 0))}

# VI: minimax decision tree over full-history classes of the binary zero readout
H = {}
for x in S: H.setdefault(tuple(int(Tp(x, j)[0] == 0) for j in range(24)), []).append(x)
classes = list(H.keys())
calls = [0]
@lru_cache(maxsize=None)
def Dd(fs):
    calls[0] += 1
    if len(fs) <= 1: return 0
    best = None
    for t in range(24):
        s0 = frozenset(c for c in fs if classes[c][t] == 0); s1 = fs - s0
        if not s0 or not s1: continue
        v = 1 + max(Dd(s0), Dd(s1))
        if best is None or v < best: best = v
    return best
root = Dd(frozenset(range(len(classes))))
out["VI"] = {"classes": len(classes), "root_depth": root, "weights": sorted(len(v) for v in H.values()), "subproblems": calls[0]}

# VII: two-speed feedback k=2 at even phase, 1 at odd
def fb_image(L):
    if L == 1: return 1
    return len({(i + (2 if i % 2 == 0 else 1)) % L for i in range(L)})
out["VII"] = {"L8": fb_image(8), "L24": fb_image(24), "W_image": sum(fb_image(len(o)) for o in orbits)}

# VIII: F(i)=i+1 even, i+3 odd
def cyc(L, f):
    seen_ = set(); c = []
    for i in range(L):
        if i in seen_: continue
        n = 0; j = i
        while True:
            seen_.add(j); j = f(j) % L; n += 1
            if j == i: break
        c.append(n)
    return sorted(c)
out["VIII"] = {L: cyc(L, lambda i: i+1 if i % 2 == 0 else i+3) for L in (8, 24)}
out["VIII"]["inverse_ok"] = all(((lambda j: (j-3) % L if j % 2 == 0 else (j-1) % L)((i+1 if i % 2 == 0 else i+3) % L)) == i for L in (8, 24) for i in range(L))

# IX: policy census
IX = {}
for L in (8, 24):
    rows = []
    for a in (1, 3, 5, 7):
        for b in (1, 3, 5, 7):
            f = lambda i: (i + (a if i % 2 == 0 else b)) % L
            c = cyc(L, f)
            rows.append((a, b, len(c), (a+b)//2, gcd(L//2, (a+b)//2) == len(c)))
    cnt = Counter(r[2] for r in rows)
    pareto = [(a, b, cost, cy) for (a, b, cy, cost, _) in rows
              if not any((c2 <= cost and y2 >= cy) and (c2 < cost or y2 > cy) for (_, _, y2, c2, _) in rows)]
    IX[L] = {"counts": dict(sorted(cnt.items())), "formula_ok": all(r[4] for r in rows), "pareto": pareto}
out["IX"] = IX

# X: goal readout g=a mod 3 history closure and factor table
rowsX = []
for n in (1, 2, 3, 4, 8, 24):
    hs = {}
    for x in S:
        h = tuple(Tp(x, j)[0] % 3 for j in range(n)); nxt = Tp(x, n)[0] % 3
        hs.setdefault(h, set()).add(nxt)
    rowsX.append((n, len(hs), sum(1 for v in hs.values() if len(v) > 1)))
fac = []
for q in (1, 2, 3, 4, 6, 8, 12, 24):
    el = [o for o in orbits if len(o) % q == 0]
    fac.append((q, len(el), q*len(el)))
out["X"] = {"rows": rowsX, "factors": fac}

# XI, XII
U = lambda x: x[0]
moves = [((a, b), (c, b)) for a in range(9) for b in range(9) for c in range(a+1, 9)]
J = lambda x: Nn(x)**2 % 9
pres = [(x, y) for x, y in moves if J(x) == J(y)]
reach = [(x, y) for x, y in moves if orb[x] == orb[y]]
out["XI"] = {"strict": len(moves), "preserve": len(pres), "break": len(moves)-len(pres),
             "states_improve": len({x for x, _ in moves}), "states_safe": len({x for x, _ in pres})}
fullnz = 0
for x, y in reach:
    L = len(orbits[orb[x]])
    if sum(U(Tp(y, t)) - U(Tp(x, t)) for t in range(L)) != 0: fullnz += 1
ex = [U(Tp((8, 1), t)) - U(Tp((0, 1), t)) for t in range(24)]
out["XII"] = {"reachable": len(reach), "falseAccept": len(pres)-len(reach), "fullCycleNonzero": fullnz, "example_d": ex,
              "reach_subset_pres": all(J(x) == J(y) for x, y in reach)}

# XIII: robust / expected / perfect values with observation a
def G(x, k, Hh): return sum(U(Tp(x, t+k)) - U(Tp(x, t)) for t in range(Hh))
XIII = []
for Hh in (1, 2, 3, 6, 12, 24):
    rob = []; exp_ = []; perf = []
    for a in range(9):
        F_ = [x for x in S if x[0] == a]
        r_ = max(min(G(x, k, Hh) for x in F_) for k in range(24))
        e_ = max(sum(G(x, k, Hh) for x in F_)/9 for k in range(24))
        p_ = sum(max(G(x, k, Hh) for k in range(24)) for x in F_)/9
        rob.append(r_); exp_.append(e_); perf.append(p_)
    XIII.append({"H": Hh, "robustPositive": sum(1 for r_ in rob if r_ > 0), "robustMean": sum(rob)/9,
                 "expectedMean": sum(exp_)/9, "perfectMean": sum(perf)/9})
out["XIII"] = XIII

# XIV: two primitive rows, horizon 6
Hh = 6
Gt = {x: [G(x, k, Hh) for k in range(24)] for x in S}
res = {}
for u in P:
    for v in P:
        cl = {}
        for x in S: cl.setdefault(((u[0]*x[0]+u[1]*x[1]) % 9, (v[0]*x[0]+v[1]*x[1]) % 9), []).append(x)
        img = len(cl)
        rob = sum(len(F_)*max(min(Gt[x][k] for x in F_) for k in range(24)) for F_ in cl.values())/81
        ex_ = sum(max(sum(Gt[x][k] for x in F_) for k in range(24)) for F_ in cl.values())/81
        r = res.setdefault(img, {"pairs": 0, "rob": 0, "exp": set()})
        r["pairs"] += 1; r["rob"] += rob; r["exp"].add(round(ex_, 9))
out["XIV"] = {k: {"pairs": v["pairs"], "rob_mean": v["rob"]/v["pairs"], "exp_values": sorted(v["exp"])} for k, v in res.items()}
print(json.dumps(out, default=str))
