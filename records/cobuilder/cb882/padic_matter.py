"""CB-882: 3-adic matter, the valuation ladder (R104).
Chain of worlds j = 0..n-1, state (a_j, b_j) in Z/3^k; a_j' = b_j, b_j' = a_j + b_j + h_j with third-law edges
(j, j+1): +e (b_j - b_(j+1))^r on j, -e (b_j - b_(j+1))^r on j+1; even r.
L1 (D) level conservation: the step is an isometry of (Z_3)^(2n) fixing 0, so the least valuation over the chain
   of a state (its level g) is constant in time (checked mod 3^6, 300 steps).
L2 (D) rescaling: for two worlds, F_e(3^g y) = 3^g F_(e 3^((r-1)g))(y) on the relative world. The level-g
   world is the same world with coupling e 3^((r-1)g): a ladder of couplings, ratio 27 per level for r = 4,
   243 for r = 6 (checked mod 3^8).
L3 (D) tail bound: if at t = 0 the support lies in [L, R] with every value of valuation >= g, then for all t the
   site at distance d from [L, R] has valuation >= g r^d. Proof: induction on d; the kick on a site at distance d
   has valuation >= r times that of its inner neighbour. Checked on chains mod 3^6 and 3^9 for 300 steps.
L4 (D, consequence) at depth k the sites with g r^d >= k stay exactly zero forever: compact support of radius
   at most the least d with g r^d >= k, minus one, growing like log_r k under refinement (checked).
L5 (X, contrast) g = 0 (a primitive core) has no such bound: tails reach the chain's ends with valuation 0; and
   over the integers (the real place) the same g = 1 data spread one site per side per step (erosion lemma).
"""
import random
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def v3(x, cap):
    if x % 3 ** cap == 0: return cap
    c = 0
    while x % 3 == 0: x //= 3; c += 1
    return c
def step(a, b, m, e=1, r=4):
    n = len(b); h = [0] * n
    for j in range(n - 1):
        f = e * pow((b[j] - b[j + 1]) % m, r, m); h[j] += f; h[j + 1] -= f
    return list(b), [(a[j] + b[j] + h[j]) % m for j in range(n)]
def init(n, L, R, g, m, rnd):
    a = [0] * n; b = [0] * n
    for j in range(L, R + 1):
        a[j] = (3 ** g * rnd.randrange(1, m)) % m; b[j] = (3 ** g * rnd.randrange(1, m)) % m
    if all(x == 0 for x in a + b): b[L] = 3 ** g % m
    return a, b
rnd = random.Random(882)
ok = True; k = 6; m = 3 ** k
for trial in range(20):
    g = rnd.randrange(0, 3); a, b = init(13, 5, 7, g, m, rnd)
    lv = min(v3(x, k) for x in a + b)
    for t in range(300):
        a, b = step(a, b, m); ok &= min(v3(x, k) for x in a + b) == lv
check('L1 the level (least valuation over the chain) is conserved, mod 3^6, 300 steps', ok)
ok = True; k = 8; m = 3 ** k
for r in (4, 6):
    for g in (1, 2):
        for _ in range(300):
            u, v = rnd.randrange(m), rnd.randrange(m); e = rnd.randrange(1, m)
            X = ((3 ** g * u) % m, (3 ** g * v) % m)
            lhs = (X[1], (X[0] + X[1] + 2 * e * pow(X[1], r, m)) % m)
            e2 = e * 3 ** ((r - 1) * g)
            rhs = (3 ** g * v % m, 3 ** g * ((u + v + 2 * e2 * pow(v, r, m)) % m) % m)
            ok &= lhs == rhs
check('L2 level-g relative world = coupling e 3^((r-1)g) (r = 4, 6; g = 1, 2; mod 3^8)', ok)
ok = True; note = []
for k in (6, 9):
    m = 3 ** k
    for r in (4, 6):
        for g in (1, 2):
            n = 15; L, R = 6, 8; a, b = init(n, L, R, g, m, rnd); worst = 0
            for t in range(300):
                for j in range(n):
                    d = max(L - j, j - R, 0); bound = min(g * r ** d, k)
                    ok &= v3(a[j], k) >= bound and v3(b[j], k) >= bound
                a, b = step(a, b, m, r=r)
            rad = next(d for d in range(20) if g * r ** d >= k) - 1
            note.append('k=%d r=%d g=%d radius<=%d' % (k, r, g, rad))
check('L3 tail bound v >= g r^d at distance d, for all t (k = 6, 9; r = 4, 6; g = 1, 2; 300 steps)', ok)
ok = True
for k in (6, 9):
    m = 3 ** k
    for r in (4, 6):
        for g in (1, 2):
            rad = next(d for d in range(20) if g * r ** d >= k) - 1
            n = 21; L, R = 9, 11; a, b = init(n, L, R, g, m, rnd)
            for t in range(300):
                for j in range(n):
                    if max(L - j, j - R, 0) > rad: ok &= a[j] == 0 and b[j] == 0
                a, b = step(a, b, m, r=r)
check('L4 at depth k the support stays within radius = (least d with g r^d >= k) - 1 of the core', ok, '; '.join(note))
k = 6; m = 3 ** k; a, b = init(15, 6, 8, 0, m, rnd); reach = False
for t in range(60):
    a, b = step(a, b, m)
    if (a[0] % 3 or b[0] % 3) and (a[-1] % 3 or b[-1] % 3): reach = True; break
A = [0] * 21; B = [0] * 21; A[10] = 3; B[10] = 3; sup = []
for t in range(4):
    sup.append([j for j in range(21) if A[j] or B[j]])
    h = [0] * 21
    for j in range(20):
        f = (B[j] - B[j + 1]) ** 4; h[j] += f; h[j + 1] -= f
    A, B = list(B), [A[j] + B[j] + h[j] for j in range(21)]
ok = reach and all(len(sup[t]) == 1 + 2 * t for t in range(1, 4))
check('L5 contrast: a primitive core reaches the ends with valuation 0; over the integers g = 1 data spread one site per side per step', ok, 'integer supports %s' % [(s[0], s[-1]) for s in sup])
print('ALL PASS' if all(res) else 'SOME FAIL')
