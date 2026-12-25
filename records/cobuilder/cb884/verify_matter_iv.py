"""CB-884: recompute ChatGPT ΩMATTER IV (9a0bde3e).
K1 (D1) co-moving q_i(t) = A^(-t) x_i(t) obeys q_i(t+1) - q_i(t) = sum_e B_ie A^(-t-1) e2 J_e(t), J_e = w_e (b_src - b_tgt)^4
   (exact rationals, random graphs, 4 steps); summed over a region only boundary edges remain.
K2 (D1) the total sum_i q_i is conserved exactly.
K3 (D2) no nonzero time-independent linear charge L = sum_i l_i . x_i: states with all b equal feel no kick, so each
   x_i runs A and l_i must satisfy l_i (A - I) = 0; det(A - I) = -1, a unit at both places, so l_i = 0.
K4 (D3) ChatGPT's square X, Z1, Y, Z2 with X -> Zj -> Y, weights 4, b = a = (-1/2, 0, 1/2, 0): fluxes 1/4, h = -b,
   at rest exactly and mod 3^k (k = 1..8); the cyclic orientation with the same weights is not at rest. This is the
   diamond of CB-884 S1, found independently.
"""
import random
from fractions import Fraction as Fr
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def Amul(M, x): return (M[0][0] * x[0] + M[0][1] * x[1], M[1][0] * x[0] + M[1][1] * x[1])
def Apow(t):
    M = [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]; B = [[Fr(0), Fr(1)], [Fr(1), Fr(1)]] if t >= 0 else [[Fr(-1), Fr(1)], [Fr(1), Fr(0)]]
    for _ in range(abs(t)): M = [[sum(M[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return M
R = random.Random(884); ok1 = ok2 = True
for trial in range(5):
    n = 5; E = [(i, j, R.choice([1, 2, 4])) for i in range(n) for j in range(n) if i < j and R.random() < 0.6] or [(0, 1, 1)]
    X = [(Fr(R.randint(-2, 2), 7), Fr(R.randint(-2, 2), 7)) for _ in range(n)]
    region = [0, 1, 2]
    for t in range(4):
        J = [w * (X[i][1] - X[j][1]) ** 4 for i, j, w in E]
        h = [Fr(0)] * n
        for (i, j, w), Je in zip(E, J): h[i] += Je; h[j] -= Je
        Xn = [(X[i][1], X[i][0] + X[i][1] + h[i]) for i in range(n)]
        q = [Amul(Apow(-t), X[i]) for i in range(n)]; qn = [Amul(Apow(-t - 1), Xn[i]) for i in range(n)]
        Mi = Apow(-t - 1)
        for i in range(n):
            rhs = (Fr(0), Fr(0))
            for (a, b_, w), Je in zip(E, J):
                Bie = 1 if a == i else (-1 if b_ == i else 0)
                if Bie: v = Amul(Mi, (Fr(0), Je)); rhs = (rhs[0] + Bie * v[0], rhs[1] + Bie * v[1])
            ok1 &= (qn[i][0] - q[i][0], qn[i][1] - q[i][1]) == rhs
        # region: sum of changes equals the flux through boundary edges only
        dreg = [sum(qn[i][c] - q[i][c] for i in region) for c in (0, 1)]
        bnd = [Fr(0), Fr(0)]
        for (a, b_, w), Je in zip(E, J):
            ina, inb = a in region, b_ in region
            if ina != inb:
                v = Amul(Mi, (Fr(0), Je)); s = 1 if ina else -1; bnd = [bnd[0] + s * v[0], bnd[1] + s * v[1]]
        ok1 &= dreg == bnd
        ok2 &= [sum(qn[i][c] for i in range(n)) for c in (0, 1)] == [sum(q[i][c] for i in range(n)) for c in (0, 1)]
        X = Xn
check('K1 local continuity of co-moving q, and region balance by boundary flux (exact)', ok1)
check('K2 total co-moving q conserved (exact)', ok2)
detAI = (0 - 1) * (1 - 1) - 1 * 1
check('K3 det(A - I) = -1 (a unit at both places), so no linear charge survives the uniform-b states', detAI == -1)
sqE = [(0, 1, 4), (1, 2, 4), (0, 3, 4), (3, 2, 4)]   # X=0, Z1=1, Y=2, Z2=3
cyc = [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]
def rest(E, b, mod=None):
    h = [0] * len(b)
    for i, j, w in E:
        f = w * ((b[i] - b[j]) ** 4 if mod is None else pow((b[i] - b[j]) % mod, 4, mod)); h[i] += f; h[j] -= f
    return all(((h[i] + b[i]) if mod is None else (h[i] + b[i]) % mod) == 0 for i in range(len(b)))
b = [Fr(-1, 2), Fr(0), Fr(1, 2), Fr(0)]
ok = rest(sqE, b) and not rest(cyc, b)
for k in range(1, 9):
    m = 3 ** k; hf = pow(2, -1, m); ok &= rest(sqE, [(-hf) % m, 0, hf, 0], m)
check('K4 ChatGPT square at rest (exact, mod 3^k); cyclic orientation not at rest', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
