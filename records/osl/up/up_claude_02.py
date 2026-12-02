"""ΩUP-C02 (Claude): the native law is a 3-adic flow. Exact rational arithmetic reduced mod 3^K.

In GL2(Z_3), A = [[0,1],[1,1]] factors uniquely as A = W exp(X/8), where W has order 8, W commutes with A, and
X = log(A^8) lies in 3 sl2(Z_3). So A^8 is the time-1 map of the linear 3-adic vector field s -> Xs on Z_3^2, and the
tower's period 8*3^(k-1) splits as 8 (the torsion W) times 3^(k-1) (the flow: exp(3^(k-1) X) = I mod 3^k).
This gives route (c) of UP-C01 a native foothold: the dynamics has an infinitesimal generator, 3-adically."""
from fractions import Fraction as Fr
K = 12; Q = 3 ** K
out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'PASS' if ok else 'FAIL', ev))
def mm(X, Y): return [[sum(X[i][t] * Y[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
def madd(X, Y, c=1): return [[X[i][j] + c * Y[i][j] for j in range(2)] for i in range(2)]
I = [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]; A = [[Fr(0), Fr(1)], [Fr(1), Fr(1)]]
def mpow(M, n):
    R = I
    for _ in range(n): R = mm(R, M)
    return R
def v3(x):
    x = Fr(x)
    if x == 0: return 10 ** 9
    n, d, e = x.numerator, x.denominator, 0
    while n % 3 == 0: n //= 3; e += 1
    while d % 3 == 0: d //= 3; e -= 1
    return e
def red(x):  # a rational with 3-free denominator, reduced mod 3^K
    x = Fr(x); assert v3(x) >= 0; return x.numerator * pow(x.denominator, -1, Q) % Q
def redM(M): return [[red(c) for c in r] for r in M]
A8 = mpow(A, 8); N = madd(A8, I, -1)                     # A^8 - I, divisible by 3
# log(I + N) = sum (-1)^(n+1) N^n / n; term valuation >= n - v3(n), so n <= 40 suffices for K = 12
X = [[Fr(0)] * 2 for _ in range(2)]; P = I
for n in range(1, 41):
    P = mm(P, N); X = madd(X, P, Fr((-1) ** (n + 1), n))
# exp(X) = sum X^n / n!; valuation of X^n/n! >= n - v3(n!) >= n/2, so n <= 40 suffices
def mexp(Y, terms=60):
    E = I; P = I
    for n in range(1, terms):
        P = mm(P, Y); P = [[c / n for c in r] for r in P]; E = madd(E, P)
    return E
rep('C02.1', 'X = log(A^8) converges 3-adically, lies in 3 M2(Z_3), has trace 0, and exp(X) = A^8 mod 3^12',
    all(v3(c) >= 1 for r in X for c in r) and red(X[0][0] + X[1][1]) == 0 and redM(mexp(X)) == redM(A8),
    'X mod 3^12 = %s; X = 3C_1 mod 9 with C_1 = (A^8 - I)/3 = [[4,7],[7,11]]' % redM(X))
C1 = [[Fr(4), Fr(7)], [Fr(7), Fr(11)]]
rep('C02.2', 'X = 3 C_1 mod 9, so X/3 = [[1,1],[1,2]] = A^2 mod 3 (UP-20)', all((red(X[i][j]) - 3 * int(C1[i][j])) % 9 == 0 for i in range(2) for j in range(2)) and [[red(X[i][j]) // 3 % 3 for j in range(2)] for i in range(2)] == [[1, 1], [1, 2]], '')
# torsion part W = lim A^(9^m) mod 3^K (9^m = 1 mod 8 and 9^m -> 0 3-adically)
def mpow_mod(M, n):
    R = [[1, 0], [0, 1]]; B = [[int(c) % Q for c in r] for r in M]
    while n:
        if n & 1: R = [[sum(R[i][t] * B[t][j] for t in range(2)) % Q for j in range(2)] for i in range(2)]
        B = [[sum(B[i][t] * B[t][j] for t in range(2)) % Q for j in range(2)] for i in range(2)]; n >>= 1
    return R
W = mpow_mod(A, 9 ** K)
Wi = mpow_mod(W, 7)
A1 = [[sum(Wi[i][t] * int(A[t][j]) for t in range(2)) % Q for j in range(2)] for i in range(2)]       # W^-1 A
X8 = [[Fr(red(c)) / 8 for c in r] for r in X]                                                         # X/8, 8 is a 3-adic unit
E8 = redM(mexp(X8))
WA = [[sum(W[i][t] * int(A[t][j]) for t in range(2)) % Q for j in range(2)] for i in range(2)]
AW = [[sum(int(A[i][t]) * W[t][j] for t in range(2)) % Q for j in range(2)] for i in range(2)]
rep('C02.3', 'A = W exp(X/8) mod 3^12 with W of exact order 8 commuting with A', mpow_mod(W, 8) == [[1, 0], [0, 1]] and mpow_mod(W, 4) != [[1, 0], [0, 1]] and WA == AW and A1 == E8,
    'W mod 3^12 = %s; W = A mod 3 (so W carries the order-8 cycle of W_1)' % W)
# periods: exp(3^(k-1) X) = I mod 3^k and not mod 3^(k+1), k = 1..10
okp = True
for k in range(1, 11):
    Ek = mpow_mod(A, 8 * 3 ** (k - 1))
    okp &= all((Ek[i][j] - (i == j)) % 3 ** k == 0 for i in range(2) for j in range(2)) and not all((Ek[i][j] - (i == j)) % 3 ** (k + 1) == 0 for i in range(2) for j in range(2))
rep('C02.4', 'the period 8*3^(k-1) = 8 (torsion W) x 3^(k-1) (flow): A^(8*3^(k-1)) = exp(3^(k-1) X) = I mod 3^k exactly, k = 1..10', okp, 'the flow time 3^(k-1) is the 3-adic smallness of X: v3(X) = 1')
Xr = redM(X); lam = Xr[0][1] * pow(2, -1, Q) % Q
twoAmI = [[-1, 2], [2, 1]]
rep('C02.5', 'X = lam (2A - I) with v3(lam) = 1: the 3-adic twin of MF-94, log A^2 = (2 ln phi/sqrt5)(2A - I)', all((lam * twoAmI[i][j] - Xr[i][j]) % Q == 0 for i in range(2) for j in range(2)) and lam % 3 == 0 and lam % 9 != 0,
    'lam mod 3^12 = %d; X commutes with A and has trace 0, so it is a multiple of 2A - I' % lam)
for r in out: print(' | '.join(r))
print('UP-C02:', sum(r[2] == 'PASS' for r in out), 'of', len(out), 'PASS')
