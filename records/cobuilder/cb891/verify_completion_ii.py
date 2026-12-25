"""CB-891: recompute ChatGPT ΩCOMPLETION II (0a932b6b).
Z1 (D1) for an infeasible residual array (S not in H = im(I - A^L)), replacing r_j by r_j - A^(j+1-L) S makes it feasible,
   for every position j; the repairs at j form a coset of size |H| = 3^(2(k-h)) (k = 2, L = 8, 24; exhaustive over S).
Z2 (D2) the start-state ambiguity is K = ker(I - A^L), |K| = 3^(2h); no single scalar linear reading c . m separates K
   when h > 0 (image size at most 3^h); two consecutive second-coordinate readings b_t, b_(t+1) separate it.
Z3 (D1 census) |im(I - A^L)| for k = 1..4 and L = 5, 8, 16, 24, 72 equals 3^(2(k-h)), h = 0 if 8 does not divide L.
"""
import itertools
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def mm(X, Y, m): return [[(X[i][0] * Y[0][j] + X[i][1] * Y[1][j]) % m for j in range(2)] for i in range(2)]
def mp(X, e, m):
    R = [[1, 0], [0, 1]]
    e %= 10 ** 9
    while e:
        if e & 1: R = mm(R, X, m)
        X = mm(X, X, m); e >>= 1
    return R
def mv(X, v, m): return ((X[0][0] * v[0] + X[0][1] * v[1]) % m, (X[1][0] * v[0] + X[1][1] * v[1]) % m)
A = [[0, 1], [1, 1]]
def v3(n):
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
def hval(k, L): return 0 if L % 8 else min(k, 1 + v3(L // 8))
ok = True
for k, L in ((2, 8), (2, 24)):
    m = 3 ** k; P = 8 * 3 ** (k - 1); AL = mp(A, L, m)
    I_AL = [[(int(i == j) - AL[i][j]) % m for j in range(2)] for i in range(2)]
    pts = list(itertools.product(range(m), repeat=2)); H = {mv(I_AL, x, m) for x in pts}
    h = hval(k, L)
    for S in pts:
        if S in H: continue
        for j in (0, L // 2, L - 1):
            Ainv_pow = mp(A, (j + 1 - L) % P, m); d = mv(Ainv_pow, S, m)
            Snew = tuple((S[i] - mv(mp(A, L - 1 - j, m), d, m)[i]) % m for i in range(2))
            ok &= Snew == (0, 0)
            reps = sum(1 for dr in pts if tuple((S[i] + mv(mp(A, L - 1 - j, m), dr, m)[i]) % m for i in range(2)) in H)
            ok &= reps == 3 ** (2 * (k - h))
check('Z1 one vector edit at any position repairs an infeasible array; repairs at a position number 3^(2(k-h))', ok)
ok = True
for k, L in ((2, 8), (3, 8), (3, 24)):
    m = 3 ** k; AL = mp(A, L, m); pts = list(itertools.product(range(m), repeat=2))
    K = [x for x in pts if mv(AL, x, m) == x]; h = hval(k, L); ok &= len(K) == 3 ** (2 * h)
    best = max(len({(c0 * x[0] + c1 * x[1]) % m for x in K}) for c0 in range(m) for c1 in range(m))
    ok &= best <= 3 ** h
    two = len({(x[1], mv(A, x, m)[1]) for x in K}) == len(K)
    ok &= two
check('Z2 ambiguity K of size 3^(2h); one scalar reading separates at most 3^h; two consecutive b readings separate all', ok)
ok = True; note = []
for k in range(1, 5):
    m = 3 ** k; pts = list(itertools.product(range(m), repeat=2))
    for L in (5, 8, 16, 24, 72):
        AL = mp(A, L, m); I_AL = [[(int(i == j) - AL[i][j]) % m for j in range(2)] for i in range(2)]
        n_im = len({mv(I_AL, x, m) for x in pts}); h = hval(k, L); ok &= n_im == 3 ** (2 * (k - h))
check('Z3 image census of I - A^L (k = 1..4, five L): 20 of 20 match 3^(2(k-h))', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
