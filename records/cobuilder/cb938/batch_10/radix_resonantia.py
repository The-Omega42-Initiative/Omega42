# Independent recomputation: OMEGAVOX I, RADIX II-X, RECOGNITIO I-II, RESONANTIA I-VIII, UNITAS, SAPIENTIA I, SACRA arithmetic.
from collections import Counter, deque
from itertools import product, combinations
from math import gcd, log2, log10, sin, cos, pi, sqrt
import cmath, json
M = 9
S = [(a, b) for a in range(M) for b in range(M)]
idx = {x: i for i, x in enumerate(S)}
def prim(x): return bool(x[0] % 3 or x[1] % 3)
P = [x for x in S if prim(x)]
def cls(x): return "prim" if prim(x) else ("zero" if x == (0, 0) else "wheel")
def Ap(x, j=1):
    for _ in range(j): x = (x[1], (x[0]+x[1]) % M)
    return x
def mul(x, y):
    a, b = x; c, d = y
    return ((a*c+b*d) % M, (a*d+b*c+b*d) % M)
def Nn(x): return (x[0]**2 + x[0]*x[1] - x[1]**2) % M
def add(x, y): return ((x[0]+y[0]) % M, (x[1]+y[1]) % M)
def sc(c, x): return (c*x[0] % M, c*x[1] % M)
def det(u, v): return (u[0]*v[1]-u[1]*v[0]) % M
def dot(u, x): return (u[0]*x[0]+u[1]*x[1]) % M
def rowA(u): return (u[1], (u[0]+u[1]) % M)
units = [x for x in S if Nn(x) % 3]
orbits = []; seen = set()
for x in S:
    if x in seen: continue
    o = [x]; y = Ap(x)
    while y != x: o.append(y); y = Ap(y)
    seen |= set(o); orbits.append(o)
orb_of = {x: i for i, o in enumerate(orbits) for x in o}
out = {}

# ---- OMEGAVOX I
c = 299792458
out["VOX"] = {"THz": [c/700e-9/1e12, c/380e-9/1e12], "octave": log2(700/380),
              "logfrac_pct": 100*(log10(c/380e-9)-log10(c/700e-9))/25, "linfrac_pct": 100*(c/380e-9-c/700e-9)/1e25,
              "nodes": [sum(1 for j in range(24) if (2*k*j) % 24 == 12) for k in range(24)],
              "char_kernel": {f"{k[0]}:{k[1]}": n for k, n in Counter((cls(h), sum(1 for x in S if dot(h, x) == 0)) for h in S).items()},
              "readouts": [len({x[0] for x in S}), len({(x[0], Ap(x)[0]) for x in S})]}
lam = lambda h: 4*sin(pi*h[0]/9)**2 + 4*sin(pi*h[1]/9)**2
out["VOX"]["eig_(1,0),(0,1),(1,1)"] = [lam((1, 0)), lam((0, 1)), lam((1, 1))]

# ---- RADIX II
dirs = {}
for u in P:
    key = frozenset(sc(s, u) for s in range(9) if s % 3)
    dirs[key] = u
lines = set()
for key, u in dirs.items():
    for x in S:
        lines.add(frozenset(add(x, sc(t, u)) for t in range(9)))
lines = list(lines)
ppl = Counter(len(L) for L in lines); lpp = Counter(sum(1 for L in lines if x in L) for x in S)
pc = Counter()
for x, y in combinations(S, 2):
    n = sum(1 for L in lines if x in L and y in L)
    same = (x[0] % 3, x[1] % 3) == (y[0] % 3, y[1] % 3)
    pc[(same, n)] += 1
roots = [r for r in S if mul(r, r) == add(r, (1, 0))]
# A transitive on 12 directions
dlist = list(dirs.keys())
def Adir(key): return frozenset(Ap(x) for x in key)
orbd = {dlist[0]}; k_ = dlist[0]
for _ in range(30): k_ = Adir(k_); orbd.add(k_)
out["RII"] = {"directions": len(dirs), "lines": len(lines), "pts_per_line": dict(ppl), "lines_per_pt": dict(lpp),
              "pairs": {f"same_red={k[0]},lines={k[1]}": n for k, n in pc.items()}, "roots_t2=t+1": roots,
              "A_orbit_on_dirs": len(orbd)}

# ---- RADIX III
inv_preds = []
for mask in range(32):
    st = set().union(*[set(orbits[i]) for i in range(5) if mask >> i & 1]) if mask else set()
    inv_preds.append(st)
card = Counter(len(s) for s in inv_preds)
fib_of = lambda x: (x[0] % 3, x[1] % 3)
fibres = {}
for x in S: fibres.setdefault(fib_of(x), set()).add(x)
fibre_unions = set()
for mask in range(512):
    st = frozenset().union(*[fibres[f] for i, f in enumerate(sorted(fibres)) if mask >> i & 1]) if mask else frozenset()
    fibre_unions.add(st)
common = sum(1 for s in inv_preds if frozenset(s) in fibre_unions)
atoms = {(orb_of[x], fib_of(x)) for x in S}
# finite difference D f = f o A - f, rank over reals = 81 - number of orbits
out["RIII"] = {"invariant_predicates": len(inv_preds), "card_census": dict(sorted(card.items())), "fibre_opens": len(fibre_unions),
               "common_opens": common, "join_atoms": len(atoms), "groupoid_arrows": 81*24,
               "thin_arrows": sum(len(o)**2 for o in orbits), "Df_kernel_dim": len(orbits), "Df_rank": 81-len(orbits)}

# ---- RADIX IV
mult = [sum(1 for o in orbits if (k*len(o)) % 24 == 0) for k in range(24)]
G = units  # <A,2I> acts as multiplication by units? check: A = mult by t, 2I = mult by 2
Gset = {(1, 0)}; fr = deque([(1, 0)])
while fr:
    g = fr.popleft()
    for h in [(0, 1), (2, 0)]:
        z = mul(g, h)
        if z not in Gset: Gset.add(z); fr.append(z)
pairorb = Counter(); seenp = set()
for x in S:
    for y in S:
        if (x, y) in seenp: continue
        o = {(mul(g, x), mul(g, y)) for g in Gset}
        seenp |= o; pairorb[len(o)] += 1
out["RIV"] = {"mult": mult, "mult_hist": dict(Counter(mult)), "commutant_dim_A": sum(m*m for m in mult),
              "G_size": len(Gset), "G_pair_orbits": dict(pairorb), "G_commutant_dim": sum(pairorb.values()),
              "G_on_wheel_stabilizer": len(Gset)//len({mul(g, (3, 0)) for g in Gset})}

# ---- linear algebra helper: rank mod prime
def rank_mod(rows, p):
    rows = [[v % p for v in r] for r in rows]; rk = 0; ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = pow(rows[rk][col], p-2, p)
        rows[rk] = [v*iv % p for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col]:
                f = rows[i][col]; rows[i] = [(a-f*b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

# ---- RADIX V: commutant of G-action plus B (|x> -> |3x>) and B^T
porbs = []; seenp = {}
for x in S:
    for y in S:
        if (x, y) in seenp: continue
        o = {(mul(g, x), mul(g, y)) for g in Gset}
        for pr in o: seenp[pr] = len(porbs)
        porbs.append(o)
nb = len(porbs)
Bmap = {x: sc(3, x) for x in S}
# X = sum c_o E_o, X[x][y]=c_{orb(x,y)}. (XB)[x][y] = sum_z X[x][z]B[z][y], B[z][y]=1 iff y=3z ... B|z>=|3z> so B[y][z]=1 iff y=3z.
def eqs(Bm):
    rows = []
    for x in S:
        for y in S:
            r = [0]*nb
            # (XB)[x][y] = sum_z X[x][z] B[z][y]
            for z in S:
                if Bm[z][y]: r[seenp[(x, z)]] += Bm[z][y]
            # (BX)[x][y] = sum_z B[x][z] X[z][y]
            for z in S:
                if Bm[x][z]: r[seenp[(z, y)]] -= Bm[x][z]
            if any(r): rows.append(r)
    return rows
Bmat = {y: {} for y in S}
for z in S: Bmat[sc(3, z)][z] = 1
Bm = {y: {z: Bmat[y].get(z, 0) for z in S} for y in S}
BmT = {y: {z: Bmat[z].get(y, 0) for z in S} for y in S}
rowsV = eqs(Bm) + eqs(BmT)
rowsV = list({tuple(r) for r in rowsV})
rk = rank_mod(rowsV, 1000003)
out["RV"] = {"pair_orbits": nb, "commutant_dim_with_B_Bstar": nb - rk, "rank_check_p2": nb - rank_mod(rowsV, 998244353),
             "C2_zero_states": all(sc(9, x) == (0, 0) for x in S), "nonempty_fibres_of_3x": len({sc(3, x) for x in S})}

# ---- RADIX VI
cnt = Counter(sum(1 for x in S if sc(3, Ap(x, k)) == sc(3, x)) for k in range(24))
out["RVI"] = {"census": dict(cnt), "B_rank": len({sc(3, x) for x in S}), "orbit_real_dim": (64+7*4+9) - 72}

# ---- RADIX VIII: weights w_j per orbit with H = sum w_j L_j commuting with B
def Lap(o):
    Lm = Counter()
    n = len(o)
    if n == 1: return Lm
    for i, x in enumerate(o):
        y = o[(i+1) % n]; Lm[(x, x)] += 2 if n > 2 else 0
        Lm[(x, y)] -= 1; Lm[(y, x)] -= 1
    return Lm
Ls = [Lap(o) for o in orbits]
rows8 = []
for x in S:
    for y in S:
        r = []
        for Lm in Ls:
            # (BL)[x][y] - (LB)[x][y]; B[x][z]=1 iff x=3z
            bl = sum(Lm.get((z, y), 0) for z in S if sc(3, z) == x)
            lb = Lm.get((x, sc(3, y)), 0)
            r.append(bl - lb)
        if any(r): rows8.append(r)
r8 = rank_mod(rows8, 1000003)
out["RVIII"] = {"orbit_sizes": [len(o) for o in orbits], "solution_dim": len(orbits) - r8,
                "still_free": all(r[[len(o) for o in orbits].index(1)] == 0 for r in rows8)}

# ---- RADIX IX
def comps(Dset):
    seen_ = set(); n = 0
    for x in S:
        if x in seen_: continue
        n += 1; q = deque([x]); seen_.add(x)
        while q:
            y = q.popleft()
            for d in Dset:
                z = add(y, d)
                if z not in seen_: seen_.add(z); q.append(z)
    return n
def diam(Dset):
    D = {(0, 0): 0}; q = deque([(0, 0)])
    while q:
        y = q.popleft()
        for d in Dset:
            z = add(y, d)
            if z not in D: D[z] = D[y]+1; q.append(z)
    return max(D.values()) if len(D) == 81 else None
Gorb = [set(P), {x for x in S if cls(x) == "wheel"}]
g4 = []
for mask in range(4):
    Dset = set().union(*[Gorb[i] for i in range(2) if mask >> i & 1]) if mask else set()
    g4.append((len(Dset), comps(Dset), diam(Dset)))
Aorb_nz = [set(o) for o in orbits if o != [(0, 0)]]
g16 = []
for mask in range(16):
    Dset = set().union(*[Aorb_nz[i] for i in range(4) if mask >> i & 1]) if mask else set()
    inv_closed = all(sc(8, d) in Dset for d in Dset)
    g16.append((len(Dset), comps(Dset) == 1, inv_closed))
out["RIX"] = {"four_graphs(deg,components,diam)": g4, "A_graphs": len(g16), "A_connected": sum(1 for g in g16 if g[1]),
              "min_connected_degree": min(g[0] for g in g16 if g[1]), "all_inversion_closed": all(g[2] for g in g16)}

# ---- RADIX X
frames = {}
for x in P:
    Dx = frozenset([x, sc(8, x), Ap(x), sc(8, Ap(x))])
    frames.setdefault(Dx, []).append(x)
Dlist = list(frames)
def hist(Dset):
    D = {(0, 0): 0}; q = deque([(0, 0)])
    while q:
        y = q.popleft()
        for d in Dset:
            z = add(y, d)
            if z not in D: D[z] = D[y]+1; q.append(z)
    h = Counter(D.values()); return [h[i] for i in range(max(h)+1)]
hists = {tuple(hist(D)) for D in Dlist}
incidence = Counter(sum(1 for D in Dlist if d in D) for d in P)
D0 = Dlist[0]
ov = Counter(len(D0 & D) for D in Dlist if D != D0)
# A action on frames
def Aframe(D): return frozenset(Ap(x) for x in D)
cyc = Counter(); seenf = set()
for D in Dlist:
    if D in seenf: continue
    L = 0; E = D
    while True:
        seenf.add(E); E = Aframe(E); L += 1
        if E == D: break
    cyc[L] += 1
out["RX"] = {"frames": len(Dlist), "distance_hists": [list(h) for h in hists], "incidence": dict(incidence),
             "overlap_with_fixed": dict(ov), "A_cycles": dict(cyc)}

# ---- RECOGNITIO II
def joint(rows):
    return len({tuple(dot(u, x) for u in rows) for x in S})
per_row = Counter()
for u in P:
    per_row[tuple(sorted(Counter(joint([u, v]) for v in P).items()))] += 1
red = lambda u: frozenset((s*u[0] % 3, s*u[1] % 3) for s in (1, 2))
dirsz = Counter(red(u) for u in P)
trip = Counter()
for u in P:
    for v in P:
        for w in P:
            trip["full" if len({red(u), red(v), red(w)}) >= 2 else "notFull"] += 1
# check criterion by direct joint image on a sample of 3 rows
chk = all((joint([u, v, w]) == 81) == (len({red(u), red(v), red(w)}) >= 2) for u in P[:12] for v in P[::5] for w in P[::7])
out["RECII"] = {"per_row": [str(k) for k in per_row], "rows_with_that": list(per_row.values()), "directions": dict(Counter(dirsz.values())),
                "triples": dict(trip), "criterion_sample_ok": chk}

# ---- RESONANTIA I
seqs = {x: tuple(Ap(x, j)[0] for j in range(24)) for x in S}
rot = {min(s[i:]+s[:i] for i in range(24)) for s in seqs.values()}
out["RESI"] = {"distinct": len(set(seqs.values())), "rotation_classes": len(rot), "first_two": len({s[:2] for s in seqs.values()})}

# ---- RESONANTIA II
out["RESII"] = {"orbits": dict(Counter(len(o) for o in orbits)), "phase_mult": mult,
                "L_eig4_mult": sum(1 for o in orbits for k in range(len(o)) if abs(4*sin(pi*k/len(o))**2 - 4) < 1e-12),
                "L_zero_mult": len(orbits)}

# ---- RESONANTIA III: peak and IPR of m-mode packets vs formula
rows3 = []
for n in (8, 24, 72):
    for m in (1, 2, 3, 4, 8, n):
        psi = [sum(cmath.exp(2j*pi*k*j/n) for k in range(m))/sqrt(n*m) for j in range(n)]
        pr = [abs(p)**2 for p in psi]
        ipr = sum(p*p for p in pr)
        f = (2*m*m+1)/(3*n*m) if 2*m-1 <= n else None
        rows3.append((n, m, round(max(pr), 12), round(ipr, 12), None if f is None else round(f, 12)))
out["RESIII"] = rows3

# ---- RESONANTIA V
prod_c = Counter(cls(mul(x, y)) for x in S for y in S)
covA = sum(1 for x in S for y in S if mul(Ap(x), Ap(y)) == Ap(mul(x, y)))
covA2 = sum(1 for x in S for y in S if mul(Ap(x), Ap(y)) == Ap(mul(x, y), 2))
out["RESV"] = {"products": dict(prod_c), "A_cov": covA, "A2_cov": covA2}

# ---- RESONANTIA VI
def fmap(name):
    if name == "A": return lambda x: Ap(x)
    if name == "C": return lambda x: sc(Nn(x), x)
    if name == "Q": return lambda x: sc(Nn(x)**2 % 9, x)
    if name == "AC": return lambda x: Ap(sc(Nn(x), x))
    if name == "AQ": return lambda x: Ap(sc(Nn(x)**2 % 9, x))
    if name == "A2C": return lambda x: Ap(sc(Nn(x), x), 2)
    if name == "G": return lambda x: sc((1+Nn(x)**2) % 9, x)
    if name == "F": return lambda x: sc((1-Nn(x)**2) % 9, x)
def census(f):
    img = {f(x) for x in S}
    # recurrent states
    rec = set()
    for x in S:
        y = x
        for _ in range(200): y = f(y)
        rec.add(y)
        z = f(y)
        while z != y: rec.add(z); z = f(z)
    cyc = Counter(); seenc = set()
    for x in rec:
        if x in seenc: continue
        L = 0; y = x
        while True:
            seenc.add(y); y = f(y); L += 1
            if y == x: break
        cyc[L] += 1
    depth = max(next(t for t in range(100) if (lambda z: z in rec)(_it(f, x, t))) for x in S)
    return {"image": len(img), "cycles": dict(sorted(cyc.items())), "transient": 81 - len(rec), "maxdepth": depth}
def _it(f, x, t):
    for _ in range(t): x = f(x)
    return x
out["RESVI"] = {n: census(fmap(n)) for n in ["A", "C", "Q", "AC", "AQ", "A2C", "G", "F"]}
Ff = fmap("F")
fsz = Counter(Ff(x) for x in S)
out["RESVI"]["norm_census"] = dict(sorted(Counter(Nn(x) for x in S).items()))
out["RESVI"]["F_fibres"] = {str(idx[y] and (y[0]*9+y[1])): n for y, n in sorted(fsz.items())}
out["RESVI"]["F_idempotent"] = all(Ff(Ff(x)) == Ff(x) for x in S)

# ---- RESONANTIA VII: pushforward P of F; harmonic survival; singular values; trace
img = sorted({Ff(x) for x in S})
Fourier_surv = []
# P on the Fourier mode spaces: since P commutes with U, count image dimension per eigenphase: image spanned by e_y, y in image (9 states: Wheel 8-cycle + zero)
surv = [sum(1 for o in orbits if set(o) <= set(img) and (k*len(o)) % 24 == 0) for k in range(24)]
sv2 = sorted(fsz.values(), reverse=True)
trL = sum(2 for o in orbits if len(o) > 1 for _ in o)
trL_surv = sum(2 for o in orbits if len(o) > 1 and set(o) <= set(img) for _ in o)
x2 = (0, 2); y2 = Ff(x2)
out["RESVII"] = {"survive": surv, "total": mult, "sing_sq": sv2, "trace_L": trL, "trace_surv": trL_surv, "removed": trL - trL_surv,
                 "example_F(0,2)": y2}

# ---- RESONANTIA VIII
R1 = lambda a, b, k: abs(1 + cmath.exp(2j*pi*k*a/24) + cmath.exp(2j*pi*k*b/24))**2/9
vals = [(a, b, R1(a, b, 1)) for a in range(24) for b in range(24)]
means = Counter()
for a in range(24):
    for b in range(24):
        mk = sum(R1(a, b, k) for k in range(24))/24
        mult_ = Counter([0, a, b]); expct = sum(v*v for v in mult_.values())/9
        means[abs(mk-expct) < 1e-12] += 1
out["RESVIII"] = {"zeros": [(a, b) for a, b, v in vals if abs(v) < 1e-12], "ones": [(a, b) for a, b, v in vals if abs(v-1) < 1e-12],
                  "mean": sum(v for *_, v in vals)/576, "levels": len({round(v, 10) for *_, v in vals}),
                  "balanced_R3": R1(8, 16, 3), "mean_over_k_formula_ok": dict(means)}

# ---- UNITAS II, III
h = lambda x: x[0] % 9; g = lambda x: (x[0]+3*x[1]) % 9
jp = Counter((h(x), g(x)) for x in S)
out["UNII"] = {"pairs": len(jp), "preimages": sorted(set(jp.values()))}
ns = Counter()
for x in S:
    key = "reduced" if not prim(x) else f"primitive norm square {Nn(x)**2 % 9}"
    ns[key] += 1
orbit_const = all(len({Nn(x)**2 % 9 for x in o}) == 1 for o in orbits)
distinct3 = len({Nn(o[0])**2 % 9 for o in orbits if len(o) == 24})
out["UNIII"] = {"census": dict(ns), "N2_orbit_const": orbit_const, "prim_orbits_distinct": distinct3,
                "N(Ax)=-N(x)": all(Nn(Ap(x)) == (-Nn(x)) % 9 for x in S)}

# ---- SAPIENTIA I
sap = Counter(len({add(sc(u1, Ap(b)), sc(u2, b)) for u1 in range(9) for u2 in range(9)}) for b in S)
out["SAPI"] = dict(sap)

# ---- SACRA arithmetic checks
out["SACRA"] = {"II_1/4-1/6": 1/4-1/6, "II_meanVar_diff": 0.20833333333333337-0.12500000000000003,
                "IV_variance_formula": {d: 1/d-1/24 for d in (2, 4, 6, 8, 12, 24)},
                "IV_hist_binomial": {2*j: __import__('math').comb(12, j) for j in range(1, 13)},
                "V_triples": __import__('math').comb(12, 3)}
print(json.dumps(out, default=str))
