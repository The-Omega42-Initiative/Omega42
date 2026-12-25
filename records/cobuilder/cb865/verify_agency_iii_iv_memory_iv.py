#!/usr/bin/env python3
"""CB-865: recompute ChatGPT ΩAGENCY III (dc567b0e), ΩAGENCY IV (5da7f4b4) and ΩMEMORY IV (6b7981ae).
A1 local matching rule on paths n = 2 to 5 (edge (i, i+1) priority n - i, kick +h to node i, -h to node i + 1, h = (b_i - b_(i+1))^4):
   eligible iff exactly one endpoint primitive and that endpoint has b a unit mod 3; selected iff eligible and of higher priority than every
   adjacent eligible edge. All nonzero joint states mod 3 (80, 728, 6560, 59048) complete within 2(n - p0) steps; maxima 2, 4, 5, 6.
A2 the anonymous star with three identical primitive leaves and center 0: under an equivariant rule (all or none selected) the center is never
   primitive (mod 3).
B1 the two-node rule map mod 3 has 69 images of 81 states; the collision (X, Y) = ((0, 0), (1, 1)) and ((1, 0), (0, 1)) -> ((0, 1), (1, 1)),
   also at m = 9, 27.
B2 a permutation cannot raise the primitive count somewhere while never lowering it (checked on random permutations as a sanity test of the
   counting identity); B3 the one-bit embedding (x, b) -> (G_(b xor E(x))(x), b xor E(x)) is a bijection (two nodes, m = 3, 9).
C1 controlled translation memory: M' = A(M + 3^j c r) with M = B_r z: B_(Ar)^-1 M' = z + 3^j c e1, and residues mod 3^j follow the native
   law (all a, b, c at k = 1 to 5, j = k - 1: 27, 243, 2187, 19683, 177147 cases)."""
import itertools, sys, random
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
prim = lambda x: x[0] % 3 != 0 or x[1] % 3 != 0
def rule_step(st, m):
    n = len(st); E = [(i, i + 1, n - i) for i in range(n - 1)]
    def elig(e):
        i, j, _ = e; pi, pj = prim(st[i]), prim(st[j])
        if pi == pj: return False
        p = i if pi else j
        return st[p][1] % 3 != 0
    el = [e for e in E if elig(e)]
    sel = [e for e in el if all(e[2] > f[2] for f in el if f is not e and (set(f[:2]) & set(e[:2])))]
    kick = [0] * n
    for i, j, _ in sel:
        h = (st[i][1] - st[j][1]) ** 4; kick[i] += h; kick[j] -= h
    return [(x[1] % m, (x[0] + x[1] + kick[q]) % m) for q, x in enumerate(st)]
ok1 = True; counts = []; maxima = []
for n in (2, 3, 4, 5):
    W = list(itertools.product(range(3), repeat=2)); cnt = mx = 0
    for st0 in itertools.product(W, repeat=n):
        if not any(prim(x) for x in st0): continue
        cnt += 1; st = list(st0); p0 = sum(prim(x) for x in st); t = 0
        while not all(prim(x) for x in st):
            st = rule_step(st, 3); t += 1
            if t > 2 * (n - p0): ok1 = False; break
        mx = max(mx, t)
    counts.append(cnt); maxima.append(mx)
check('A1 local rule completes within 2(n - p0) on paths n = 2 to 5; cases 80, 728, 6560, 59048; maxima 2, 4, 5, 6', ok1 and counts == [80, 728, 6560, 59048] and maxima == [2, 4, 5, 6], (counts, maxima))
ok2 = True
for x in [w for w in itertools.product(range(3), repeat=2) if prim(w)]:
    for allsel in (True, False):
        st = [(0, 0), x, x, x]
        for t in range(48):
            kick = [0] * 4
            if allsel:
                for l in (1, 2, 3): h = (st[0][1] - st[l][1]) ** 4; kick[0] += h; kick[l] -= h
            st = [(y[1] % 3, (y[0] + y[1] + kick[q]) % 3) for q, y in enumerate(st)]; ok2 &= not prim(st[0])
check('A2 anonymous three-leaf star: the center is never primitive under all-or-none selection (mod 3)', ok2)
ok3 = True
for m in (3, 9, 27):
    W = list(itertools.product(range(m), repeat=2))
    if m == 3:
        imgs = {tuple(rule_step([X, Y], m)) for X in W for Y in W}; ok3 &= len(imgs) == 69
    ok3 &= rule_step([(0, 0), (1, 1)], m) == rule_step([(1, 0), (0, 1)], m) == [(0, 1), (1, 1)]
check('B1 the two-node rule map has 69 images of 81 states mod 3; the stated collision at m = 3, 9, 27', ok3)
rng = random.Random(5); ok4 = True
for _ in range(200):
    N = 30; perm = list(range(N)); rng.shuffle(perm); P = [rng.randrange(4) for _ in range(N)]
    ok4 &= sum(P[perm[x]] - P[x] for x in range(N)) == 0
check('B2 the counting identity sum (P(Fx) - P(x)) = 0 for permutations (so no strict monotone increase anywhere)', ok4)
ok5 = True
for m in (3, 9):
    W = list(itertools.product(range(m), repeat=2))
    def E(st): return int(any(True for _ in [0] if (prim(st[0]) != prim(st[1])) and ((st[0] if prim(st[0]) else st[1])[1] % 3 != 0)))
    def G(st, bit):
        X, Y = st
        if bit:
            h = (X[1] - Y[1]) ** 4; return ((X[1], (X[0] + X[1] + h) % m), (Y[1], (Y[0] + Y[1] - h) % m))
        return ((X[1], (X[0] + X[1]) % m), (Y[1], (Y[0] + Y[1]) % m))
    imgs = set()
    for X in W:
        for Y in W:
            for b in (0, 1):
                nb = b ^ E((X, Y)); imgs.add((G((X, Y), nb), nb))
    ok5 &= len(imgs) == 2 * len(W) ** 2
check('B3 the one-bit embedding is a bijection (two nodes, m = 3, 9)', ok5)
ok6 = True; cnts = []
for k in range(1, 6):
    m = 3 ** k; j = k - 1; r = (0, 1); Ar = (1, 1)
    def Bmul(rr, z): Arr = (rr[1], (rr[0] + rr[1]) % m); return ((z[0] * rr[0] + z[1] * Arr[0]) % m, (z[0] * rr[1] + z[1] * Arr[1]) % m)
    def Binv(rr, M):
        Arr = (rr[1], (rr[0] + rr[1]) % m); det = (rr[0] * Arr[1] - Arr[0] * rr[1]) % m; di = pow(det, -1, m)
        return (((Arr[1] * M[0] - Arr[0] * M[1]) * di) % m, ((-rr[1] * M[0] + rr[0] * M[1]) * di) % m)
    cnt = 0
    for a, b in itertools.product(range(m), repeat=2):
        for c in range(3):
            M = Bmul(r, (a, b)); W2 = ((M[0] + 3 ** j * c * r[0]) % m, (M[1] + 3 ** j * c * r[1]) % m); Mp = (W2[1], (W2[0] + W2[1]) % m)
            ok6 &= Binv(Ar, Mp) == ((a + 3 ** j * c) % m, b)
            nat = (M[1], (M[0] + M[1]) % m); ok6 &= all((Mp[i] - nat[i]) % 3 ** j == 0 for i in range(2)); cnt += 1
    cnts.append(cnt)
check('C1 controlled translation memory: exact write and read in the co-moving frame; residues mod 3^j native (k = 1 to 5)', ok6 and cnts == [27, 243, 2187, 19683, 177147], cnts)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
