"""twist.py -- Birkhoff normal form of F_{beta,1} at the fixed point 0 to degree 5, exactly over Q(r), r^2 = D = beta^2+4.
Eigenvalues lam = (beta + r)/2, mu = (beta - r)/2 = -1/lam. Resonances of F: z1^(b+1) z2^b (comp 1) and z1^b z2^(b+1)
(comp 2) with b even, because lam mu = -1; the first is at degree 5. Output: the twist coefficient a (comp 1 coefficient
of z1^3 z2^2 divided by lam) and its p-adic valuation in Q_p(r)."""
import sys
from fractions import Fraction as Fr
class K:
    D = None
    def __init__(s, x, y=0): s.x, s.y = Fr(x), Fr(y)
    def __add__(s, o): o = o if isinstance(o, K) else K(o); return K(s.x + o.x, s.y + o.y)
    __radd__ = __add__
    def __neg__(s): return K(-s.x, -s.y)
    def __sub__(s, o): return s + (-(o if isinstance(o, K) else K(o)))
    def __rsub__(s, o): return K(o) - s
    def __mul__(s, o): o = o if isinstance(o, K) else K(o); return K(s.x * o.x + K.D * s.y * o.y, s.x * o.y + s.y * o.x)
    __rmul__ = __mul__
    def inv(s): n = s.x * s.x - K.D * s.y * s.y; return K(s.x / n, -s.y / n)
    def __truediv__(s, o): o = o if isinstance(o, K) else K(o); return s * o.inv()
    def iszero(s): return s.x == 0 and s.y == 0
    def __pow__(s, e):
        r = K(1)
        for _ in range(e): r = r * s
        return r
DEG = 5
def add(A, B, sgn=1):
    R = dict(A)
    for m, c in B.items():
        R[m] = R.get(m, K(0)) + (c if sgn == 1 else -c)
        if R[m].iszero(): del R[m]
    return R
def mul(A, B):
    R = {}
    for (a, b), c in A.items():
        for (e, f), d in B.items():
            if a + b + e + f <= DEG:
                m = (a + e, b + f); R[m] = R.get(m, K(0)) + c * d
    return {m: c for m, c in R.items() if not c.iszero()}
def scal(c, A): return {m: c * v for m, v in A.items() if not (c * v).iszero()}
def compose(F, G):
    out = []
    for comp in F:
        R = {}; pw = {}
        for (i, j), c in comp.items():
            t = {(0, 0): K(1)}
            for _ in range(i): t = mul(t, G[0])
            for _ in range(j): t = mul(t, G[1])
            R = add(R, scal(c, t))
        out.append(R)
    return out
def normal_form(beta):
    K.D = beta * beta + 4
    lam, mu = K(Fr(beta, 2), Fr(1, 2)), K(Fr(beta, 2), Fr(-1, 2))
    z1, z2 = {(1, 0): K(1)}, {(0, 1): K(1)}
    x1 = add(z1, z2); x2 = add(scal(lam, z1), scal(mu, z2))                     # x = P z
    Fx = [x2, add(add(x1, scal(K(beta), x2)), mul(x2, x2))]                   # F(Pz)
    dl = mu - lam                                                             # P^-1 = (1/dl) [[mu, -1], [-lam, 1]]
    f = [scal(K(1) / dl, add(scal(mu, Fx[0]), Fx[1], -1)), scal(K(1) / dl, add(Fx[1], scal(lam, Fx[0]), -1))]
    lams = (lam, mu)
    def res(i, m): return (m[0] - m[1] == 1 and m[1] % 2 == 0) if i == 0 else (m[1] - m[0] == 1 and m[0] % 2 == 0)
    for d in range(2, DEG + 1):
        h = [{}, {}]
        for i in range(2):
            for m, c in f[i].items():
                if sum(m) == d and not res(i, m):
                    h[i][m] = c / (lam ** m[0] * mu ** m[1] - lams[i])
        phi = [add(z1, h[0]), add(z2, h[1])]
        psi = [dict(z1), dict(z2)]
        for _ in range(DEG + 1):
            hp = compose(h, psi); psi = [add(z1, hp[0], -1), add(z2, hp[1], -1)]
        f = compose(psi, compose(f, phi))
    return f, lam, mu
def vK(q, p, beta):
    """p-adic valuation of q = x + y r in Q_p(r), r^2 = D (split: via a Hensel root; inert: min; ramified: half-integers)"""
    D = beta * beta + 4
    def v(n):
        n = Fr(n)
        if n == 0: return 10 ** 6
        a, b, r = n.numerator, n.denominator, 0
        while a % p == 0: a //= p; r += 1
        while b % p == 0: b //= p; r -= 1
        return r
    if q.iszero(): return 10 ** 6
    if D % p == 0:
        # ramified (or worse): valuation of the norm / 2 is the valuation of x + y r when one embedding is meant
        return Fr(v(q.x * q.x - D * q.y * q.y), 2)
    if pow(D % p, (p - 1) // 2, p) == p - 1:
        return min(v(q.x), v(q.y))
    M = 40; Q = p ** M
    s = next(t for t in range(p) if (t * t - D) % p == 0)
    for _ in range(60): s = (s - (s * s - D) * pow(2 * s, -1, Q)) % Q
    def red(fr):
        fr = Fr(fr); vv = v(fr)
        return vv, (fr.numerator // p ** max(vv, 0)) * pow(fr.denominator // p ** max(-vv, 0), -1, Q) % Q
    # evaluate x + y s p-adically for both roots s, -s; report the smaller valuation (comp 1 uses r -> s embedding)
    out = []
    for sg in (1, -1):
        num = Fr(q.x) + Fr(q.y) * 0
        # exact: value = x + y * (sg*s); compute valuation via common denominator
        den = Fr(q.x).denominator * Fr(q.y).denominator
        X = Fr(q.x) * den; Y = Fr(q.y) * den
        val = (int(X) + int(Y) * sg * s) % Q
        vv = next((t for t in range(M) if val % p ** (t + 1)), M) - v(den)
        out.append(vv)
    return min(out)
if __name__ == '__main__':
    p = int(sys.argv[1]); betas = [int(b) for b in sys.argv[2:]]
    for beta in betas:
        f, lam, mu = normal_form(beta)
        bad = [(i, m) for i in range(2) for m, c in f[i].items() if 2 <= sum(m) <= DEG and not ((m[0] - m[1] == 1 and m[1] % 2 == 0) if i == 0 else (m[1] - m[0] == 1 and m[0] % 2 == 0))]
        a = f[0].get((3, 2), K(0)) / lam
        print('p=%d beta=%d: non-resonant terms left %s; twist a = %s + %s r ; v_p(a) = %s' % (p, beta, bad, a.x, a.y, vK(a, p, beta)))
