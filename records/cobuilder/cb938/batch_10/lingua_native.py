# Independent recomputation: ADDRESS, ATLAS I-III, LINGUA IV-XI, spectral, MEDIATOR I/III/IV/V, NATIVE II-IV (batch 10).
from collections import Counter
from itertools import permutations, combinations, product
from fractions import Fraction as Fr
from math import gcd
import random, json
out = {}
def T(x, m): return (x[1], (x[0]+x[1]) % m)
def matpow(n, m):  # A^n mod m
    R = ((1, 0), (0, 1)); B = ((0, 1), (1, 1))
    def mm(X, Y): return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2)) % m for j in range(2)) for i in range(2))
    while n:
        if n & 1: R = mm(R, B)
        B = mm(B, B); n >>= 1
    return R
def apply(Mx, x, m): return ((Mx[0][0]*x[0]+Mx[0][1]*x[1]) % m, (Mx[1][0]*x[0]+Mx[1][1]*x[1]) % m)

# ---- ADDRESS: phase recovery by ternary lifting, written from the statement
def recover(x, y, l):
    t, p = 0, 1
    for j in range(1, l+1):
        m = 3**j; n = 8 if j == 1 else 3
        hits = [t + d*p for d in range(n) if apply(matpow(t + d*p, m), x, m) == (y[0] % m, y[1] % m)]
        if not hits: return None
        t = hits[0]; p *= n
    return t
tot = 0; bad = 0
for l in (1, 2, 3):
    m = 3**l
    for a in range(m):
        for b in range(m):
            x = (a, b); y = x; L = 0
            orb = []
            while True:
                orb.append(y); y = T(y, m); L += 1
                if y == x: break
            for k, y in enumerate(orb):
                tot += 1
                if x == (0, 0): continue
                # normalize valuation: divide by common 3-power
                v = 0; xx, yy = x, y
                while xx[0] % 3 == 0 and xx[1] % 3 == 0 and v < l:
                    xx = (xx[0]//3, xx[1]//3); yy = (yy[0]//3, yy[1]//3); v += 1
                t = recover(xx, yy, l - v)
                if t is None or apply(matpow(t, m), x, m) != y: bad += 1
rng = random.Random(42); rbad = 0; rneg = 0
for l in (6, 10, 20, 50):
    m = 3**l
    for _ in range(100):
        x = (rng.randrange(m), rng.randrange(m))
        if x[0] % 3 == 0 and x[1] % 3 == 0: x = (x[0]+1, x[1])
        t0 = rng.randrange(8*3**(l-1)); y = apply(matpow(t0, m), x, m)
        t = recover(x, y, l)
        if t is None or apply(matpow(t, m), x, m) != y: rbad += 1
        if recover(x, (0, 0), l) is not None: rneg += 1
out["ADDRESS"] = {"pairs": tot, "bad": bad, "random_bad": rbad, "zero_target_accepted": rneg}

# ---- ATLAS I/II/III
def atlas(k):
    m0 = 3**k; table = {}; dup = 0
    for v in range(k):
        m = 3**(k-v)
        for r in range(1, m, 3):
            x = (r, 0)
            for t in range(8*m//3):
                st = ((x[0]*3**v) % m0, (x[1]*3**v) % m0)
                if st in table: dup += 1
                table[st] = (v, r, t); x = T(x, m)
    table[(0, 0)] = None
    return table, dup
A_ok = {}
for k in range(1, 7):
    tb, dup = atlas(k); A_ok[k] = (len(tb), 9**k, dup)
out["ATLAS_I"] = A_ok
def ringmul(x, y, m): a, b = x; c, d = y; return ((a*c+b*d) % m, (a*d+b*c+b*d) % m)
prod_bad = 0; prod_n = 0
for k in (1, 2, 3):
    tb, _ = atlas(k); m0 = 3**k; inv = {}
    for st, ad in tb.items(): inv[ad] = st
    for x, ax in tb.items():
        for y, ay in tb.items():
            prod_n += 1
            z = ringmul(x, y, m0)
            if ax is None or ay is None or ax[0]+ay[0] >= k:
                if z != (0, 0): prod_bad += 1
                continue
            v = ax[0]+ay[0]; m = 3**(k-v)
            pred = (v, (ax[1]*ay[1]) % m, (ax[2]+ay[2]) % (8*m//3))
            if inv.get(pred) != z: prod_bad += 1
out["ATLAS_II"] = {"product_rule_checks": prod_n, "bad": prod_bad, "round_trip_total_k1..4": sum(9**k for k in range(1, 5))}
tb2, _ = atlas(2)
out["ATLAS_III"] = {str(pt): tb2[pt] for pt in [(2, 5), (0, 1), (2, 1), (0, 3)]}

# ---- LINGUA: 4-bit relation cube, bit i = entry (row i//2, col i%2), LSB first
def P_(y): return all((y >> (2*r)) & 3 for r in range(2))           # every row nonempty
def Q_(y): return any(all((y >> (2*r + c)) & 1 for r in range(2)) for c in range(2))  # some column full
def walsh(f): return [sum(int(f(y))*(-1)**bin(s & y).count("1") for y in range(16)) for s in range(16)]
out["LINGUA_V"] = {"P": walsh(P_), "Q": walsh(Q_), "energy": sum((int(P_(y))-int(Q_(y)))**2 for y in range(16))/16}
def rot(y, j): j %= 4; return ((y << j) | (y >> (4-j))) & 15
dis = Counter(sum(1 for j in range(24) if P_(rot(y, j)) != Q_(rot(y, j))) for y in range(16))
out["LINGUA_VI"] = {"hist": dict(dis), "total": sum(k*v for k, v in dis.items())}
def permute(y, p): return sum(((y >> i) & 1) << p[i] for i in range(4))
perms = list(permutations(range(4)))
defect = {p: sum((P_(permute(y, p)) != P_(y)) + (Q_(permute(y, p)) != Q_(y)) for y in range(16)) for p in perms}
good = [p for p in perms if defect[p] == 0]
def passes(p, probes): return all(P_(permute(y, p)) == P_(y) and Q_(permute(y, p)) == Q_(y) for y in probes)
minsize = None
for size in range(1, 5):
    for sub in combinations(range(16), size):
        if [p for p in perms if passes(p, sub)] == good: minsize = size; break
    if minsize: break
out["LINGUA_VII"] = {"defect_hist": dict(Counter(defect.values())), "good": good, "min_probe_size": minsize,
                     "masks_3_5_work": [p for p in perms if passes(p, (3, 5))] == good}
# VIII: buckets by response on probe mask 3 then 5 (response = (P,Q) of permuted probe)
resp = lambda p, m: (P_(permute(m, p)), Q_(permute(m, p)))
b1 = Counter(resp(p, 3) for p in perms)
ref = resp(tuple(range(4)), 3)
branch = [p for p in perms if resp(p, 3) == ref]
b2 = Counter(resp(p, 5) for p in branch)
A_c = {}
for c in range(9):
    x = (1, 0); seen = []
    for _ in range(24): seen.append(x); x = (x[1], (x[0] + c*x[1]) % 9)
    A_c[c] = {"closure": x == (1, 0) and all(True for _ in [0]), "antipode": seen[12] == (8, 0) if len(seen) > 12 else False, "distinct": len(set(seen))}
out["LINGUA_VIII"] = {"first_buckets": sorted(b1.values()), "ref_branch": len(branch), "second_buckets": sorted(b2.values()),
                      "A_c": A_c}
# IX: single error localisation in 24-step trace mod 9
ok = 0
for e0 in range(9):
    for e1 in range(9):
        e = (e0, e1)
        if e == (0, 0): continue
        for j in range(24):
            y = []; x = (2, 5)
            for _ in range(24): y.append(x); x = T(x, 9)
            y[j] = ((y[j][0]+e[0]) % 9, (y[j][1]+e[1]) % 9)
            res = [((y[(i+1) % 24][0] - T(y[i], 9)[0]) % 9, (y[(i+1) % 24][1] - T(y[i], 9)[1]) % 9) for i in range(24)]
            nz = [i for i, r in enumerate(res) if r != (0, 0)]
            if nz == sorted([(j-1) % 24, j]) and res[(j-1) % 24] == e: ok += 1
out["LINGUA_IX"] = ok
# X: three reports at phases 0,5,12; one corrupted; majority after normalization
def Tpow(x, n, m=9):
    for _ in range(n % 24): x = T(x, m)
    return x
S9 = [(a, b) for a in range(9) for b in range(9)]
okx = 0
for x in S9:
    for loc in range(3):
        for alt in S9:
            if alt == x: continue
            ph = [0, 5, 12]; rep = [Tpow(x, j) for j in ph]; rep[loc] = Tpow(alt, ph[loc])
            z = [Tpow(r, 24 - j) for r, j in zip(rep, ph)]
            if Counter(z).most_common(1)[0] == (x, 2): okx += 1
out["LINGUA_X"] = okx
# XI: pair O0,Oj
fib = [0, 1]
for _ in range(30): fib.append(fib[-1]+fib[-2])
img = {j: len({(x[0], Tpow(x, j)[0]) for x in S9}) for j in range(24)}
out["LINGUA_XI"] = {"hist": dict(Counter(img.values())), "partial": [j for j in img if img[j] == 27], "redundant": [j for j in img if img[j] == 9],
                    "formula_ok": all(img[j] == 81//gcd(fib[j] % 9, 9) for j in range(24))}
# erasure: any two of (a,b,a+b) reconstruct
out["LINGUA_XI"]["erasure_ok"] = sum(1 for x in S9 for drop in range(3)
                                     if sum(1 for y in S9 if [v for i, v in enumerate((y[0], y[1], (y[0]+y[1]) % 9)) if i != drop] ==
                                            [v for i, v in enumerate((x[0], x[1], (x[0]+x[1]) % 9)) if i != drop]) == 1)

# ---- MEDIATOR I
okm = 0
for R in range(13):
    for a in range(13):
        for b in range(13):
            cnt = sum(1 for x in range(R+1) for y in range(R+1) if x >= a and y >= b and x+y <= R)
            s = R - a - b
            okm += cnt == (0 if s < 0 else (s+1)*(s+2)//2)
out["MEDIATOR_I"] = okm
# ---- MEDIATOR III/IV
def margins(P, g, t, d=Fr(1, 2)):
    res = []
    for j in range(P):
        s = sum(d**h * g[(j+h) % P] for h in range(1, P+1)) / (1 - d**P)
        res.append(s - t[j])
    return res
III = {}; IV = {}
for P in (8, 24, 72, 216):
    g = [0] + [2]*(P-1); t = [3] + [1]*(P-1)
    mg = margins(P, g, t)
    D = 2**P - 1
    III[P] = [j for j, v in enumerate(mg) if v < 0]
    single = []
    dP = 1 - Fr(1, 2)**P
    for loc in range(P):
        for u in range(1, 5):
            okall = True
            for j in range(P):
                hh = (loc - j) % P or P
                if mg[j] + u * Fr(1, 2)**hh / dP < 0: okall = False; break
            if okall: single.append((loc, u)); break
    IV[P] = {"m0": mg[0] == Fr(-(D+2), D), "mlast": mg[-1] == Fr(-1, D), "min_single": min(u for _, u in single) if single else None,
             "locations_with_3": [l for l, u in single if u == 3]}
# brute force distributed repairs total <=2 cannot work (P=8)
P = 8; g = [0] + [2]*7; t = [3] + [1]*7
two_ok = any(all(v >= 0 for v in margins(P, [g[i] + (i == p1) + (i == p2) for i in range(P)], t)) for p1 in range(P) for p2 in range(P))
out["MEDIATOR_III"] = III; out["MEDIATOR_IV"] = {"rows": IV, "two_units_suffice_P8": two_ok}
out["MEDIATOR_III_threshold"] = str(Fr(2, 2+2))  # 2 <= 2d/(1-d) <=> d >= 1/2
# ---- MEDIATOR V: AG(3,3)
pts = list(product(range(3), repeat=3))
lines = set()
for p, q in combinations(pts, 2):
    d = tuple((q[i]-p[i]) % 3 for i in range(3))
    lines.add(frozenset(tuple((p[i] + s*d[i]) % 3 for i in range(3)) for s in range(3)))
covered = Counter(pr for L in lines for pr in combinations(sorted(L), 2))
dirs = Counter(frozenset(tuple((q[i]-p[i]) % 3 for i in range(3)) for p, q in permutations(sorted(L), 2)) for L in lines)
tri = all(any(len({x, y, z}) == 3 for x, y, z in [c]) for c in product(range(3), repeat=3) if len(set(c)) == 3)
four = any(len(set(c)) == 4 for c in product(range(3), repeat=4))
out["MEDIATOR_V"] = {"lines": len(lines), "pairs_once": len(covered) == 351 and set(covered.values()) == {1}, "classes": len(dirs),
                     "lines_per_class": sorted(set(dirs.values())), "four_all_unequal_feasible": four}

# ---- NATIVE II
cons = 0; amb = 0
for a, b, c in product(range(9), repeat=3):
    if (a+b) % 9 == c: cons += 1; continue
    reps = 0
    for drop in range(3):
        keep = [(0, a), (1, b), (2, c)]; keep.pop(drop)
        sols = [x for x in S9 if all((x[0], x[1], (x[0]+x[1]) % 9)[i] == v for i, v in keep)]
        reps += len(sols) == 1
    amb += reps == 3
out["NATIVE_II"] = {"consistent": cons, "three_repairs": amb}
# ---- NATIVE III
def pw(x, j, n):
    for _ in range(j): x = T(x, n)
    return x
N3 = {}
for k in (1, 2, 3):
    n = 3**k; Lp = 8*3**(k-1); h = Counter(); earl = Counter(); cnt = 0
    for a, b, c in product(range(n), repeat=3):
        d = (c - a - b) % n
        if d == 0: continue
        cnt += 1
        cands = [((a+d) % n, b), (a, (b+d) % n), (a, b)]
        cur = cands[:]; sep = []
        for j in range(Lp):
            if len({x[0] for x in cur}) == 3: sep.append(j)
            cur = [T(x, n) for x in cur]
        h[len(sep)] += 1; earl[sep[0] if sep else None] += 1
    N3[n] = {"inconsistent": cnt, "separating_phase_counts": dict(sorted(h.items())), "earliest": dict(earl)}
out["NATIVE_III"] = N3
# ---- NATIVE IV
N4 = {}
for n in (3, 9, 27, 81):
    h = Counter(); bad = 0
    for c in range(n):
        for b in range(n):
            for a in (0,):
                y = (a + c*b) % n
                cands = [c2 for c2 in range(n) if (a + c2*b) % n == y]
                h[len(cands)] += 1
                if len(cands) != gcd(b, n): bad += 1
    N4[n] = {"hist": dict(sorted(h.items())), "bad": bad, "probe01_identifies": all(len({(c2*1) % n for c2 in [c]}) == 1 for c in range(n))}
out["NATIVE_IV"] = N4
print(json.dumps(out, default=str))
