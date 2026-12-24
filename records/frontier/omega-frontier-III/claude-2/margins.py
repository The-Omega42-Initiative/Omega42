"""margins.py -- evidence for the missing all-depth lemma (integral convergent normalization):
for (p, beta, j), the minimum over 2 <= n <= DEG of j (n - 1) + nu_step(n) (steps integral iff >= 1), the resonant
margin min_n j (n - 1) + kappa(n) - w0 needed by the level-set lemma (> 0), and W1 W2 = 1 through degree 9."""
import sys, normal9, twist
from twist import K
from predict3 import criterion3
DEG = int(sys.argv[1]) if len(sys.argv) > 1 else 17
def w0(p, beta):
    def mm(A, B, q): return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % q for j in range(2)] for i in range(2)]
    q = p ** 8; L = [[0, 1], [1, beta % q]]; P = [[1, 0], [0, 1]]
    for n in range(1, 2 * p * p + 5):
        P = mm(P, L, q)
        if all((P[i][jj] - (i == jj)) % p == 0 for i in range(2) for jj in range(2)):
            return min(next(t for t in range(8) if x % p ** (t + 1)) if x else 8 for x in [(P[i][jj] - (i == jj)) % q for i in range(2) for jj in range(2)])
import os
cases = [(1, [3, 7, 11, 13, 17, 19]), (2, [7, 3]), (4, [3]), (12, [7]), (5, [3])] if not os.environ.get('CONTRAST') else [(12, [7]), (5, [3]), (37, [7])]
for beta, ps in cases:
    f, gens, lam, mu = normal9.run(beta, DEG)
    W1 = {n: f[0].get(((n + 1) // 2, (n - 1) // 2), K(0)) / lam for n in (5, 9, 13, 17) if n <= DEG}
    W2 = {n: f[1].get(((n - 1) // 2, (n + 1) // 2), K(0)) / mu for n in (5, 9, 13, 17) if n <= DEG}
    s9 = (W1[9] + W2[9] + W1[5] * W2[5]) if 9 in W1 else None
    print('beta=%d (DEG %d): W1 W2 = 1 at degree 5: %s, at degree 9: %s' % (beta, DEG, (W1[5] + W2[5]).iszero(), s9.iszero() if s9 is not None else '-'))
    for p in ps:
        D = (beta * beta + 4) % p
        if D == 0: print('   p=%d ramified: skipped' % p); continue
        nu = {n: min((twist.vK(c, p, beta) for comp in gens[n] for c in comp.values()), default=99) for n in gens}
        kap = {n: min((twist.vK(c, p, beta) for i in range(2) for m, c in f[i].items() if sum(m) == n), default=99) for n in range(2, DEG + 1)}
        for j in (1, 2):
            step = min((j * (n - 1) + nu[n], n) for n in nu)
            res = min((j * (n - 1) + kap[n], n) for n in kap if kap[n] != 99)
            print('   p=%-2d j=%d criterion C (d, w) = %s: min step margin %s at n=%d (need >= 1); resonant margin min j(n-1)+kappa = %s at n=%d vs w0 = %s'
                  % (p, j, criterion3(p, beta), step[0], step[1], res[0], res[1], w0(p, beta)), flush=True)
