# Independent recomputation: BSD I, CRYPT I-VIII, DIMENSION II, IV-VI, FIBONACCI 432, REID mapping (batch 10).
from collections import Counter
from math import log2, sqrt, floor, gcd, pi
import cmath, json
out = {}

# ---- BSD I: E: y^2 + y = x^3 + x^2 - 2x  (a1=0,a2=1,a3=1,a4=-2,a6=0)
a1, a2, a3, a4, a6 = 0, 1, 1, -2, 0
def on(P, p):
    if P is None: return True
    x, y = P
    return (y*y + a1*x*y + a3*y - (x**3 + a2*x*x + a4*x + a6)) % p == 0
def neg(P, p):
    if P is None: return None
    x, y = P
    return (x, (-y - a1*x - a3) % p)
def addp(P, Q, p):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and (y1 + y2 + a1*x2 + a3) % p == 0: return None
    if P == Q:
        num = (3*x1*x1 + 2*a2*x1 + a4 - a1*y1) % p; den = (2*y1 + a1*x1 + a3) % p
    else:
        num = (y2 - y1) % p; den = (x2 - x1) % p
    lam = num * pow(den, -1, p) % p
    nu = (y1 - lam*x1) % p
    x3 = (lam*lam + a1*lam - a2 - x1 - x2) % p
    y3 = (-(lam + a1)*x3 - nu - a3) % p
    return (x3, y3)
def smul(n, P, p):
    R = None; Q = P
    if n < 0: n, Q = -n, neg(P, p)
    while n:
        if n & 1: R = addp(R, Q, p)
        Q = addp(Q, Q, p); n >>= 1
    return R
primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
Np = {}; cand = 0; kern = {}
for p in primes:
    pts = [None] + [(x, y) for x in range(p) for y in range(p) if on((x, y), p)]
    cand += p*p; Np[p] = len(pts)
    nineG = {smul(9, g, p) for g in pts}
    P0 = (0, 0); Q0 = (1, 0)
    K = {(m, n) for m in range(9) for n in range(9)
         if any(addp(addp(smul(m, P0, p), smul(n, Q0, p), p), neg(h, p), p) is None for h in nineG)}
    kern[p] = K
sel = [3, 5, 17, 19, 29]
pairs = []
for i in range(5):
    for j in range(i+1, 5):
        pairs.append(len(kern[sel[i]] & kern[sel[j]]))
K5ok = all(((m - 3*n) % 9 == 0) == ((m, n) in kern[5]) for m in range(9) for n in range(9))
K29ok = all(((m - n) % 9 == 0) == ((m, n) in kern[29]) for m in range(9) for n in range(9))
h11, h22, Rg = .327000773651605, .476711659343740, .15246017794314375
off = sqrt(h11*h22 - Rg); tr = h11 + h22; dsc = sqrt(tr*tr/4 - Rg)
out["BSD_I"] = {"N": [Np[p] for p in primes], "affine_candidates": cand, "kernel_sizes": {p: len(kern[p]) for p in sel},
                "pair_intersections": pairs, "K5_is_m-3n": K5ok, "K29_is_m-n": K29ok, "det": (1*(-1) - (-3)*1) % 9,
                "offdiag": off, "eigen": [tr/2 - dsc, tr/2 + dsc]}

# ---- CRYPT I
rowsC1 = []
for k in range(1, 8):
    m = 3**k; x = (1, 0); seen = set(); ok = True
    Mx = ((1, 0), (0, 1))
    for j in range(8*3**(k-1)):
        u, v = x
        if Mx != ((u, v), (v, (u+v) % m)): ok = False
        seen.add(x)
        x = (x[1], (x[0]+x[1]) % m)
        Mx = ((Mx[0][1], (Mx[0][0]+Mx[0][1]) % m), (Mx[1][1], (Mx[1][0]+Mx[1][1]) % m))  # Mx*A
    rowsC1.append((k, len(seen), x == (1, 0), ok))
out["CRYPT_I"] = rowsC1

# ---- CRYPT III and VI
def maps(m):
    h = m//3
    T = lambda a, b: (b, (a+b) % m)
    C = lambda a, b: ((a + b//h) % m, b)
    def K(a, b):
        a2, b2 = C(a, b); return (a2, (b2 + a2//h) % m)
    return {"T": T, "C": C, "comb": K}
C3 = {}
for m in (9, 27, 81):
    h = m//3; mp = maps(m)
    diffs = [(h, 0), (0, h), (h, h), (1, 0), (0, 1)]
    r = {}
    for name, f in mp.items():
        mx = 0; viol = 0
        for di, d in enumerate(diffs):
            c = Counter()
            for a in range(m):
                for b in range(m):
                    y1 = f(a, b); y2 = f((a+d[0]) % m, (b+d[1]) % m)
                    od = ((y2[0]-y1[0]) % m, (y2[1]-y1[1]) % m); c[od] += 1
                    if di < 3 and (od[0] % h or od[1] % h): viol += 1
            mx = max(mx, max(c.values()))
        r[name] = {"maxprob": mx/(m*m), "violations": viol}
    # combined and (1,0): first output diff always 1? second zero except boundaries
    f = mp["comb"]; first1 = 0; sec0 = 0
    for a in range(m):
        for b in range(m):
            y1 = f(a, b); y2 = f((a+1) % m, b)
            first1 += (y2[0]-y1[0]) % m == 1; sec0 += (y2[1]-y1[1]) % m == 0
    r["comb_(1,0)"] = [first1, sec0, m*m - 3*m]
    C3[m] = r
out["CRYPT_III"] = C3
C6 = {}
for m in (9, 27):
    mp = maps(m); r = {}
    for name, f in mp.items():
        bij = len({f(a, b) for a in range(m) for b in range(m)}) == m*m
        rowmax = []
        for d0 in range(m):
            for d1 in range(m):
                if d0 == d1 == 0: continue
                c = Counter()
                for a in range(m):
                    for b in range(m):
                        y1 = f(a, b); y2 = f((a+d0) % m, (b+d1) % m)
                        c[((y2[0]-y1[0]) % m, (y2[1]-y1[1]) % m)] += 1
                rowmax.append(max(c.values()))
        r[name] = {"bij": bij, "max": max(rowmax)}
        if name == "comb" and m == 9: r[name]["row_max_hist"] = dict(sorted(Counter(rowmax).items()))
    C6[m] = r
out["CRYPT_VI"] = C6

# ---- CRYPT IV: norm value classes
rows4 = []
for k in range(1, 7):
    m = 3**k
    c = Counter((a*a + a*b - b*b) % m for a in range(m) for b in range(m))
    tot = m*m
    H = -sum(v/tot*log2(v/tot) for v in c.values()); col = sum((v/tot)**2 for v in c.values())
    nz = [v for q, v in c.items() if q % m]
    rows4.append({"k": k, "classes": len(c), "H": round(H, 6), "collision": col, "zero_fibre": c[0], "zero_formula": 9**(k//2),
                  "nonzero_fibre_sizes_ok": all(v % (4*3**(k-1)) == 0 for v in nz) if k else None,
                  "nz_sizes": sorted(set(nz))[:4]})
out["CRYPT_IV"] = rows4

# ---- CRYPT V: weight 4 if first coordinate divisible by 3
rows5 = []
for k in range(1, 6):
    m = 3**k
    w = {(a, b): (4 if a % 3 == 0 else 1) for a in range(m) for b in range(m)}
    tot = sum(w.values()); hmin = -log2(max(w.values())/tot)
    moved = sum(1 for (a, b) in w if w[(b, (a+b) % m)] != w[(a, b)])
    # alternative reading: whole state divisible by 3
    w2 = {(a, b): (4 if a % 3 == 0 and b % 3 == 0 else 1) for a in range(m) for b in range(m)}
    tot2 = sum(w2.values()); hmin2 = -log2(4/tot2)
    moved2 = sum(1 for (a, b) in w2 if w2[(b, (a+b) % m)] != w2[(a, b)])
    rows5.append({"k": k, "states": m*m, "Hmin_firstcoord": hmin, "target": log2(9**k)-1, "states_weight_changed_by_A": moved,
                  "Hmin_wholestate": hmin2, "changed_wholestate": moved2})
out["CRYPT_V"] = {"rows": rows5, "total_states": sum(9**k for k in range(1, 6))}

# ---- CRYPT VII: weight spectrum over one full period at depths 1..4
rows7 = {}
for k in range(1, 5):
    m = 3**k; L = 8*3**(k-1); w = Counter()
    for a in range(m):
        for b in range(m):
            if a == b == 0: continue
            x = (a, b); wt = 0
            for _ in range(L): wt += x[0] != 0; x = (x[1], (x[0]+x[1]) % m)
            w[wt] += 1
    rows7[k] = dict(sorted(w.items()))
p = .01
und = 8*(p/8)**18*(1-p)**6 + 72*(p/8)**22*(1-p)**2
out["CRYPT_VII"] = {"spectra": rows7, "total": sum(sum(v.values()) for v in rows7.values()), "undetected_k2_p01": und}

# ---- CRYPT VIII: distance between codewords of (0,0) and (3,0) over 24 phases at depth 2
def cw(x, m=9):
    s = []
    for _ in range(24): s.append(x[0]); x = (x[1], (x[0]+x[1]) % m)
    return s
out["CRYPT_VIII"] = {"d((0,0),(3,0))": sum(1 for u, v in zip(cw((0, 0)), cw((3, 0))) if u != v), "trials": 81*7}

# ---- DIMENSION II
D2 = {}
for k in (2, 3, 4):
    m = 3**k; h = m//3
    C = lambda a, b: ((a + b//h) % m, b)
    Ci = lambda a, b: ((a - b//h) % m, b)
    T = lambda a, b: (b, (a+b) % m)
    base = lambda x: (x[0] % h, x[1] % h)
    inv_ok = all(Ci(*C(a, b)) == (a, b) for a in range(m) for b in range(m))
    one = Counter(); two = Counter()
    for a in range(m):
        for b in range(m):
            x = (a, b)
            one[(base(x), base(C(*x)))] += 1
            two[(base(x), base(C(*x)), base(C(*T(*x))))] += 1
    D2[k] = {"states": m*m, "inverse": inv_ok, "one_bridge_classes": len(one), "one_sizes": sorted(set(one.values())),
             "two_bridge_classes": len(two)}
out["DIM_II"] = D2

# ---- DIMENSION IV
def v3(n, k):
    if n == 0: return k
    v = 0
    while n % 3 == 0: n //= 3; v += 1
    return min(v, k)
D4 = {}; fails = 0; total = 0
for k in range(1, 7):
    m = 3**k; zn = 0
    for a in range(m):
        for b in range(m):
            total += 1
            s = min(v3(a, k), v3(b, k))
            Nv = (a*a + a*b - b*b) % m
            if v3(Nv, k) != min(2*s, k): fails += 1
            Tx = (b, (a+b) % m)
            if min(v3(Tx[0], k), v3(Tx[1], k)) != s: fails += 1
            if s < k:
                mm_ = 3**(k-s); u = (a//3**s, b//3**s)
                if ((Tx[0]//3**s) % mm_, (Tx[1]//3**s) % mm_) != (u[1] % mm_, (u[0]+u[1]) % mm_): fails += 1
            if (a or b) and Nv == 0: zn += 1
    D4[k] = zn
out["DIM_IV"] = {"states": total, "fails": fails, "nonzero_zero_norm": D4, "formula": {k: 9**(k//2)-1 for k in range(1, 7)}}

# ---- DIMENSION V
D5 = {}
for k in range(1, 6):
    L = 4*3**(k-1); bad = 0; nb = 0
    for p_ in range(L):
        for q in range(L):
            p2, q2 = (p_+q) % L, (p_+2*q) % L
            if ((2*p2 - q2) % L, (q2 - p2) % L) != (p_, q): bad += 1
            if (p2*p2 + p2*q2 - q2*q2 - (p_*p_ + p_*q - q*q)) % L: nb += 1
    D5[k] = (L*L, bad, nb)
out["DIM_V"] = {"rows": D5, "total": sum(v[0] for v in D5.values()), "M(1,1)": ((1+1), (1+2))}

# ---- DIMENSION VI
D6 = {}
for m in (4, 12, 36, 108):
    n = 3*m; bad = 0; outs = set(); xa = set()
    for p_ in range(m):
        for q in range(n):
            a = (p_+q) % m; b = (q + 3*a) % n
            q2 = (b - 3*a) % n; p2 = (a - q2) % m
            if (p2, q2) != (p_, q): bad += 1
            outs.add((a, b)); xa.add(a)
    D6[m] = (m*n, bad, len(outs), len(xa))
out["DIM_VI"] = {"rows": D6, "total": sum(v[0] for v in D6.values())}

# ---- FIBONACCI 432
F432 = {}
for d in range(1, 10):
    seen = set(); c = []
    for a in range(9):
        for b in range(9):
            if (a, b) in seen: continue
            x = (a, b); L = 0
            while True:
                seen.add(x); x = (x[1], (x[0] + d*x[1]) % 9); L += 1
                if x == (a, b): break
            c.append(L)
    F432[d] = sorted(c) if d in (1, 2, 7, 8) else max(c)
def pisano(m):
    a, b, n = 0, 1, 0
    while True:
        a, b = b, (a+b) % m; n += 1
        if (a, b) == (0, 1): return n
out["FIB432"] = {"orbits_d": F432, "pi432": pisano(432), "pi25920": pisano(25920),
                 "parts": [pisano(16), pisano(27), pisano(64), pisano(81), pisano(5)]}

# ---- REID: DFT of signed first coordinate of (2,5)
x = (2, 5); s = []
for _ in range(24):
    v = x[0]; s.append(v - 9 if v > 4 else v); x = (x[1], (x[0]+x[1]) % 9)
pw = [round(abs(sum(s[n]*cmath.exp(-2j*pi*k*n/24) for n in range(24)))**2, 6) for k in range(24)]
out["REID"] = {"signal": s, "antiperiodic": all(s[n+12] == -s[n] for n in range(12)), "power": pw}
print(json.dumps(out, default=str))
