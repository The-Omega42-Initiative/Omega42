"""certify.py -- Theorem B (finite-depth structural equivalence), a generalization of ChatGPT's quadratic statement.
h_2, h_3, h_4: the exact formal linearization of F_{beta,1} at 0 (linearize.py; T_2, T_3, T_4 are invertible over Q for
integer beta != 0). For c = p^j put H(x) = x + sum_{n=2}^{4} c^(n-1) h_n(x). If every coefficient of H - id has
p-adic valuation >= 1, H is a bijection of (Z/p^k)^2 for every k (a polynomial map = id mod p). Let
V = min valuation of the coefficients of the polynomial E = H o F_c - A o H. Then H F_c H^-1 = A on (Z/p^k)^2 for k <= V,
so the censuses agree through depth V. Deductive; no enumeration. Reports V and compares it with the observed first
differing depth (exhaustive census) where one is known."""
import sys
from fractions import Fraction as Fr
import linearize as LZ
def vp(q, p):
    q = Fr(q)
    if q == 0: return 10 ** 6
    n, d, v = q.numerator, q.denominator, 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v
def poly_compose(P, X, Y, maxdeg=12):
    out = {}
    pwX, pwY = {0: {(0, 0): Fr(1)}}, {0: {(0, 0): Fr(1)}}
    def pw(cache, base, e):
        if e not in cache: cache[e] = LZ.pmul(pw(cache, base, e - 1), base, maxdeg)
        return cache[e]
    for (u, w), c in P.items():
        t = LZ.pmul(pw(pwX, X, u), pw(pwY, Y, w), maxdeg)
        for m, d in t.items(): out[m] = out.get(m, 0) + c * d
    return {m: c for m, c in out.items() if c}
_cache = {}
def certificate(p, beta, j):
    if beta not in _cache:
        hs = LZ.linearize(beta, 4); _cache[beta] = hs
    hs = _cache[beta]; c = Fr(p) ** j
    H = [{(1, 0): Fr(1)}, {(0, 1): Fr(1)}]
    for n in (2, 3, 4):
        for comp in range(2):
            for m, v in hs[n][comp].items(): H[comp][m] = H[comp].get(m, 0) + c ** (n - 1) * v
    integral = all(vp(v, p) >= 1 for comp in range(2) for m, v in H[comp].items() if sum(m) >= 2)
    if not integral: return None
    Fc = [{(0, 1): Fr(1)}, {(1, 0): Fr(1), (0, 1): Fr(beta), (0, 2): c}]
    HF = [poly_compose(H[k], Fc[0], Fc[1]) for k in range(2)]
    AH = [dict(H[1]), LZ.padd(H[0], {m: beta * v for m, v in H[1].items()})]
    E = [LZ.padd(HF[k], AH[k], -1) for k in range(2)]
    return min(vp(v, p) for comp in E for v in comp.values())
if __name__ == '__main__':
    from search import census
    cases = [(7, 12), (3, 5), (3, 22), (7, 37), (13, 45), (17, 1421), (11, 103), (3, 1), (5, 1), (7, 1), (11, 1), (13, 1),
             (3, 2), (7, 2), (5, 3), (7, 3), (11, 19), (3, 4)]
    Kmax = {3: 7, 5: 5, 7: 4, 11: 4, 13: 3, 17: 3}
    for p, b in cases:
        for j in (1, 2):
            V = certificate(p, b, j)
            K = Kmax[p]
            fd = next((k for k in range(j + 1, K + 1) if census(p, k, b, p ** j) != census(p, k, b, 0)), None) if p <= 13 or j == 1 else None
            ok = (V is None) or fd is None or V < fd
            print('p=%-2d beta=%-5d j=%d: certified equal through depth V = %-4s | observed first difference %-6s | consistent %s'
                  % (p, b, j, V if V is not None else 'none (H not integral)', fd if fd else '-(<=%d)' % K, ok), flush=True)
