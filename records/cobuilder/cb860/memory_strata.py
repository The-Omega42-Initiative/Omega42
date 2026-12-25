#!/usr/bin/env python3
"""CB-860: recompute ChatGPT ΩMEMORY I (61953c55) and find the law of record-history classes of the relative pair world
F(u, v) = (v, u + v + 2 v^4), record h = v^4 mod 3^k, classes = states with identical infinite record histories (partition refinement).
M1 ChatGPT's class counts by record length and final class-size histograms, k = 1 to 6.
M2 (D) every primitive state is alone in its class at every depth. Induction: equal histories mod 3^(k+1) give D' = D + 3^k E; the records
   then differ by 4 v_t^3 (J_t E)_2 mod 3, J_t = DF^t (mod 3), a depth-1 linear map; the vectors v_t (row 2 of J_t) span F_3^2 for every
   primitive residue (rank reached by t <= 3), so E = 0. Base k = 1: nine singleton classes.
M3 (X) a state of valuation j (1 <= j, 4j < k) is D = 3^j D' with D' moving by F_c, c = 2 3^(3j), at depth k - j, and records
   3^(4j) (v'^4 mod 3^(k - 4j)); its classes have 3^(6j) states (3j unseen digits per coordinate) times 2 (D' and -D') while k <= 7j,
   because F_c = A mod 3^(3j) is linear and odd on the digits the records see; for k > 7j the quartic term is visible and the sign is
   resolved. Checked: j = 1 at k = 5, 6, 7 (1458) and k = 8 (729, signs separated); j = 2 at k = 9 (2 3^12).
M4 the rescaled computation reproduces the direct class sizes at k = 5, 6."""
import numpy as np, itertools, sys
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def refine(m, c, rm, mask=None):
    u, v = np.divmod(np.arange(m * m, dtype=np.int64), m)
    Fi = v * m + ((u + v + c * (v ** 4 % m)) % m)
    r = (v ** 4) % rm if rm > 1 else 0 * v
    cls = np.unique(r, return_inverse=True)[1]; cnt = [int(cls.max()) + 1]
    while True:
        new = np.unique(r * (cls.max() + 1) + cls[Fi], return_inverse=True)[1]; cnt.append(int(new.max()) + 1)
        if cnt[-1] == cnt[-2]: break
        cls = new
    sel = new if mask is None else new[mask(u, v)]
    neg = ((-u) % m) * m + ((-v) % m)
    sign = None if mask is None else float(np.mean(new[mask(u, v)] == new[neg[mask(u, v)]]))
    return cnt, dict(sorted(Counter(Counter(sel.tolist()).values()).items())), sign
want = {1: ([2, 4, 6, 8, 9, 9], {1: 9}), 2: ([4, 16, 52, 73, 73], {1: 72, 9: 1}), 3: ([10, 100, 478, 649, 649], {1: 648, 81: 1}),
        4: ([28, 784, 4348, 5833, 5833], {1: 5832, 729: 1}), 5: ([83, 6889, 39452, 52493, 52493], {1: 52488, 729: 1, 1458: 4}),
        6: ([247, 61009, 356032, 472429, 472429], {1: 472392, 1458: 36, 6561: 1})}
got = {k: refine(3 ** k, 2, 3 ** k)[:2] for k in range(1, 7)}
check('M1 ChatGPT class counts by record length and final class-size histograms (k = 1 to 6)', all(got[k][0] == want[k][0] and got[k][1] == want[k][1] for k in want))
def rank3(rows):
    M = [list(r) for r in rows]; rk = 0
    for col in range(2):
        piv = next((i for i in range(rk, len(M)) if M[i][col] % 3), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = 1 if M[rk][col] % 3 == 1 else 2; M[rk] = [x * inv % 3 for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] % 3: f = M[i][col]; M[i] = [(x - f * y) % 3 for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
ranks = {}
for D in itertools.product(range(3), repeat=2):
    if D == (0, 0): continue
    u, v = D; J = np.eye(2, dtype=int); rows = []; first = None
    for t in range(12):
        rows.append(tuple((v * J[1]) % 3))
        if first is None and rank3(rows) == 2: first = t
        J = (np.array([[0, 1], [1, (1 + 2 * v) % 3]]) @ J) % 3; u, v = v, (u + v + 2 * v ** 4) % 3
    ranks[D] = first
prim_single = all(got[k][1].get(1, 0) == 9 ** k * 8 // 9 + (1 if k == 1 else 0) for k in range(1, 7))
check('M2 the linear observability rank is 2 for every primitive residue (reached by t <= 3), so primitive states are alone at every depth; singleton counts equal the primitive counts (k = 2 to 6)',
      all(r is not None and r <= 3 for r in ranks.values()) and prim_single, ranks)
prim = lambda u, v: (u % 3 != 0) | (v % 3 != 0)
res = {}
for j, k in ((1, 5), (1, 6), (1, 7), (1, 8), (2, 9)):
    res[(j, k)] = refine(3 ** (k - j), 2 * 3 ** (3 * j), 3 ** (k - 4 * j), prim)[1:]
    print('   j = %d, k = %d: class sizes %s, share of states in a class with their negative %.3f' % (j, k, res[(j, k)][0], res[(j, k)][1]))
ok3 = all(set(res[(1, k)][0]) == {1458} and res[(1, k)][1] == 1.0 for k in (5, 6, 7)) and set(res[(1, 8)][0]) == {729} and res[(1, 8)][1] == 0.0
ok3 &= set(res[(2, 9)][0]) == {2 * 3 ** 12} and res[(2, 9)][1] == 1.0
check('M3 stratum law: 2 3^(6j) states per class while k <= 7j, 3^(6j) once k > 7j (j = 1: k = 5 to 8; j = 2: k = 9)', ok3)
check('M4 rescaled and direct computations agree at k = 5, 6 (4 and 36 classes of 1458)', res[(1, 5)][0] == {1458: 4} and res[(1, 6)][0] == {1458: 36} and got[5][1][1458] == 4 and got[6][1][1458] == 36)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
