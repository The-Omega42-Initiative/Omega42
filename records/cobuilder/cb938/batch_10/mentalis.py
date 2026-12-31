# Independent recomputation for the MENTALIS V, IX-XVII records (batch 10).
# Written from the record statements; standard library only.
from collections import Counter, deque
from itertools import product
import json

M = 9
S = [(a, b) for a in range(M) for b in range(M)]
def prim(x): return x[0] % 3 or x[1] % 3
P = [x for x in S if prim(x)]
def N(x): return (x[1], (x[0] + x[1]) % M)
def V(x): return (2 * x[0] % M, 2 * x[1] % M)
def Sh(x): return (x[0], (x[1] + 3 * x[0]) % M)
def C(x): return (3 * x[0] % M, 3 * x[1] % M)
out = {}

# ---- MENTALIS IX: reachability
def reach(x, ops):
    seen = {x: 0}; q = deque([x])
    while q:
        y = q.popleft()
        for f in ops:
            z = f(y)
            if z not in seen:
                seen[z] = seen[y] + 1; q.append(z)
    return seen
for name, ops in [("NVS", [N, V, Sh]), ("NVSC", [N, V, Sh, C])]:
    h = Counter(); mx = 0
    for x in S:
        r = reach(x, ops); h[len(r)] += 1; mx = max(mx, max(r.values()))
    out["IX_" + name] = {"hist": dict(h), "maxdist": mx}

# ---- MENTALIS V: carry register
res = []
for q in [3, 9, 27, 81, 243]:
    states = [(a, b) for a in range(q) for b in range(q)]
    cur = states[:]; w = [0] * len(states); n = 0
    while True:
        n += 1
        w = [2 * wi + (1 if a + b >= q else 0) for wi, (a, b) in zip(w, cur)]
        cur = [(b, (a + b) % q) for a, b in cur]
        if len(set(w)) == q * q: break
    res.append((q, n, len(set(w))))
out["V_carry"] = res
x = (2, 5); bits = ""
for i in range(10):
    bits += "1" if x[0] + x[1] >= 9 else "0"; x = N(x)
out["V_seed"] = [bits, int(bits, 2), x]

# ---- MENTALIS X
r = (2, 5); ops = [N, V, Sh]
# distance from x to r in directed graph
def dist_to(target, states, ops):
    pred = {s: [] for s in states}
    for s in states:
        for i, f in enumerate(ops):
            pred[f(s)].append(s)
    D = {target: 0}; q = deque([target])
    while q:
        y = q.popleft()
        for z in pred[y]:
            if z not in D:
                D[z] = D[y] + 1; q.append(z)
    return D
D = dist_to(r, P, ops)
hist = Counter(D.values())
out["X_dist_hist"] = [hist[i] for i in range(max(hist) + 1)]
def desc(x): return {i for i, f in enumerate(ops) if D[f(x)] == D[x] - 1}
def carries(x, n):
    s = []
    for i in range(n):
        s.append(1 if x[0] + x[1] >= 9 else 0); x = N(x)
    return tuple(s)
rows = []
nonref = [x for x in P if x != r]
for n in range(1, 11):
    g = {}
    for x in nonref: g.setdefault(carries(x, n), []).append(x)
    empty = 0
    for k, xs in g.items():
        inter = set.intersection(*[desc(x) for x in xs])
        if not inter: empty += 1
    rows.append((len(g), empty))
out["X_groups"] = rows

# ---- MENTALIS XI
def det(x, y): return (x[0] * y[1] - x[1] * y[0]) % M
def v3(n):
    n %= M
    if n == 0: return 2
    v = 0
    while n % 3 == 0: n //= 3; v += 1
    return v
def R(x, y): return min(2, v3(det(x, y)))
y0 = (1, 0)
out["XI_fixed_y"] = dict(Counter(R(x, y0) for x in P))
out["XI_pairs"] = dict(Counter(R(x, y) for x in P for y in P))
dh = Counter(); noinc = 0; nonal = 0
for y in P:
    targ = [x for x in P if det(x, y) == 0]
    pred = {s: [] for s in P}
    for s in P:
        for f in ops: pred[f(s)].append(s)
    Dy = {t: 0 for t in targ}; q = deque(targ)
    while q:
        a = q.popleft()
        for z in pred[a]:
            if z not in Dy: Dy[z] = Dy[a] + 1; q.append(z)
    for x in P:
        dh[Dy[x]] += 1
        if det(x, y) != 0:
            nonal += 1
            if not any(R(f(x), y) > R(x, y) for f in ops): noinc += 1
out["XI_dist_hist"] = [dh[i] for i in range(max(dh) + 1)]
out["XI_nonaligned_noinc"] = [nonal, noinc]

# ---- MENTALIS XII
def joint_image(rows_, q=9):
    st = [(a, b) for a in range(q) for b in range(q)]
    return len({tuple((u[0] * a + u[1] * b) % q for u in rows_) for a, b in st})
out["XII_pairs"] = dict(Counter(joint_image([u, v]) for u in P for v in P))
def rowA(u, q=9): return (u[1] % q, (u[0] + u[1]) % q)   # u*A for A=[[0,1],[1,1]]
out["XII_uA_full"] = sum(1 for u in P if joint_image([u, rowA(u)]) == 81)
# depth 27 formula check q^2/gcd(det,q) on a sample of all primitive u, v=(fixed set)
from math import gcd
q = 27
P27 = [(a, b) for a in range(q) for b in range(q) if a % 3 or b % 3]
bad = 0
for u in P27[:40]:
    for v in P27:
        dd = (u[0] * v[1] - u[1] * v[0]) % q
        if joint_image([u, v], q) != q * q // gcd(dd, q): bad += 1
out["XII_q27_formula_bad_first40rows"] = bad
out["XII_q27_uA_full"] = sum(1 for u in P27 if joint_image([u, rowA(u, 27)], 27) == 729)

# ---- MENTALIS XIII
def matmul(X, Y, m):
    return [[sum(X[i][k] * Y[k][j] for k in range(2)) % m for j in range(2)] for i in range(2)]
def mpow(X, n, m):
    Rm = [[1, 0], [0, 1]]
    for _ in range(n): Rm = matmul(Rm, X, m)
    return Rm
A = [[0, 1], [1, 1]]
A24 = mpow(A, 24, 81)
Bm = [[(A24[i][j] - (1 if i == j else 0)) // 9 % 9 for j in range(2)] for i in range(2)]
ok_div = all((A24[i][j] - (1 if i == j else 0)) % 9 == 0 for i in range(2) for j in range(2))
Binv = [[8, 2], [2, 1]]
out["XIII_B"] = [Bm, ok_div, matmul(Bm, Binv, 9)]
good = 0; diffs = Counter(); finals = {}
for a in range(81):
    for b in range(81):
        z = (a, b)
        for _ in range(24): z = (z[1], (z[0] + z[1]) % 81)
        x = (a % 9, b % 9); m = (a // 9, b // 9)
        x2 = (z[0] % 9, z[1] % 9); m2 = (z[0] // 9, z[1] // 9)
        d = ((m2[0] - m[0]) % 9, (m2[1] - m[1]) % 9)
        rec = tuple((Binv[i][0] * d[0] + Binv[i][1] * d[1]) % 9 for i in range(2))
        if x2 == x and rec == x: good += 1
        diffs[d] += 1
        finals.setdefault(m2, set()).add(x)
out["XIII_recover"] = good
out["XIII_diff_outputs"] = [len(diffs), set(diffs.values())]
out["XIII_final_upper_sources"] = set(len(v) for v in finals.values())
def order_add(vv):
    k = 1; s = vv
    while s != (0, 0): s = ((s[0] + vv[0]) % 9, (s[1] + vv[1]) % 9); k += 1
    return k
out["XIII_strobe_orders"] = dict(Counter(order_add(tuple((Bm[i][0] * x[0] + Bm[i][1] * x[1]) % 9 for i in range(2))) for x in S))

# ---- MENTALIS XIV
def F(p):
    x, y = p
    return (y, ((x[0] + y[0]) % 9, (x[1] + y[1]) % 9))
pairs = [(x, y) for x in S for y in S]
seen = set(); orb = Counter()
for p in pairs:
    if p in seen: continue
    L = 0; z = p
    while True:
        seen.add(z); z = F(z); L += 1
        if z == p: break
    orb[L] += 1
out["XIV_orbits"] = dict(orb)
def F2inv(p):
    (p1, q1) = p
    return (((2 * p1[0] - q1[0]) % 9, (2 * p1[1] - q1[1]) % 9), ((q1[0] - p1[0]) % 9, (q1[1] - p1[1]) % 9))
out["XIV_F2inv_ok"] = sum(1 for p in pairs if F2inv(F(F(p))) == p)
out["XIV_det_sign"] = sum(1 for (x, y) in pairs if det(*F((x, y))) == (-det(x, y)) % 9)
# conditional reconstruction: given own input x and output y'=x+y recovered y
out["XIV_condrec"] = sum(1 for (x, y) in pairs if (( (F((x, y))[1][0] - x[0]) % 9, (F((x, y))[1][1] - x[1]) % 9) == y))

# ---- MENTALIS XV
units = [u for u in range(9) if u % 3]
laws = [(u, v) for u in units for v in range(9)]
jh = Counter()
for (u, v) in laws:
    for (a, b) in S:
        c = (u * a + v * b) % 9; d = (u * b + v * c) % 9
        c1 = [(u2, v2) for (u2, v2) in laws if (u2 * a + v2 * b) % 9 == c]
        c2 = [(u2, v2) for (u2, v2) in c1 if (u2 * b + v2 * c) % 9 == d]
        jh[(len(c1), len(c2))] += 1
out["XV_joint"] = {f"{k[0]},{k[1]}": n for k, n in sorted(jh.items())}
can = Counter()
for (a, b) in S:
    c = (a + b) % 9; d = (b + c) % 9
    n2 = sum(1 for (u2, v2) in laws if (u2 * a + v2 * b) % 9 == c and (u2 * b + v2 * c) % 9 == d)
    can[("prim" if prim((a, b)) else ("zero" if (a, b) == (0, 0) else "wheel"), n2)] += 1
out["XV_canonical"] = {f"{k[0]}:{k[1]}": n for k, n in can.items()}
# match first two transitions implies match all later (24 steps)
viol = 0
for (u, v) in laws:
    for (a, b) in S:
        tr = [(a, b)]
        for _ in range(26): x_, y_ = tr[-1]; tr.append((y_, (u * x_ + v * y_) % 9))
        for (u2, v2) in laws:
            tr2 = [(a, b)]
            for _ in range(26): x_, y_ = tr2[-1]; tr2.append((y_, (u2 * x_ + v2 * y_) % 9))
            if tr2[1] == tr[1] and tr2[2] == tr[2] and tr2 != tr: viol += 1
out["XV_two_implies_all_violations"] = viol

# ---- MENTALIS XVI
Dr = {r_: dist_to(r_, P, ops) for r_ in P}
Eh = Counter(); signs = {}
for r_ in P:
    for x in P:
        e = Dr[r_][x] - Dr[r_][N(x)]
        Eh[e] += 1; signs.setdefault(x, set()).add((e > 0) - (e < 0))
out["XVI_hist"] = dict(sorted(Eh.items()))
out["XVI_both"] = sum(1 for s in signs.values() if 1 in s and -1 in s)
out["XVI_all3"] = sum(1 for s in signs.values() if len(s) == 3)
out["XVI_seed"] = [(Dr[rr][(2, 5)], Dr[rr][(5, 7)]) for rr in [(0, 4), (0, 1), (2, 2)]]

# ---- MENTALIS XVII
def Apow_vec(x, j):
    for _ in range(j): x = N(x)
    return x
hist_map = {}
for u in P:
    for x in S:
        h = tuple((u[0] * y[0] + u[1] * y[1]) % 9 for y in [Apow_vec(x, j) for j in range(24)])
        hist_map.setdefault(h, []).append((u, x))
out["XVII_hist"] = [len(hist_map), set(len(v) for v in hist_map.values())]
cal = {"prim": Counter(), "wheel": Counter(), "zero": Counter()}
for v in S:
    fib = Counter((u[0] * v[0] + u[1] * v[1]) % 9 for u in P)
    key = "prim" if prim(v) else ("zero" if v == (0, 0) else "wheel")
    cal[key][tuple(sorted(fib.values()))] += 1
out["XVII_calib"] = {k: {str(kk): n for kk, n in c.items()} for k, c in cal.items()}
# two phases of one primitive displacement v recover u
ok = 0
for v in P:
    Av = N(v)
    sig = {}
    for u in P:
        sig.setdefault(((u[0] * v[0] + u[1] * v[1]) % 9, (u[0] * Av[0] + u[1] * Av[1]) % 9), []).append(u)
    if all(len(s) == 1 for s in sig.values()): ok += 1
out["XVII_two_phase_ok"] = ok
# general depth 27: histories and preimages
q = 27
P27 = [(a, b) for a in range(q) for b in range(q) if a % 3 or b % 3]
hm = Counter()
for u in P27:
    for a in range(q):
        for b in range(q):
            x = (a, b); h = []
            for j in range(2):   # first two outputs determine history (A^2=A+I)
                h.append((u[0] * x[0] + u[1] * x[1]) % q); x = (x[1], (x[0] + x[1]) % q)
            hm[tuple(h)] += 1
out["XVII_q27"] = [len(hm), set(hm.values()), q * q - q * q // 9]

print(json.dumps(out, default=lambda o: sorted(o) if isinstance(o, set) else str(o), indent=0))
