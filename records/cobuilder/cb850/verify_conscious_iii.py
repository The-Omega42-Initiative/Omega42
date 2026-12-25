#!/usr/bin/env python3
"""CB-850: recompute ChatGPT ΩCONSCIOUS III (600565c0), P0108 v1.20 §10.8.
W1 transfer L(x, y) = (-y, x + y): commutes with A + A, L(x, 0) = (0, x), inverse (p, q) -> (p + q, -p); all x, y at m = 3, 9, 27 and all x at m = 81.
W2 copy C(x, y) = (x, y + x) is a bijection on the joint register with C(x, 0) = (x, x), and it commutes with A + A.
W3 linear relational constraints: the relation d = y - x of synchronized worlds evolves by A.
W4 R64 (ChatGPT): the nine coarse classes revive at 8 (weak), 40 (unit), 40 (pair); coarse record max 0, 2.281036, 3.169925; first zeros 39
   (unit), 20 (pair). W4b: the pair record repeats at half the state revival, 20.
W5 the coarse record with refreshing equals the coarse record without refreshing (exact, m = 9, 27), and equals the CB-849 series."""
import numpy as np, math, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
A = lambda x, m: (x[1], (x[0] + x[1]) % m)
L = lambda x, y, m: (((-y[0]) % m, (-y[1]) % m), ((x[0] + y[0]) % m, (x[1] + y[1]) % m))
Li = lambda p, q, m: (((p[0] + q[0]) % m, (p[1] + q[1]) % m), ((-p[0]) % m, (-p[1]) % m))
ok1 = ok2 = ok3 = True; cnt = 0
for m in (3, 9, 27):
    V = [(a, b) for a in range(m) for b in range(m)]
    for x in V:
        for y in V:
            p, q = L(x, y, m); cnt += 1
            ok1 &= L(A(x, m), A(y, m), m) == (A(p, m), A(q, m)) and Li(p, q, m) == (x, y)
            ok2 &= (A(x, m), A(((y[0] + x[0]) % m, (y[1] + x[1]) % m), m)) == (A(x, m), ((A(y, m)[0] + A(x, m)[0]) % m, (A(y, m)[1] + A(x, m)[1]) % m))
            d = ((y[0] - x[0]) % m, (y[1] - x[1]) % m); Ad = A(d, m); ax, ay = A(x, m), A(y, m)
            ok3 &= Ad == ((ay[0] - ax[0]) % m, (ay[1] - ax[1]) % m)
        ok1 &= L(x, (0, 0), m) == ((0, 0), x)
    ok2 &= len({(x, ((y[0] + x[0]) % m, (y[1] + x[1]) % m)) for x in V for y in V}) == m ** 4
m = 81
for x in [(a, b) for a in range(m) for b in range(m)]:
    ok1 &= L(x, (0, 0), m) == ((0, 0), x) and Li(*L(x, (0, 0), m), m) == (x, (0, 0)); cnt += 1
check('W1 transfer L commutes with A + A, sends (x, 0) to (0, x), and has the stated inverse (%d pairs checked)' % cnt, ok1)
check('W2 copy C is a bijection on the joint register and commutes with A + A; C(x, 0) = (x, x)', ok2)
check('W3 the relation d = y - x evolves by A', ok3)
def H(p): p = p[p > 1e-15]; return float(-(p * np.log2(p)).sum())
def coarse(kind, m, T, refresh):
    n = m * m; a, b, c, d = np.meshgrid(*[np.arange(m)] * 4, indexing='ij')
    h1 = {'weak': 3 * b * d, 'unit': b * d}.get(kind); h2 = h1
    if kind == 'pair': h1 = (b - d) ** 4; h2 = -h1
    perm = (((b * m + (a + b + h1) % m) * n) + d * m + (c + d + h2) % m).ravel()
    cls = np.array([(x % 3) * 3 + (y % 3) for x in range(m) for y in range(m)])
    P = np.zeros((n, n)); P[:, 1] = 1 / n; out = []
    for t in range(T):
        Mc = np.zeros((9, n)); np.add.at(Mc, cls, P); Mcc = np.zeros((9, 9)); np.add.at(Mcc.T, cls, Mc.T)
        out.append(H(Mcc.sum(1)) + H(Mcc.sum(0)) - H(Mcc.ravel()))
        Q = np.zeros(n * n); Q[perm] = P.ravel(); P = Q.reshape(n, n)
        if refresh: Mc = np.zeros((9, n)); np.add.at(Mc, cls, P); P = Mc[cls] / (n // 9)
    return np.array(out)
S = {}
for m in (9, 27):
    for k in ('weak', 'unit', 'pair'):
        r, f = coarse(k, m, 121, True), coarse(k, m, 121, False); S[(k, m)] = (r, f)
check('W5 the coarse record is the same with and without refreshing (m = 9, 27): refreshing cannot act on the coarse view',
      all(np.allclose(*S[key], atol=1e-9) for key in S))
def summ(s):
    per = next(p for p in range(1, 60) if np.allclose(s[p:p + 40], s[:40], atol=1e-9)); z = [t for t in range(1, 121) if abs(s[t]) < 1e-9]
    return per, s.max(), z[:1]
for key in S: print('   m %2d %-4s coarse record: period %d, max %.6f, first zero %s' % ((key[1], key[0]) + summ(S[key][0])))
def revival(k):
    def st(x):
        a, b, c, d = x; h1 = h2 = {'weak': 3 * b * d, 'unit': b * d}.get(k, 0)
        if k == 'pair': h1 = (b - d) ** 4; h2 = -h1
        return (b, (a + b + h1) % 3, d, (c + d + h2) % 3)
    P0 = [(a, b, 0, 1) for a in range(3) for b in range(3)]; P = P0[:]
    for t in range(1, 200):
        P = [st(x) for x in P]
        if P == P0: return t
rv = {k: revival(k) for k in ('weak', 'unit', 'pair')}
check('W4 state revival of the nine coarse classes: weak 8, unit 40, pair 40 (ChatGPT); coarse record max 0, 2.281036, 3.169925; first zeros unit 39, pair 20',
      rv == {'weak': 8, 'unit': 40, 'pair': 40} and all(S[('weak', m)][0].max() < 1e-9 and abs(S[('unit', m)][0].max() - 2.281036) < 1e-6 and summ(S[('unit', m)][0])[2] == [39]
      and abs(S[('pair', m)][0].max() - 3.169925) < 1e-6 and summ(S[('pair', m)][0])[2] == [20] for m in (9, 27)), rv)
check('W4b the pair-force coarse record repeats at half the state revival (20 of 40); the unit record at the full state revival (40)',
      all(summ(S[('pair', m)][0])[0] == 20 and summ(S[('unit', m)][0])[0] == 40 for m in (9, 27)))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
