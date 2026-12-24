"""invariants.py -- arithmetic invariants of L = [[0,1],[1,beta]] for every case with e0 >= 2 or v(a) <= -2 tested so far,
next to the observed outcome for j = 1: N = ord(L mod p), splitting of D = beta^2 + 4, e0, the valuation
w = v(L^N - I) (the depth at which the linear order first gains a factor p), and v(a)."""
from search import census, e0
import twist
def mm(A, B, q): return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % q for j in range(2)] for i in range(2)]
def ordv(p, b, M=10):
    q = p ** M; L = [[0, 1], [1, b % q]]; P = [[1, 0], [0, 1]]
    for n in range(1, 2 * p * p + 5):
        P = mm(P, L, q)
        if all((P[i][j] - (i == j)) % p == 0 for i in range(2) for j in range(2)):
            D = [(P[i][j] - (i == j)) % q for i in range(2) for j in range(2)]
            return n, min(next(t for t in range(M) if x % p ** (t + 1)) if x else M for x in D)
cases = {3: [4, 5, 13, 14, 22, 23], 5: [7, 18, 57, 68], 7: [12, 20, 24, 37, 61, 176, 306], 11: [19, 102], 13: [45, 124]}
K = {3: 5, 5: 4, 7: 3, 11: 3, 13: 3}
for p, bs in cases.items():
    for b in bs:
        D = b * b + 4; split = 'ramified' if D % p == 0 else ('split' if pow(D % p, (p - 1) // 2, p) == 1 else 'inert')
        N, w = ordv(p, b)
        f, lam, mu = twist.normal_form(b); va = twist.vK(f[0].get((3, 2), twist.K(0)) / lam, p, b)
        fd = next((k for k in range(2, K[p] + 1) if census(p, k, b, p) != census(p, k, b, 0)), None)
        print('p=%-2d beta=%-3d %-6s N=ord(L mod p)=%-3d N/(p-1)=%-5s N/(p+1)=%-5s w=v(L^N-I)=%d (o,eps,e0)=%s v(a)=%-3s j=1: %s'
              % (p, b, split, N, round(N / (p - 1), 2), round(N / (p + 1), 2), w, e0(p, b), va, 'DIFFERS at %d' % fd if fd else 'equal'))
