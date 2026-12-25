#!/usr/bin/env python3
"""CB-851 (R65): the forgetting observer of CB-850 at depth 4. After each forgetting, X is uniform within its class mod 3, so the state is
a distribution on (X mod 3, Y): 9 m^2 states instead of m^4. One step: every x in the class, the coupled map, reduce X mod 3.
G0 the reduced chain reproduces CB-850 exactly at m = 9, 27 (entropy gains, saturation times, record periods, maxima).
G1 at m = 81 (k = 4): the entropy gain and saturation time for each coupling, against the CB-850 conjectures
   (unit 2(k - 1) = 6 trits, pair 16(k - 1)/9 = 48/9 trits, saturation by t = 4).
G2 at m = 81 the late records are periodic with the depth-1 periods (8 weak, 40 unit and pair)."""
import numpy as np, math, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def H(p): p = p[p > 1e-15]; return float(-(p * np.log2(p)).sum())
def chain(kind, m, T):
    n = m * m; q = (m // 3) ** 2; src, dst = [], []
    i, j = np.meshgrid(np.arange(m // 3), np.arange(m // 3), indexing='ij'); i, j = i.ravel(), j.ravel()
    c, d = np.meshgrid(np.arange(m), np.arange(m), indexing='ij'); c, d = c.ravel(), d.ravel()
    for cl in range(9):
        a = (cl // 3 + 3 * i)[:, None]; b = (cl % 3 + 3 * j)[:, None]; C, Dd = c[None, :], d[None, :]
        h1 = {'none': 0 * b * Dd, 'weak': 3 * b * Dd, 'unit': b * Dd}.get(kind); h2 = h1
        if kind == 'pair': h1 = (b - Dd) ** 4; h2 = -h1
        na, nb = np.broadcast_to(b, h1.shape) % m, (a + b + h1) % m; nc, nd = np.broadcast_to(Dd, h1.shape) % m, (C + Dd + h2) % m
        ncl = (na % 3) * 3 + nb % 3; ny = nc * m + nd
        src.append(np.broadcast_to((cl * n + c * m + d)[None, :], h1.shape).ravel().astype(np.int64)); dst.append((ncl * n + ny).ravel().astype(np.int64))
    src, dst = np.concatenate(src), np.concatenate(dst)
    p = np.zeros(9 * n); p[np.arange(9) * n + 1] = 1 / 9
    out = []; yy = np.arange(n); ycl = (yy // m % 3) * 3 + yy % m % 3; w = np.zeros(src.size)
    for t in range(T):
        M = p.reshape(9, n); I = H(M.sum(1)) + H(M.sum(0)) - H(p)
        Mc = np.zeros((9, 9)); np.add.at(Mc.T, ycl, M.T)
        out.append((H(p), I, H(Mc.sum(1)) + H(Mc.sum(0)) - H(Mc.ravel())))
        np.take(p, src, out=w); p = np.bincount(dst, weights=w, minlength=9 * n) / q
    return np.array(out)
def summary(o, T):
    Hj, I, Icc = o.T; sat = next(t for t in range(T) if abs(Hj[t] - Hj[-1]) < 1e-9); tail = I[T - 120:]
    per = next((p for p in range(1, 100) if np.allclose(tail[p:], tail[:-p], atol=1e-9)), None)
    return dict(gain=(Hj[-1] - Hj[0]) / math.log2(3), sat=sat, per=per, Imax=tail.max(), Iccmax=Icc[T - 120:].max())
R = {}
for m, T in ((9, 320), (27, 320), (81, 240)):
    for k in ('none', 'weak', 'unit', 'pair'):
        R[(k, m)] = summary(chain(k, m, T), T)
        print('   m %2d %-4s gain %.6f trits, constant from t = %d, late period %s, record max %.3f, coarse max %.3f' % ((m, k) + tuple(R[(k, m)][x] for x in ('gain', 'sat', 'per', 'Imax', 'Iccmax'))), flush=True)
want = {('weak', 9): (0, 0, 8), ('weak', 27): (2, 2, 8), ('unit', 9): (2, 4, 40), ('unit', 27): (4, 4, 40), ('pair', 9): (16 / 9, 4, 40), ('pair', 27): (32 / 9, 4, 40)}
check('G0 the reduced chain reproduces CB-850 at m = 9, 27', all(abs(R[key]['gain'] - w[0]) < 1e-6 and R[key]['sat'] == w[1] and R[key]['per'] == w[2] for key, w in want.items()))
g = {k: R[(k, 81)] for k in ('none', 'weak', 'unit', 'pair')}
print('   k = 4 conjectures: unit 6, pair %.6f; observed unit %.6f, pair %.6f, weak %.6f' % (48 / 9, g['unit']['gain'], g['pair']['gain'], g['weak']['gain']))
check('G1 unit gain at k = 4 is 2(k - 1) = 6 trits', abs(g['unit']['gain'] - 6) < 1e-6)
check('G1b pair gain at k = 4 is 16(k - 1)/9 = 48/9 trits', abs(g['pair']['gain'] - 48 / 9) < 1e-6, '%.6f' % g['pair']['gain'])
check('G1c saturation by t = 4 at k = 4 (all couplings)', all(v['sat'] <= 4 for v in g.values()), [v['sat'] for v in g.values()])
check('G2 late record periods at k = 4: 8 (weak), 40 (unit, pair)', g['weak']['per'] == 8 and g['unit']['per'] == 40 and g['pair']['per'] == 40, [v['per'] for v in g.values()])
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
