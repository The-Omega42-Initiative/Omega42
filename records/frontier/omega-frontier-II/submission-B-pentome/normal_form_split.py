"""normal_form_D.py -- Birkhoff normal form of Sigma^2 at the 2-cycle point p0 = (0, -1) over Z_7 (p = 7 splits Z[omega]),
to degree 5, modulo P^M (P from argv, default 7); then H_N = N^6 - id and the P-adic valuations of its resonant coefficients.
T_D needs: in comp 1 the coefficients of z1^2 z2 and z2^5, in comp 2 those of z1 z2^2 and z1^5, to be P-adic units."""
from collections import defaultdict
import sys
P, M, D = int(sys.argv[1]) if len(sys.argv) > 1 else 7, 9, 5
Q = P ** M

def add(A, B, s=1):
    R = defaultdict(int)
    for m, c in A.items(): R[m] = (R[m] + c) % Q
    for m, c in B.items(): R[m] = (R[m] + s * c) % Q
    return {m: c for m, c in R.items() if c}
def mul(A, B):
    R = defaultdict(int)
    for (a, b), c in A.items():
        for (e, f), d in B.items():
            if a + b + e + f <= D: R[(a + e, b + f)] = (R[(a + e, b + f)] + c * d) % Q
    return {m: c for m, c in R.items() if c}
def scal(c, A): return {m: c * v % Q for m, v in A.items() if c * v % Q}
def compose(F, G):
    """F o G for maps given as pairs of polynomials (truncated at degree D)"""
    out = []
    for comp in F:
        R = {}
        powers = {}
        for (i, j), c in comp.items():
            term = {(0, 0): 1}
            for _ in range(i): term = mul(term, G[0])
            for _ in range(j): term = mul(term, G[1])
            R = add(R, scal(c, term))
        out.append(R)
    return out
def sigma2_at_p0():
    # Sigma(a, b) = (b, a + b + b^2); expand Sigma^2 around p0 = (0, -1) in w = (s, t)
    X = {(0, 0): 0, (1, 0): 1}; Y = {(0, 0): -1 % Q, (0, 1): 1}
    for _ in range(2):
        X, Y = Y, add(add(X, Y), mul(Y, Y))
    X = add(X, {(0, 0): 0}); Y = add(Y, {(0, 0): 1})       # subtract p0 = (0, -1)
    return [X, Y]
def hensel_root(poly, x0):
    x = x0
    for _ in range(40):
        f = sum(c * x ** i for i, c in enumerate(poly)) % Q
        df = sum(i * c * x ** (i - 1) for i, c in enumerate(poly) if i) % Q
        x = (x - f * pow(df, -1, Q)) % Q
    return x
def v7(n):  # P-adic valuation
    n %= Q
    if n == 0: return M
    v = 0
    while n % P == 0: n //= P; v += 1
    return v

F = sigma2_at_p0()
J = [[F[0].get((1, 0), 0), F[0].get((0, 1), 0)], [F[1].get((1, 0), 0), F[1].get((0, 1), 0)]]
assert F[0].get((0, 0), 0) == 0 and F[1].get((0, 0), 0) == 0
# eigenvalues of J: x^2 - x + 1 (trace 1, det 1)
mus = sorted({hensel_root([1, -1, 1], r) for r in range(P) if (r * r - r + 1) % P == 0})
mu, mub = mus
assert (mu * mub) % Q == 1
def eigvec(l):   # (J - l I) v = 0: v = (J01, l - J00)
    return ((J[0][1]) % Q, (l - J[0][0]) % Q)
v1, v2 = eigvec(mu), eigvec(mub)
det = (v1[0] * v2[1] - v2[0] * v1[1]) % Q
assert det % P, 'eigenbasis not unimodular'
Pm = [[v1[0], v2[0]], [v1[1], v2[1]]]
inv = pow(det, -1, Q); Pinv = [[v2[1] * inv % Q, -v2[0] * inv % Q], [-v1[1] * inv % Q, v1[0] * inv % Q]]
lin = lambda Mx: [{(1, 0): Mx[0][0] % Q, (0, 1): Mx[0][1] % Q}, {(1, 0): Mx[1][0] % Q, (0, 1): Mx[1][1] % Q}]
f = compose(lin(Pinv), compose(F, lin(Pm)))                    # z -> P^-1 F(P z)
lam = (mu, mub)
for i in range(2):
    for m in list(f[i]):
        if sum(m) == 1 and not (m == ((1, 0) if i == 0 else (0, 1))):
            assert f[i][m] % Q == 0
def resonant(i, m):
    r = (m[0] - m[1]) % 6
    return r == (1 if i == 0 else 5)
for d in range(2, D + 1):
    h = [{}, {}]
    for i in range(2):
        for m, c in f[i].items():
            if sum(m) == d and not resonant(i, m):
                den = (pow(mu, m[0], Q) * pow(mub, m[1], Q) - lam[i]) % Q
                assert den % P, 'small divisor'
                h[i][m] = c * pow(den, -1, Q) % Q
    phi = [add({(1, 0): 1}, h[0]), add({(0, 1): 1}, h[1])]
    psi = [{(1, 0): 1}, {(0, 1): 1}]                                 # inverse by iteration psi = id - h(psi)
    for _ in range(D + 1):
        hp = compose(h, psi)
        psi = [add({(1, 0): 1}, hp[0], -1), add({(0, 1): 1}, hp[1], -1)]
    f = compose(psi, compose(f, phi))
    bad = [(i, m) for i in range(2) for m, c in f[i].items() if sum(m) == d and not resonant(i, m) and c % Q]
    assert not bad, bad
N = f
G = [{(1, 0): 1}, {(0, 1): 1}]
for _ in range(6): G = compose(N, G)
HN = [add(G[0], {(1, 0): 1}, -1), add(G[1], {(0, 1): 1}, -1)]
print('normal form of Sigma^2 at p0 over Z_%d to degree 5 (mod %d^%d): all non-resonant terms removed' % (P, P, M))
for i in range(2):
    terms = {m: (c, v7(c)) for m, c in sorted(HN[i].items())}
    print('H_N component %d: (monomial: %d-adic valuation)' % (i + 1, P), {m: vc[1] for m, vc in terms.items()})
need = [(0, (2, 1)), (0, (0, 5)), (1, (1, 2)), (1, (5, 0))]
units = all(v7(HN[i].get(m, 0)) == 0 for i, m in need)
print('coefficients z1^2 z2, z2^5 (comp 1) and z1 z2^2, z1^5 (comp 2) are P-adic units (P = %d):' % P, units,
      [v7(HN[i].get(m, 0)) for i, m in need])
lowdeg = all(sum(m) >= 3 for i in range(2) for m in HN[i])
print('H_N has no terms of degree <= 2:', lowdeg)
