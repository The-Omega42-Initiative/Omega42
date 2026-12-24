"""native.py -- PenTOME native identification for the beta = 1 systems (Sigma family).
The fixed point (0,0) of Sigma = F_{1,1} has monodromy [[0,1],[1,1]], the Fibonacci matrix. By (P), Sigma restricted to
the ball (pZ)^2 mod p^(k+1) is F_{1,p} mod p^k, and by the c-collapse (observed: v(c) > v(beta) gives the linear census)
this is the linear Fibonacci tower. Checks:
 (i)   census F_{1,p} = census of the linear map [[0,1],[1,1]] mod p^k        (exhaustive, tested range)
 (ii)  longest orbit of the linear tower = Pisano period pi(p^k)             (exhaustive)
 (iii) pi(p^k) = p^(k-1) pi(p) (Wall's relation; no Wall-Sun-Sun prime among 3, 5, 7, 11)
 (iv)  p = 3: the linear tower has (3^k + 1)/2 orbits (registered: OMEGA42 paper Theorem 3.1, the tower census)"""
import subprocess
def census(p, k, beta, c):
    out = subprocess.run(['./census', str(p), str(k), str(beta), str(c)], capture_output=True, text=True).stdout.split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in out[1:] if l.strip())}
def pisano(m):
    a, b, n = 0, 1, 0
    while True:
        a, b, n = b, (a + b) % m, n + 1
        if (a, b) == (0, 1): return n
ok = True
for p, K in ((3, 6), (5, 4), (7, 3), (11, 3)):
    for k in range(1, K + 1):
        lin = census(p, k, 1, 0); fp = census(p, k, 1, p)
        i = lin == fp; ii = max(lin) == pisano(p ** k); iii = pisano(p ** k) == p ** (k - 1) * pisano(p)
        iv = (sum(lin.values()) == (3 ** k + 1) // 2) if p == 3 else None
        ok &= i and ii and iii and (iv is not False)
        print('p=%-2d k=%d  F_{1,p} = linear tower: %s   longest = pi(p^k) = %d: %s   Wall relation: %s%s'
              % (p, k, i, pisano(p ** k), ii, iii, '' if iv is None else '   (3^k+1)/2 orbits: %s' % iv))
print('all native checks pass:', ok)
