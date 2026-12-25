#!/usr/bin/env python3
"""CB-858: an audit of the assumptions behind the forgetting observer (CB-850 to CB-854, P0108 §10.5).
The earlier results fixed: (i) the observed world's start Y0 = (0, 1); (ii) the observer forgets at depth g = 1; (iii) it forgets both
coordinates; (iv) forgetting is a fresh, inexhaustible bath. Each assumption is varied here.
U1 (X, k = 3, 4; g = 1, 2; six starts) the eps b d couplings depend on the valuation v of Y0 and on the grain g:
   unit gain 2(k - g - v), weak gain 2(k - g - 1 - v) trits (zero when negative). "Unit reaches the maximum" needs Y0 primitive and g = 1.
U2 (D) under eps b d an observed world at rest receives nothing, at every depth: Y = 0 gives d = 0, so the kick vanishes and A 0 = 0.
U3 (D, X) the pair-force gain does not depend on Y0, even at rest: the kick depends on b - d only, so a common shift of both worlds along
   the native law commutes with the dynamics; it permutes the observer's coarse classes, and the average over classes is unchanged.
U4 (X, k = 2, 3) forgetting only a, or only b, gives the same limiting gain as forgetting both; forgetting only b saturates one step later.
U5 (X, k = 2) forgetting replaced by a reversible exchange of X's fine digits with an environment of E native worlds (a conveyor belt):
   E = 1: the entropy of observer and observed is not monotone, and returns exactly to its start: pair at t = 120, unit at t = 4800.
   E = 2: it reaches the fresh-bath limits (unit 2, pair 16/9 trits) and holds them, until a deep return (pair: 2/3 trit at t = 599 to 600).
   The arrow of CB-850 to CB-853, endless one included, is the limit of an inexhaustible bath; with any finite environment it recurs."""
import numpy as np, itertools, math, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
L3 = math.log2(3)
def hY(kind, b, d): return {'weak': 3 * b * d, 'unit': b * d, 'pair': -((b - d) ** 4)}[kind]
def hX(kind, b, d): return {'weak': 3 * b * d, 'unit': b * d, 'pair': (b - d) ** 4}[kind]
def per_class(kind, c0, Y0, k, g, T):
    m = 3 ** k; G = 3 ** g; n1 = 3 ** (k - g); a0, b0 = c0
    ys = np.array([Y0[0] * m + Y0[1]], dtype=np.int64); ws = np.array([1.0]); out = []; be = np.arange(n1, dtype=np.int64)
    for t in range(T):
        out.append(float(-(ws * np.log2(ws)).sum() / L3))
        c, d = ys // m, ys % m; d0 = int(d[0] % G); assert len(set((d % G).tolist())) == 1
        b = (b0 + G * be)[None, :]
        nd = (c[:, None] + d[:, None] + hY(kind, b, d[:, None])) % m; ny = (np.broadcast_to(d[:, None], nd.shape) * m + nd).ravel()
        ys, inv = np.unique(ny, return_inverse=True); ws = np.bincount(inv, weights=np.broadcast_to((ws / n1)[:, None], nd.shape).ravel())
        a0, b0 = b0, (a0 + b0 + hX(kind, b0, d0)) % G
    return np.array(out)
starts = {(0, 1): 0, (1, 1): 0, (0, 3): 1, (3, 3): 1, (0, 9): 2, (0, 0): 99}
G1 = {}
for kind in ('unit', 'weak', 'pair'):
    for g in (1, 2):
        for Y0 in starts:
            for k in (3, 4):
                if g >= k: continue
                G1[(kind, g, Y0, k)] = np.mean([per_class(kind, c0, Y0, k, g, 60)[-1] for c0 in itertools.product(range(3 ** g), repeat=2)])
ok1 = all(abs(G1[('unit', g, Y0, k)] - max(2 * (k - g - v), 0)) < 1e-6 and abs(G1[('weak', g, Y0, k)] - max(2 * (k - g - 1 - v), 0)) < 1e-6
          for g in (1, 2) for Y0, v in starts.items() for k in (3, 4) if g < k)
check('U1 unit gain 2(k - g - v), weak gain 2(k - g - 1 - v) (k = 3, 4; g = 1, 2; v = valuation of Y0)', ok1)
check('U2 an observed world at rest receives nothing under eps b d (gain 0, every case)', all(abs(G1[(kd, g, (0, 0), k)]) < 1e-9 for kd in ('unit', 'weak') for g in (1, 2) for k in (3, 4) if g < k))
check('U3 the pair-force gain is the same for all six starts (16(k - g)/9 here)', all(abs(G1[('pair', g, Y0, k)] - 16 * (k - g) / 9) < 1e-6 for g in (1, 2) for Y0 in starts for k in (3, 4) if g < k))
def full(kind, k, forget, T=60):
    m = 3 ** k; n = m * m; a, b, c, d = np.meshgrid(*[np.arange(m)] * 4, indexing='ij')
    h1 = {'weak': 3 * b * d, 'unit': b * d}.get(kind); h2 = h1
    if kind == 'pair': h1 = (b - d) ** 4; h2 = -h1
    perm = (((b * m + (a + b + h1) % m) * n) + d * m + (c + d + h2) % m).ravel()
    P = np.zeros((m, m, m, m)); P[:, :, 0, 1] = 1 / n; q = m // 3; out = []
    for t in range(T):
        p = P.ravel(); p = p[p > 1e-15]; out.append(-(p * np.log2(p)).sum() / L3)
        Q = np.zeros(n * n); Q[perm] = P.ravel(); P = Q.reshape(m, m, m, m)
        if 'a' in forget: P = np.broadcast_to(P.reshape(q, 3, m, m, m).sum(0, keepdims=True) / q, (q, 3, m, m, m)).reshape(m, m, m, m)
        if 'b' in forget: P = np.broadcast_to(P.reshape(m, q, 3, m, m).sum(1, keepdims=True) / q, (m, q, 3, m, m)).reshape(m, m, m, m)
        P = np.ascontiguousarray(P)
    out = np.array(out); return round(out[-1] - out[0], 6), next(t for t in range(T) if abs(out[t] - out[-1]) < 1e-9)
ok4 = True
for kind in ('unit', 'pair', 'weak'):
    for k in (2, 3):
        r = {f: full(kind, k, f) for f in ('ab', 'a', 'b')}
        ok4 &= r['ab'][0] == r['a'][0] == r['b'][0] and r['a'][1] == r['ab'][1] and (r['b'][1] == r['ab'][1] + 1 or r['ab'][0] == 0)
        print('   %-4s k = %d: forget both %s, only a %s, only b %s (gain, saturation time)' % (kind, k, r['ab'], r['a'], r['b']))
check('U4 forgetting only a or only b gives the same limit; only b saturates one step later', ok4)
def belt(kind, E, T, k=2):
    m = 3 ** k
    grid = np.indices((m, m) + (m, m) * E).reshape(2 + 2 * E, -1).T.astype(np.int64); N = grid.shape[0]
    S = np.zeros((N, 4 + 2 * E), dtype=np.int64); S[:, 0:2] = grid[:, 0:2]; S[:, 3] = 1; S[:, 4:] = grid[:, 2:]
    S0 = S.copy(); HXY = []; ret = None
    for t in range(T):
        key = ((S[:, 0] * m + S[:, 1]) * m + S[:, 2]) * m + S[:, 3]; _, cnt = np.unique(key, return_counts=True); p = cnt / N
        HXY.append(-(p * np.log2(p)).sum() / L3)
        a, b, c, d = S[:, 0], S[:, 1], S[:, 2], S[:, 3]
        h1 = {'weak': 3 * b * d, 'unit': b * d}.get(kind); h2 = h1
        if kind == 'pair': h1 = (b - d) ** 4; h2 = -h1
        na, nb, nc, nd = b % m, (a + b + h1) % m, d % m, (c + d + h2) % m
        Z = S[:, 4:].reshape(N, E, 2); nZ = np.stack([Z[:, :, 1], (Z[:, :, 0] + Z[:, :, 1]) % m], axis=2)
        fa, fb, fe, ff = na // 3, nb // 3, nZ[:, 0, 0] // 3, nZ[:, 0, 1] // 3
        na, nb = na % 3 + 3 * fe, nb % 3 + 3 * ff; nZ[:, 0, 0] = nZ[:, 0, 0] % 3 + 3 * fa; nZ[:, 0, 1] = nZ[:, 0, 1] % 3 + 3 * fb
        nZ = np.roll(nZ, -1, axis=1); S = np.concatenate([np.stack([na, nb, nc, nd], axis=1), nZ.reshape(N, 2 * E)], axis=1)
        if ret is None and np.array_equal(S, S0): ret = t + 1
    g = np.array(HXY) - HXY[0]; return g, ret
gp1, rp1 = belt('pair', 1, 130); gu1, ru1 = belt('unit', 1, 4810)
nonmono = any(gu1[t + 1] < gu1[t] - 1e-9 for t in range(20)) and any(gp1[t + 1] < gp1[t] - 1e-9 for t in range(20))
check('U5a E = 1: not monotone; exact return of the whole system at t = 120 (pair) and t = 4800 (unit)', nonmono and rp1 == 120 and ru1 == 4800 and abs(gp1[120]) < 1e-9 and abs(gu1[4800]) < 1e-9, '%s, %s' % (rp1, ru1))
gu2, _ = belt('unit', 2, 12); gp2, _ = belt('pair', 2, 605)
check('U5b E = 2: reaches the fresh-bath limits (unit 2 by t = 6, pair 16/9) and then returns deeply (pair 2/3 trit at t = 599 and 600)',
      abs(gu2[6] - 2) < 1e-9 and abs(gp2.max() - 16 / 9) < 1e-9 and abs(gp2[599] - 2 / 3) < 1e-9 and abs(gp2[600] - 2 / 3) < 1e-9, 'pair max %.4f' % gp2.max())
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
