"""linearize.py -- exact formal linearization of F_{beta,1}(a,b) = (b, a + beta b + b^2) at the fixed point 0:
the unique h = id + sum_{n>=2} h_n with h o F = L o h, L = [[0,1],[1,beta]], over Q (Fractions).
For c = p^j, h_c(x) = c^-1 h(c x) conjugates F_{beta,c} to L; its degree-n coefficients are p^(j(n-1)) times those
of h. Reports nu(n) = min p-adic valuation of the degree-n coefficients of h."""
import sys
from fractions import Fraction
from functools import lru_cache
def padd(A, B, s=1):
    R = dict(A)
    for m, c in B.items():
        R[m] = R.get(m, 0) + s * c
        if R[m] == 0: del R[m]
    return R
def pmul(A, B, maxdeg):
    R = {}
    for (i, j), c in A.items():
        for (k, l), d in B.items():
            if i + j + k + l <= maxdeg:
                m = (i + k, j + l); R[m] = R.get(m, 0) + c * d
    return {m: c for m, c in R.items() if c}
def ppow_cache(P, maxdeg):
    cache = {0: {(0, 0): 1}}
    def pw(e):
        if e not in cache: cache[e] = pmul(pw(e - 1), P, maxdeg)
        return cache[e]
    return pw
def solve(M, rhs):
    n = len(M); A = [row[:] + [r] for row, r in zip(M, rhs)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        inv = 1 / Fraction(A[col][col])
        A[col] = [x * inv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]; A[r] = [x - f * y for x, y in zip(A[r], A[col])]
    return [A[r][n] for r in range(n)]
def linearize(beta, N):
    X = {(0, 1): 1}; Y = {(1, 0): 1, (0, 1): beta, (0, 2): 1}          # F components
    LX = {(0, 1): 1}; LY = {(1, 0): 1, (0, 1): beta}                    # L components
    Fx, Fy = ppow_cache(X, N), ppow_cache(Y, N); Lx, Ly = ppow_cache(LX, N), ppow_cache(LY, N)
    h = [{(1, 0): 1}, {(0, 1): 1}]                                     # h_1 = id (degree <= N kept)
    hs = {}
    for n in range(2, N + 1):
        # [h_{<n} o F]_n
        rhs = [{}, {}]
        for comp in range(2):
            for (u, w), c in h[comp].items():
                term = pmul(Fx(u), Fy(w), N)
                for m, d in term.items():
                    if sum(m) == n: rhs[comp][m] = rhs[comp].get(m, 0) + c * d
        mons = [(u, n - u) for u in range(n + 1)]; idx = {(comp, m): k for k, (comp, m) in enumerate((c, m) for c in range(2) for m in mons)}
        size = len(idx); M = [[Fraction(0)] * size for _ in range(size)]
        for (comp, (u, w)), col in idx.items():
            comp_L = pmul(Lx(u), Ly(w), N)                               # monomial o L
            for m, d in comp_L.items(): M[idx[(comp, m)]][col] += d
            # - L e_comp mono: L (v0, v1) = (v1, v0 + beta v1)
            if comp == 0: M[idx[(1, (u, w))]][col] -= 1
            else: M[idx[(0, (u, w))]][col] -= 1; M[idx[(1, (u, w))]][col] -= beta
        b = [Fraction(0)] * size
        for comp in range(2):
            for m, c in rhs[comp].items(): b[idx[(comp, m)]] -= c
        try:
            x = solve(M, b)
        except StopIteration:
            print('degree %d: the homological operator T_n is singular over Q (resonance lam^a mu^b = lam_i with lam mu = -1); no formal linearization exists unless the right side lies in its image' % n)
            consistent = False
            break
        hn = [{}, {}]
        for (comp, m), k in idx.items():
            if x[k] != 0: hn[comp][m] = x[k]
        hs[n] = hn
        h = [padd(h[0], hn[0]), padd(h[1], hn[1])]
    return hs
def vp(q, p):
    q = Fraction(q)
    if q == 0: return 10 ** 6
    n, d, v = q.numerator, q.denominator, 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v
if __name__ == '__main__':
    beta, N = int(sys.argv[1]), int(sys.argv[2]); ps = [int(x) for x in sys.argv[3:]] or [3, 5, 7]
    hs = linearize(beta, N)
    print('beta=%d: degrees solved: %s' % (beta, sorted(hs)))
    # check: h o F = L o h up to degree N
    for p in ps:
        nu = [min(vp(c, p) for comp in hs[n] for c in comp.values()) if any(hs[n]) else None for n in sorted(hs)]
        print('beta=%d p=%d nu(n) for solved degrees %s: %s' % (beta, p, sorted(hs), nu))
