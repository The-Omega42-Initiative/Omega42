"""invariants.py -- algebraic invariants of (p, beta) for the symplectic Henon family (no orbit data).
N = ord(A mod p) (multiplicative order of the matrix), w = v_p(A^N - I) (min entry valuation; inf if A^N = I),
type: generic (p !| (beta-2)(beta+2)), parabolic (beta = 2 mod p), ramified (beta = -2 mod p).
Also v(beta+1), v(beta-2), v(beta+2), v(2beta+1)."""
def v(n, p):
    if n == 0: return float('inf')
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
def matmul(X, Y, m):
    return [[(X[0][0]*Y[0][0] + X[0][1]*Y[1][0]) % m, (X[0][0]*Y[0][1] + X[0][1]*Y[1][1]) % m],
            [(X[1][0]*Y[0][0] + X[1][1]*Y[1][0]) % m, (X[1][0]*Y[0][1] + X[1][1]*Y[1][1]) % m]]
def matpow_exact(beta, n):
    R = [[1, 0], [0, 1]]; A = [[0, 1], [-1, beta]]
    for _ in range(n):
        R = [[R[0][0]*A[0][0] + R[0][1]*A[1][0], R[0][0]*A[0][1] + R[0][1]*A[1][1]],
             [R[1][0]*A[0][0] + R[1][1]*A[1][0], R[1][0]*A[0][1] + R[1][1]*A[1][1]]]
    return R
def inv(p, beta):
    b = beta % p
    typ = 'parabolic' if (beta - 2) % p == 0 else ('ramified' if (beta + 2) % p == 0 else 'generic')
    I = [[1, 0], [0, 1]]; A = [[0, 1], [-1, beta % p]]; M = A; N = 1
    while M != I: M = matmul(M, A, p); N += 1
    AN = matpow_exact(beta, N)
    w = min(v(AN[0][0] - 1, p), v(AN[0][1], p), v(AN[1][0], p), v(AN[1][1] - 1, p))
    return dict(p=p, beta=beta, type=typ, N=N, w=w, vb1=v(beta + 1, p), vbm2=v(beta - 2, p), vbp2=v(beta + 2, p),
                v2b1=v(2*beta + 1, p))
if __name__ == '__main__':
    import json
    for cs in json.load(open('cases.json')):
        d = inv(cs['p'], cs['beta']); d['j'] = cs['j']; d['id'] = cs['id']; d['K'] = cs['K']
        print(d)
