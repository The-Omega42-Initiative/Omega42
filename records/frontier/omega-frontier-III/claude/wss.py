"""wss.py -- (i) for beta = 1 (Fibonacci matrix), primes p < 100000 with L^N = I mod p^2, N = ord(L mod p): Wall-Sun-Sun
primes (none known; recomputed here for p < 10^5); (ii) the implication w >= 2 => L^N = I mod p^2, checked on every case
with w >= 2 found by predict3.criterion3 for p in {3, 5, 7, 11, 13}, beta < p^3."""
from predict3 import criterion3
def mm(A, B, q): return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % q for j in range(2)] for i in range(2)]
def mpow(A, e, q):
    R = [[1, 0], [0, 1]]
    while e:
        if e & 1: R = mm(R, A, q)
        A = mm(A, A, q); e >>= 1
    return R
def ordmod(beta, p):
    L = [[0, 1], [1, beta % p]]; n_max = 2 * (p + 1)
    # the order divides p-1, p+1 times 2 or 2(p+1) / p(p-1)... test divisors of 2(p^2 - 1) and 2p
    cands = set()
    for m in (2 * (p * p - 1), 2 * p * (p - 1), 2 * p * (p + 1)):
        for d in range(1, int(m ** 0.5) + 1):
            if m % d == 0: cands |= {d, m // d}
    return min(d for d in cands if mpow(L, d, p) == [[1, 0], [0, 1]])
def primes(n):
    s = bytearray([1]) * n; s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(3, n) if s[i]]
hits = [p for p in primes(100000) if p != 5 and mpow([[0, 1], [1, 1]], ordmod(1, p), p * p) == [[1, 0], [0, 1]]]
print('Fibonacci matrix: primes p < 100000 (p != 2, 5) with L^N = I mod p^2:', hits or 'none')
bad = 0; n = 0
for p in (3, 5, 7, 11, 13):
    for b in range(1, p ** 3):
        if b % p == 0 or (b * b + 4) % p == 0: continue
        c = criterion3(p, b)
        if c and c[1] >= 2:
            n += 1; N = ordmod(b, p)
            if mpow([[0, 1], [1, b]], N, p * p) != [[1, 0], [0, 1]]: bad += 1
print('cases with w >= 2: %d; of these with L^N != I mod p^2: %d' % (n, bad))
