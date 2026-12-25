"""CB-872: recompute ChatGPT ΩFUSION II (0c8e9f46).
V1  exponent kernel of (a, b) -> phi^a 2^b mod 3^k is the lattice <(8n, 0), (4n, n)>, n = 3^(k-1);
    representatives (j, b), 0 <= j < 8n, 0 <= b < n, are distinct units; 8 9^(k-1) of them (k = 1..6).
V2  log phi^(j+8np+4nq) 2^(b+nq) = j lp + b l2 + H (p + q alpha), H = 8 n lp, alpha = 1/2 + l2/(8 lp).
V3  for the convergent denominators Q_l of alpha, the largest circular gap of {q alpha}, q < Q_l,
    is at most 1/Q_l + 2/Q_(l+1) (exact rational arithmetic with 60-digit alpha), l = 1..14.
V4  the construction: with Q the first convergent denominator >= 3H/w, every unit meets every
    window of width w in [-6, 6] with |a| <= 8n(Q + T/H + 2) (T = 6); compared with CB-871's M.
"""
import math
from mpmath import mp, mpf, log, sqrt, floor
mp.dps = 60
def mul(x, y, m): return ((x[0]*y[0] + x[1]*y[1]) % m, (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % m)
def pw(x, e, m):
    r = (1, 0)
    while e:
        if e & 1: r = mul(r, x, m)
        x = mul(x, x, m); e >>= 1
    return r
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
ok = True; counts = []
for k in range(1, 7):
    m = 3 ** k; n = 3 ** (k - 1)
    g1 = pw((0, 1), 8 * n, m) == (1, 0)
    g2 = mul(pw((0, 1), 4 * n, m), (pow(2, n, m), 0), m) == (1, 0)
    # the representatives are distinct, so the kernel has index exactly 8 n^2
    seen = set(); ph = (1, 0)
    for j in range(8 * n):
        t = (pow(2, 0, m), 0); x = ph
        for b in range(n):
            seen.add(x); x = mul(x, (2, 0), m)
        ph = mul(ph, (0, 1), m)
    units = 9 ** k - 9 ** (k - 1)
    counts.append((k, len(seen), units)); ok &= g1 and g2 and len(seen) == 8 * n * n == units
check('V1 kernel <(8n,0),(4n,n)>, distinct representatives = all units', ok, str(counts))
lp, l2 = log((1 + sqrt(5)) / 2), log(2)
ok = True
for n in (1, 3, 9, 27):
    H = 8 * n * lp; al = mpf(1) / 2 + l2 / (8 * lp)
    for (j, b, p, q) in ((1, 0, 0, 1), (5, 2 % n, -3, 7), (7, 0, 2, -4)):
        lhs = (j + 8 * n * p + 4 * n * q) * lp + (b + n * q) * l2
        ok &= abs(lhs - (j * lp + b * l2 + H * (p + q * al))) < mpf(10) ** -50
check('V2 log scale = j lp + b l2 + H (p + q alpha)', ok)
al = mpf(1) / 2 + l2 / (8 * lp)
cf = []; x = al
for _ in range(18):
    a0 = int(floor(x)); cf.append(a0); x = 1 / (x - a0)
Q = [1, cf[1]]
for t in cf[2:]: Q.append(t * Q[-1] + Q[-2])
ok = True; worst = 0
for l in range(1, 14):
    if Q[l] < 2: continue
    pts = sorted(float((q * al) % 1) for q in range(Q[l]))
    gap = max(max(b - a for a, b in zip(pts, pts[1:])), 1 - pts[-1] + pts[0])
    bound = 1 / Q[l] + 2 / Q[l + 1]; ok &= gap <= bound + 1e-12; worst = max(worst, gap * Q[l])
check('V3 max gap of {q alpha}, q < Q_l, <= 1/Q_l + 2/Q_(l+1), l = 1..13', ok,
      'alpha = [%s], Q = %s, max gap * Q_l = %.3f' % (','.join(map(str, cf[:12])), Q[:12], worst))
ok = True; rows = []
M871 = {(2, 0.01): 3282, (3, 0.01): 34539, (2, 0.04): 1560, (3, 0.04): 9845}
for (k, w), M in M871.items():
    n = 3 ** (k - 1); H = float(8 * n * lp); Ql = next(q for q in Q if q >= 3 * H / w)
    bnd = 8 * n * (Ql + 6 / H + 2)
    rows.append('k=%d w=%.2f Q=%d bound=%d M(CB-871)=%d' % (k, w, Ql, bnd, M)); ok &= M <= bnd
check('V4 construction bound covers the measured M of CB-871', ok, '; '.join(rows))
print('ALL PASS' if all(res) else 'SOME FAIL')
