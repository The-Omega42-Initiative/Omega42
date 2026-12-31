# Independent recomputation: INTELLIGENTIA I and METAPHYSICA I-X (batch 10). Standard library only.
from collections import Counter, deque
from itertools import product
import json
M = 9
S = [(a, b) for a in range(M) for b in range(M)]
def prim(x): return bool(x[0] % 3 or x[1] % 3)
P = [x for x in S if prim(x)]
def cls(x): return "prim" if prim(x) else ("zero" if x == (0, 0) else "wheel")
def mat_vec(Mx, v, m=9): return ((Mx[0][0]*v[0]+Mx[0][1]*v[1]) % m, (Mx[1][0]*v[0]+Mx[1][1]*v[1]) % m)
def mm(X, Y, m=9): return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2)) % m for j in range(2)) for i in range(2))
I2 = ((1, 0), (0, 1)); A = ((0, 1), (1, 1))
def Ap(x, j=1):
    for _ in range(j): x = (x[1], (x[0]+x[1]) % M)
    return x
def mul(x, y):  # ring (Z/9)[t]/(t^2-t-1), x=a+bt
    a, b = x; c, d = y
    return ((a*c + b*d) % M, (a*d + b*c + b*d) % M)
def det(u, v, m=9): return (u[0]*v[1]-u[1]*v[0]) % m
def Nn(x): return (x[0]*x[0] + x[0]*x[1] - x[1]*x[1]) % M
out = {}

# INTELLIGENTIA I: primitive cyclic vectors in GL2(Z9)
mats = [((a, b), (c, d)) for a, b, c, d in product(range(9), repeat=4) if ((a*d-b*c) % 3)]
h = Counter(); Acount = None
for Mx in mats:
    n = sum(1 for v in P if det(v, mat_vec(Mx, v)) % 3)
    h[n] += 1
    if Mx == A: Acount = n
out["INT_GL2"] = [len(mats), dict(sorted(h.items())), Acount]

# METAPHYSICA I
units = [x for x in S if Nn(x) % 3]
idem = [x for x in S if mul(x, x) == x]
nf = Counter(Nn(x) for x in S)
orbsize = Counter(len({mul(u, x) for u in units}) for x in S)
def Aorbits(states):
    seen = set(); L = []
    for x in states:
        if x in seen: continue
        o = [x]; y = Ap(x)
        while y != x: o.append(y); y = Ap(y)
        seen |= set(o); L.append(len(o))
    return sorted(L)
out["MI"] = {"units": len(units), "idempotents": idem, "norm_fibres": dict(sorted(nf.items())),
             "unit_orbit_by_state": dict(orbsize), "A_orbits": Aorbits(S),
             "t_is_A": all(mul((0, 1), x) == Ap(x) for x in S)}

# METAPHYSICA II
A8 = A
for _ in range(7): A8 = mm(A8, A)
D = tuple(tuple(((A8[i][j] - I2[i][j]) // 3) % 3 for j in range(2)) for i in range(2))
okA8 = all((A8[i][j]-I2[i][j]) % 3 == 0 for i in range(2) for j in range(2))
def orbit_census(m):
    seen = set(); c = Counter()
    for a in range(m):
        for b in range(m):
            if (a, b) in seen: continue
            x = (a, b); L = 0
            while True:
                seen.add(x); x = (x[1], (x[0]+x[1]) % m); L += 1
                if x == (a, b): break
            c[L] += 1
    return dict(sorted(c.items()))
oc = {k: orbit_census(3**k) for k in range(1, 6)}
fib = [0, 1]
for _ in range(30): fib.append(fib[-1]+fib[-2])
def rowA(u): return (u[1] % 9, (u[0]+u[1]) % 9)
def e1Aj(j):
    u = (1, 0)
    for _ in range(j): u = rowA(u)
    return u
detok = all(det(e1Aj(i), e1Aj(j)) in ((fib[j-i]) % 9, (-fib[j-i]) % 9) for i in range(24) for j in range(i, 24))
unit_gap = sorted({(j-i) % 24 for i in range(24) for j in range(24) if det(e1Aj(i), e1Aj(j)) % 3})
code = {x: tuple(Ap(x, j)[0] for j in range(24)) for x in S}
mind = min(sum(1 for p, q in zip(code[x], code[y]) if p != q) for x in S for y in S if x < y)
out["MII"] = {"A8=I+3D": okA8, "D": D, "orbit_census": oc, "det_is_pmF": detok,
              "unit_gaps_not_div4": all(g % 4 for g in unit_gap) and len(unit_gap) == 18, "code_min_distance": mind}

# METAPHYSICA III
out["MIII"] = {"CF=C": sum(1 for x in S if tuple(3*c % 9 for c in Ap(x, 8)) == tuple(3*c % 9 for c in x)),
               "P0,P8,P16": [(2, 5), Ap((2, 5), 8), Ap((2, 5), 16)], "W5": tuple(3*c % 9 for c in (2, 5)),
               "C_of_P": [tuple(3*c % 9 for c in Ap((2, 5), 8*i)) for i in range(3)],
               "Lx_image": dict(Counter(len({mul(x, y) for y in S}) for x in S)),
               "Lx_commutes_A": all(mul(x, Ap(y)) == Ap(mul(x, y)) for x in S for y in S)}

# METAPHYSICA IV
def inv(u): return next(v for v in units if mul(u, v) == (1, 0))
comm = sum(1 for x in units for z in units for y in S if mul(mul(inv(z), x), Ap(y)) == Ap(mul(mul(inv(z), x), y)))
rt = sum(1 for x in units for z in units if all(mul(mul(inv(x), z), mul(mul(inv(z), x), y)) == y for y in [(1, 0), (0, 1)]))
readout = Counter((cls(y), len({mul(inv(x), y)[0] for x in units})) for y in S)
Sh = ((1, 0), (3, 1))
def Lmat(u): return ((u[0], u[1]), (u[1], (u[0]+u[1]) % 9))
shear_comm = sum(1 for u in units if mm(Lmat(u), Sh) == mm(Sh, Lmat(u)))
shear_b3 = all((mm(Lmat(u), Sh) == mm(Sh, Lmat(u))) == (u[1] % 3 == 0) for u in units)
out["MIV"] = {"commute_checks": comm, "of": 72*72*81, "roundtrip_pairs": rt, "readout": {f"{k[0]}:{k[1]}": n for k, n in readout.items()},
              "shear_commuting_units": shear_comm, "iff_b_div3": shear_b3}

# METAPHYSICA V
def sup(x): return (x[0] != 0) + (x[1] != 0)
sm = Counter((sup(x), min(sup(mul(u, x)) for u in units)) for x in S)
same = all(min(sup(Ap(x, j)) for j in range(24)) == min(sup(mul(u, x)) for u in units) for x in S)
first = Counter(next(j for j in range(24) if sup(Ap(x, j)) == min(sup(Ap(x, k)) for k in range(24))) for x in S)
wsum = sum(k*v for k, v in first.items())
seedaxis = next((j, Ap((2, 5), j)) for j in range(24) if sup(Ap((2, 5), j)) == 1)
out["MV"] = {"support": {f"{k[0]},{k[1]}": n for k, n in sorted(sm.items())}, "A_powers_same": same,
             "first_phase": dict(sorted(first.items())), "weighted_sum": wsum, "seed_first_axis": seedaxis}

# METAPHYSICA VI: monoids generated by subsets of N,V,C,S under composition
gens = {"N": A, "V": ((2, 0), (0, 2)), "C": ((3, 0), (0, 3)), "S": ((1, 0), (3, 1))}
def closure(gs):
    seen = {I2: 0}; q = deque([I2])
    while q:
        X = q.popleft()
        for G in gs:
            Y = mm(G, X)
            if Y not in seen: seen[Y] = seen[X]+1; q.append(Y)
    return seen
sizes = {}
for r in range(16):
    names = "".join(n for i, n in enumerate("NVCS") if r >> i & 1)
    sizes[names or "empty"] = len(closure([gens[n] for n in names]))
full = closure(list(gens.values()))
img = Counter(len({mat_vec(X, v) for v in S}) for X in full)
wl = Counter(full.values())
others = {"R": 23, "X": 12, "Y": 5, "H": 18, "F": 8}
def Apow(n):
    X = I2
    for _ in range(n): X = mm(X, A)
    return X
out["MVI"] = {"sizes": sizes, "image_census": dict(img), "word_lengths": [wl[i] for i in range(max(wl)+1)],
              "X=V^3": Apow(12) == mm(gens["V"], mm(gens["V"], gens["V"]))}

# METAPHYSICA VII
def joint(rows):
    return len({tuple((u[0]*x[0]+u[1]*x[1]) % 9 for u in rows) for x in S})
vii = Counter((joint([u]), joint([u, rowA(u)])) for u in S)
def kpart(u): return frozenset(frozenset(x for x in S if (u[0]*x[0]+u[1]*x[1]) % 9 == c) for c in range(9))
parts_p = len({kpart(u) for u in P}); parts_w = len({kpart(u) for u in S if not prim(u) and u != (0, 0)})
out["MVII"] = {"census": {f"{k[0]},{k[1]}": n for k, n in vii.items()}, "partitions_prim": parts_p, "partitions_wheel": parts_w}

# METAPHYSICA VIII
sol = Counter(sum(1 for y in S if (u[0]*y[0]+u[1]*y[1]) % 9 == (u[0]*u[0]+u[1]*u[1]) % 9) for u in P)
from math import gcd
pairs = Counter(gcd(det(u, v), 9) for u in P for v in P)
out["MVIII"] = {"solutions": dict(sol), "gcd_census": dict(pairs),
                "rel_identity": all((mul(inv(x), y) == (1, 0)) == (x == y) for x in units for y in units)}

# METAPHYSICA IX: equivariant maps and idempotents
fixA = [x for x in S if Ap(x) == x]; fix8 = [x for x in S if Ap(x, 8) == x]; fix24 = S
reps = []; seen = set(); per = {}
for x in S:
    if x in seen: continue
    o = [x]; y = Ap(x)
    while y != x: o.append(y); y = Ap(y)
    seen |= set(o); reps.append(x); per[x] = len(o)
orbit_of = {}
for r_ in reps:
    for j in range(per[r_]): orbit_of[Ap(r_, j)] = (r_, j)
choices = [[y for y in S if Ap(y, per[r_]) == y] for r_ in reps]
total = 1
for c in choices: total *= len(c)
idem = 0
for combo in product(*choices):
    f = dict(zip(reps, combo))
    ok = True
    for r_, y in f.items():
        rr, j = orbit_of[y]
        if Ap(f[rr], j) != y: ok = False; break  # f(y)=A^j f(rr) must equal y
    if ok: idem += 1
aut = 24**3*6*8
# co-moving row on wheel orbit: need u A^-8 = u, i.e. u A^8 = u
wheel_ok = sum(1 for u in P if (lambda w: w == u)(tuple(sum(u[k]*A8[k][j] for k in range(2)) % 9 for j in range(2))))
prim_ok = sum(1 for u in P if tuple(sum(u[k]*Apow(24)[k][j] for k in range(2)) % 9 for j in range(2)) == u)
out["MIX"] = {"fix": [len(fixA), len(fix8), len(fix24)], "equivariant": total, "idempotent": idem, "aut_formula": aut,
              "linear_equivariant": sum(1 for x in S), "primitive_rows_period8_ok": wheel_ok, "primitive_rows_period24_ok": prim_ok}

# METAPHYSICA X
mh = Counter()
for mask in range(1, 511):
    hs = set()
    for x in S:
        s = []; y = x
        for _ in range(24): s.append((mask >> y[0]) & 1); y = Ap(y)
        hs.add(tuple(s))
    mh[len(hs)] += 1
out["MX"] = {"hist": dict(sorted(mh.items())), "mask73": None}
def dist(mask):
    return len({tuple((mask >> Ap(x, j)[0]) & 1 for j in range(24)) for x in S})
out["MX"]["mask73"] = dist(73); out["MX"]["mask10"] = dist(10)
print(json.dumps(out, default=str))
