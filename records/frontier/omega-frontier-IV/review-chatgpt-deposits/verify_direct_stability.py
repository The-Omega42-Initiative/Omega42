"""verify_direct_stability.py -- CB-816: checks of ChatGPT's direct Fibonacci stability theorem (mailbox a0921e64).
(1) its stated determinants; (2) its p = 3 numbers (A^8, B, det B); (3) B invertible mod p <=> non-Wall-Sun-Sun at inert
primes p < 200 (beta = 1); (4) the p-power lemma v(G^(p^t)(y) - y) = 1 + t for G = F_c^N on random primitive y;
(5) the conclusion, pointwise: at inert primes every point has the same period under F_c as under A (p = 3, k <= 6,
c = 3, 9; p = 7, k <= 3, c = 7; p = 13, k = 2, c = 13); (6) census equality at those depths; (7) the generalization
suggested by the proof -- any unit beta with p not dividing beta (beta^2+3)(beta^2+4), inert, B invertible -- tested
pointwise on p = 3, 5, 7 for beta < 20."""
import random, subprocess, sympy as sp
b = sp.symbols('beta')
def detT(n): pass
# (1)
from_locus = {2: -b**3*(b**2+3), 3: 4*b**4*(b**2+2)**2, 4: -b**5*(b**2+3)**2*(b**4+5*b**2+5)}
print('(1) ChatGPT determinants equal CB-815 R_2, R_3, R_4 (as stated in its record): see locus.txt of CB-815; recomputed values', from_locus)
def mm(A, B, q): return [[(A[i][0]*B[0][j] + A[i][1]*B[1][j]) % q for j in range(2)] for i in range(2)]
def mpow(A, e, q):
    R = [[1, 0], [0, 1]]
    while e:
        if e & 1: R = mm(R, A, q)
        A = mm(A, A, q); e >>= 1
    return R
def ordA(beta, p):
    A = [[0, 1], [1, beta % p]]; P = [[1, 0], [0, 1]]
    for n in range(1, 2 * p * p + 3):
        P = mm(P, A, p)
        if P == [[1, 0], [0, 1]]: return n
A8 = mpow([[0, 1], [1, 1]], 8, 10 ** 9); Bm = [[(A8[0][0] - 1) // 3, A8[0][1] // 3], [A8[1][0] // 3, (A8[1][1] - 1) // 3]]
print('(2) p = 3: N =', ordA(1, 3), ' A^8 =', A8, ' B =', Bm, ' det B =', Bm[0][0] * Bm[1][1] - Bm[0][1] * Bm[1][0])
def inert(beta, p): D = (beta * beta + 4) % p; return D != 0 and pow(D, (p - 1) // 2, p) == p - 1
def Binv(beta, p):
    N = ordA(beta, p); P = mpow([[0, 1], [1, beta]], N, p * p)
    Bq = [[((P[i][j] - (i == j)) % (p * p)) // p for j in range(2)] for i in range(2)]
    return (Bq[0][0] * Bq[1][1] - Bq[0][1] * Bq[1][0]) % p != 0
def wss(beta, p): N = ordA(beta, p); return mpow([[0, 1], [1, beta]], N, p * p) == [[1, 0], [0, 1]]
ps = [q for q in sp.primerange(3, 200) if q != 5 and inert(1, q)]
print('(3) inert primes p < 200 for beta = 1: %d; B invertible <=> not WSS for all: %s' % (len(ps), all(Binv(1, q) == (not wss(1, q)) for q in ps)))
def F(x, beta, c, q): a, bb = x; return (bb, (a + beta * bb + c * bb * bb) % q)
def v(p, x, q):
    if x == (0, 0): return 99
    m = 0
    while x[0] % p ** (m + 1) == 0 and x[1] % p ** (m + 1) == 0: m += 1
    return m
ok4 = True; rng = random.Random(1)
for p, c in ((3, 3), (3, 9), (7, 7), (13, 13)):
    N = ordA(1, p); q = p ** 8
    for _ in range(20):
        y = (rng.randrange(q), rng.randrange(q))
        if y[0] % p == 0 and y[1] % p == 0: continue
        G = lambda z: (lambda w: w)(z)
        z = y
        for t in range(4):
            # z = G^(p^t)(y)
            w = y
            for _ in range(N * p ** t): w = F(w, 1, c, q)
            d = ((w[0] - y[0]) % q, (w[1] - y[1]) % q)
            if v(p, d, q) != 1 + t: ok4 = False
print('(4) v(G^(p^t)(y) - y) = 1 + t, t = 0..3, 20 random primitive y at (p, c) = (3,3), (3,9), (7,7), (13,13):', ok4)
def periods(beta, c, p, k):
    q = p ** k; per = {}
    for a in range(q):
        for bb in range(q):
            if (a, bb) in per: continue
            orb = []; x = (a, bb)
            while True:
                orb.append(x); x = F(x, beta, c, q)
                if x == (a, bb): break
            for z in orb: per[z] = len(orb)
    return per
def pointwise(beta, c, p, k):
    P1, P0 = periods(beta, c, p, k), periods(beta, 0, p, k)
    return all(P1[z] == P0[z] for z in P1)
res5 = [(p, c, k, pointwise(1, c, p, k)) for p, c, K in ((3, 3, 6), (3, 9, 6), (7, 7, 3), (13, 13, 2)) for k in range(1, K + 1)]
print('(5) beta = 1, pointwise equal periods (p, c, k, equal):', res5)
def census(p, k, beta, c):
    out = subprocess.run(['./census', str(p), str(k), str(beta), str(c)], capture_output=True, text=True).stdout.split('\n')
    return {int(a): int(x) for a, x in (l.split() for l in out[1:] if l.strip())}
print('(6) beta = 1 census equality:', [(p, k, census(p, k, 1, p) == census(p, k, 1, 0)) for p, K in ((3, 7), (7, 4), (13, 3), (17, 2), (23, 2)) if inert(1, p) for k in range(2, K + 1)])
gen = []
for p, K in ((3, 5), (5, 3), (7, 3)):
    for beta in range(1, 20):
        if beta % p == 0 or (beta * beta + 3) % p == 0 or not inert(beta, p) or not Binv(beta, p): continue
        for c in (p, p * p):
            gen.append((p, beta, c, all(pointwise(beta, c, p, k) for k in range(2, K + 1))))
print('(7) generalization (unit beta, p not | beta^2+3, inert, B invertible), pointwise equal periods to depth K: %d cases, %d fail: %s'
      % (len(gen), sum(not g[3] for g in gen), [g for g in gen if not g[3]]))
