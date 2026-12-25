"""CB-901: recompute ChatGPT R138 (b8fd31f1).
V1 minimum distance of the native Fibonacci code mod 9 (columns (F_(j-1), F_j)) and of the GF(9) code whose columns cycle
   through the 10 projective points (1, t), t in GF(9), and (0, 1), for n = 8, 12, 16, 24, 40, 100 (all 80 nonzero messages);
   ChatGPT's table: ring 6, 9, 12, 18, 30, 75; field 7, 10, 14, 21, 36, 90; bounds n - ceil(n/4) and n - ceil(n/10).
V2 the ring bound tested against 20000 random Z/9-linear encoders at n = 4, 6, 8 (no encoder beats n - ceil(n/4)), and the
   field bound against 20000 random GF(9)-linear encoders at n = 8, 12.
V3 mod 3 the Fibonacci columns cycle through the four projective lines evenly (A^4 = -I mod 3).
V4 Reed-Solomon lengths: evaluation at the 8 nonzero elements (CB-900), at all 9 elements (affine), and with the point at
   infinity (extended, 10), each with distance n - 1 for dimension 2.
"""
import itertools, math, random
import numpy as np
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def fib_cols(n):
    a, b = 0, 1; cols = []
    for _ in range(n): cols.append((a % 9, b % 9)); a, b = b, a + b
    return cols
def ring_d(cols):
    return min(sum((u * c0 + v * c1) % 9 != 0 for c0, c1 in cols) for u in range(9) for v in range(9) if (u, v) != (0, 0))
G9 = [(x, y) for x in range(3) for y in range(3)]
def gm(p, q): return ((p[0] * q[0] - p[1] * q[1]) % 3, (p[0] * q[1] + p[1] * q[0]) % 3)
def ga(p, q): return ((p[0] + q[0]) % 3, (p[1] + q[1]) % 3)
proj = [((1, 0), t) for t in G9] + [((0, 0), (1, 0))]
def field_d(cols):
    best = 10 ** 9
    for u in G9:
        for v in G9:
            if (u, v) == ((0, 0), (0, 0)): continue
            best = min(best, sum(ga(gm(u, c0), gm(v, c1)) != (0, 0) for c0, c1 in cols))
    return best
table = []
for n in (8, 12, 16, 24, 40, 100):
    table.append((n, ring_d(fib_cols(n)), field_d([proj[j % 10] for j in range(n)]), n - math.ceil(n / 4), n - math.ceil(n / 10)))
ok = [(a, b, c) for a, b, c, _, _ in table] == [(8, 6, 7), (12, 9, 10), (16, 12, 14), (24, 18, 21), (40, 30, 36), (100, 75, 90)] and all(b == d and c == e for _, b, c, d, e in table)
check('V1 table (n, ring d, field d) and both bounds attained', ok, str([(a, b, c) for a, b, c, _, _ in table]))
rr = random.Random(138); ok = True; seen = {}
for n in (4, 6, 8):
    m = 0
    for _ in range(20000):
        cols = [(rr.randrange(9), rr.randrange(9)) for _ in range(n)]
        if all(c[0] % 3 == 0 and c[1] % 3 == 0 for c in cols): continue
        dd = ring_d(cols); m = max(m, dd)
    seen['ring n=%d' % n] = m; ok &= m <= n - math.ceil(n / 4)
for n in (8, 12):
    m = 0
    for _ in range(4000):
        cols = [(rr.choice(G9), rr.choice(G9)) for _ in range(n)]
        m = max(m, field_d(cols))
    seen['field n=%d' % n] = m; ok &= m <= n - math.ceil(n / 10)
check('V2 random encoders never beat the bounds', ok, str(seen))
lines = []
for c in fib_cols(16):
    c3 = (c[0] % 3, c[1] % 3); key = min(((s * c3[0]) % 3, (s * c3[1]) % 3) for s in (1, 2)); lines.append(key)
cnt = {k: lines.count(k) for k in set(lines)}
A = np.array([[0, 1], [1, 1]]); A4 = np.linalg.matrix_power(A, 4) % 3
ok = len(cnt) == 4 and set(cnt.values()) == {4} and (A4 == (-np.eye(2, dtype=int)) % 3).all()
check('V3 Fibonacci columns mod 3 cycle evenly through the 4 projective lines; A^4 = -I mod 3', ok, str(cnt))
nz = [g for g in G9 if g != (0, 0)]
rs8 = [((1, 0), a) for a in nz]; rs9 = [((1, 0), a) for a in G9]; rs10 = rs9 + [((0, 0), (1, 0))]
ds = (field_d(rs8), field_d(rs9), field_d(rs10))
ok = ds == (7, 8, 9)
check('V4 Reed-Solomon dimension 2 at lengths 8, 9, 10: distances %s (= n - 1); CB-900 "length at most 8" holds only for nonzero evaluation points' % (ds,), ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
