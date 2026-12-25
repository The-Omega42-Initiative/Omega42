"""CB-878: recompute ChatGPT ΩVACUUM III (8700a999) and extend it.
World i has state x_i = (a_i, b_i); step x_i' = A x_i + e2 h_i, h_i = sum over edges (i, j) of eps (b_i - b_j)^r
(third law: sum h_i = 0).
X1 (D) real place, n = 3, 4 worlds on random graphs: the mean m evolves by A exactly and the centered states
   z_i = x_i - m evolve autonomously (r = 4).
X2 (D) mod 3^k with 3 | n (n = 3, k = 2, 3) centering is not available, but the differences d_i = x_i - x_n
   evolve autonomously: d_i' = A d_i + e2 (h_i - h_n), all states mod 9 for one graph, sampled mod 27.
X3 (D) co-moving coordinates w = A^(-t) x obey w' = w + A^(-t-1) e2 h_t (checked numerically).
X4 (D) symmetric G with A^T G A = G: only G = 0. The native form Q = b^2 - ab - a^2 is anti-invariant,
   Q(Ax) = -Q(x), so Q^2 is a continuous invariant that is nonnegative but vanishes on the eigenlines:
   consistent with ChatGPT's statement that no positive definite continuous invariant exists.
X5 (D) the co-moving metric G_t = A^(-t)^T A^(-t) has condition number phi^(4t) (t = 1..10).
X6 (D, contrast) at the 3-adic place A^P = I mod 3^k (P = 8 3^(k-1)), so every common motion is periodic and a
   full periodic state with nonzero mean exists; the obstruction m = 0 is a real-place fact.
"""
import itertools, random
import numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
A = np.array([[0.0, 1.0], [1.0, 1.0]])
def step_real(X, edges, e=0.3, r=4):
    n = len(X); h = np.zeros(n)
    for i, j in edges:
        f = e * (X[i][1] - X[j][1]) ** r; h[i] += f; h[j] -= f
    return np.array([A @ X[i] + np.array([0.0, h[i]]) for i in range(n)])
rng = np.random.default_rng(878); ok = True
for n in (3, 4):
    for _ in range(5):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.7] or [(0, 1)]
        X = rng.normal(scale=0.2, size=(n, 2))
        for t in range(3):
            m = X.mean(axis=0); Z = X - m
            Xn = step_real(X, edges); Zn = step_real(Z, edges)
            ok &= np.allclose(Xn.mean(axis=0), A @ m, rtol=1e-9, atol=1e-12) and np.allclose(Xn - Xn.mean(axis=0), Zn, rtol=1e-9, atol=1e-12)
            X = Xn
check('X1 mean evolves by A; centered states evolve autonomously (n = 3, 4)', ok)
def step_mod(X, edges, m, e=1, r=4):
    n = len(X); h = [0] * n
    for i, j in edges:
        f = e * pow((X[i][1] - X[j][1]) % m, r, m); h[i] += f; h[j] -= f
    return [(X[i][1] % m, (X[i][0] + X[i][1] + h[i]) % m) for i in range(n)]
ok = True
edges = [(0, 1), (1, 2), (0, 2)]
for k in (2, 3):
    m = 3 ** k; R = random.Random(878)
    sample = itertools.product(range(m), repeat=6) if k == 2 else (tuple(R.randrange(m) for _ in range(6)) for _ in range(200000))
    seen = {}
    for s in sample:
        X = [(s[0], s[1]), (s[2], s[3]), (s[4], s[5])]
        D = tuple((X[i][0] - X[2][0]) % m for i in range(2)) + tuple((X[i][1] - X[2][1]) % m for i in range(2))
        Y = step_mod(X, edges, m)
        Dn = tuple((Y[i][0] - Y[2][0]) % m for i in range(2)) + tuple((Y[i][1] - Y[2][1]) % m for i in range(2))
        if D in seen: ok &= seen[D] == Dn
        else: seen[D] = Dn
check('X2 differences d_i = x_i - x_n evolve autonomously mod 9 (all states) and mod 27 (sample), n = 3', ok)
ok = True; edges = [(0, 1), (1, 2)]; X = rng.normal(scale=0.3, size=(3, 2)); Ainv = np.linalg.inv(A)
for t in range(5):
    W = np.array([np.linalg.matrix_power(Ainv, t) @ x for x in X]); Xn = step_real(X, edges)
    h = Xn - np.array([A @ x for x in X])
    Wn = np.array([np.linalg.matrix_power(Ainv, t + 1) @ x for x in Xn])
    ok &= np.allclose(Wn, W + np.array([np.linalg.matrix_power(Ainv, t + 1) @ hh for hh in h])); X = Xn
check('X3 co-moving w = A^(-t) x: w\' = w + A^(-t-1) e2 h', ok)
a, b, c, p, q = sp.symbols('a b c p q')
G = sp.Matrix([[a, b], [b, c]]); As = sp.Matrix([[0, 1], [1, 1]])
sol = sp.solve(list(As.T * G * As - G), [a, b, c], dict=True)
Qf = lambda x0, x1: x1 ** 2 - x0 * x1 - x0 ** 2
anti = sp.expand(Qf(q, p + q) + Qf(p, q)) == 0
phi = (1 + 5 ** .5) / 2; v_exp = np.array([1.0, phi])
ok = sol == [{a: 0, b: 0, c: 0}] and anti and abs(Qf(*v_exp)) < 1e-12
check('X4 no nonzero invariant quadratic form; Q anti-invariant, Q^2 invariant and zero on the eigenlines', ok, str(sol))
ok = True
for t in range(1, 11):
    M = np.linalg.matrix_power(Ainv, t); Gt = M.T @ M; ev = np.linalg.eigvalsh(Gt)
    ok &= abs(ev.max() / ev.min() / phi ** (4 * t) - 1) < 1e-6
check('X5 condition number of the co-moving metric is phi^(4t)', ok)
ok = True
for k in range(1, 6):
    m = 3 ** k; P = 8 * 3 ** (k - 1); M = [[1, 0], [0, 1]]
    def mm(X, Y): return [[(X[i][0] * Y[0][j] + X[i][1] * Y[1][j]) % m for j in range(2)] for i in range(2)]
    E = [[1, 0], [0, 1]]; B = [[0, 1], [1, 1]]; e_ = P
    while e_:
        if e_ & 1: E = mm(E, B)
        B = mm(B, B); e_ >>= 1
    ok &= E == [[1, 0], [0, 1]]
check('X6 A^P = I mod 3^k (k = 1..5): every common motion is periodic at the 3-adic place', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
