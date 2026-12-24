"""gcp.py -- generic certified propagator for F(a,b) = (b, a + beta b + c b^2 + d b^3) mod p^k (p odd).

Every cycle at depth k is either
  aggregated  G       (J = I mod p, fibre translation != 0):  (L, n) -> (pL, pn)                      [Lemma G, k >= 2]
              E-chain (J has eigenvalues 1 and mu != 1 mod p, no fibre fixed point):
                      (L, n) -> E(pL, n) + G(p*o*L, n*(p-1)/o), o = order of mu mod p          [Lemma E, k >= 2]
  resonant    a member of a resonant family (length L_res, inside the residue disc of the resonant orbit):
              counted by the family's theorem (closed form), never enumerated
  explicit    everything else: children computed from the affine fibre map y -> J y + t (Lemma A, k >= 1)

The explicit set must stay small; if it grows without bound, the system has a resonance not yet supplied: the
propagator reports it (the obstruction) instead of guessing."""
from collections import Counter

class System:
    def __init__(s, p, beta, c, d=0):
        s.p, s.beta, s.c, s.d = p, beta, c, d
    def step(s, x, q):
        b = x[1]
        return (b, (x[0] + s.beta * b + s.c * b * b + s.d * b * b * b) % q)
    def dstep(s, x, m):
        b = x[1]
        return (0, 1, 1, (s.beta + 2 * s.c * b + 3 * s.d * b * b) % m)

def cycles(S, k):
    q = S.p ** k; seen = bytearray(q * q); out = []
    for v in range(q * q):
        if seen[v]: continue
        o, x = [], (v // q, v % q)
        while not seen[x[0] * q + x[1]]:
            seen[x[0] * q + x[1]] = 1; o.append(x); x = S.step(x, q)
        out.append(o)
    return out

def fibre_data(S, x, L, k):
    """J = D(F^L)(x) mod p and t = (F^L(x) - x)/p^k mod p, from an integer representative x"""
    p = S.p; q1 = p ** (k + 1); qq = p ** k
    J = (1, 0, 0, 1); y = (x[0] % q1, x[1] % q1)
    for _ in range(L):
        m = S.dstep(y, p)
        J = ((m[0]*J[0] + m[1]*J[2]) % p, (m[0]*J[1] + m[1]*J[3]) % p, (m[2]*J[0] + m[3]*J[2]) % p, (m[2]*J[1] + m[3]*J[3]) % p)
        y = S.step(y, q1)
    dx = ((y[0] - x[0]) % q1, (y[1] - x[1]) % q1)
    assert dx[0] % qq == 0 and dx[1] % qq == 0, 'not a cycle at this depth'
    return J, (dx[0] // qq % p, dx[1] // qq % p)

def affine_orbits(J, t, p):
    seen = set(); out = []
    for v in range(p * p):
        y = (v // p, v % p)
        if y in seen: continue
        n, z = 0, y
        while z not in seen:
            seen.add(z); z = ((J[0]*z[0] + J[1]*z[1] + t[0]) % p, (J[2]*z[0] + J[3]*z[1] + t[1]) % p); n += 1
        out.append((y, n))
    return out

def eig_split(J, p):
    """eigenvalues of J mod p in F_p (None if not in F_p)"""
    tr, det = (J[0] + J[3]) % p, (J[0] * J[3] - J[1] * J[2]) % p
    return sorted(l for l in range(p) if (l * l - tr * l + det) % p == 0)

def order(x, p):
    n, y = 1, x % p
    while y != 1: y = y * x % p; n += 1
    return n

def classify(S, J, t):
    p = S.p
    if J == (1, 0, 0, 1): return ('G', None) if t != (0, 0) else ('X', None)
    ev = eig_split(J, p)
    if 1 in ev:
        other = [l for l in ev if l != 1]
        tr = (J[0] + J[3]) % p
        mu = (tr - 1) % p                                  # the other eigenvalue (det = 1 * mu)
        fixed = any(n == 1 for _, n in affine_orbits(J, t, p))
        if mu != 1 and not fixed: return ('E', order(mu, p))
    return ('X', None)

class CapExceeded(Exception): pass

def propagate(S, k0, K, resonant=(), report_every=None, cap=None):
    """resonant: list of objects with .L, .in_family(x, k), .count(k), .leave(k) -> list of (L, n) G-cycles created at
    depth k+1 by members leaving the family (or at depth k, see .leave_depth)"""
    p = S.p
    G, E = Counter(), Counter()
    explicit = []
    def in_res(x, L, k):
        return any(R.L == L and R.in_family(x, k) for R in resonant)
    for o in cycles(S, k0):
        if not in_res(o[0], len(o), k0): explicit.append((o[0], len(o)))
    history = {}
    for k in range(k0, K + 1):
        # classify explicit cycles at depth k
        nxt_explicit = []
        newG, newE = Counter(), Counter()
        census = Counter()
        for (x, L) in explicit:
            J, t = fibre_data(S, x, L, k)
            ty, o = classify(S, J, t) if k >= 2 else ('X', None)
            census[L] += 1
            if ty == 'G': newG[L] += 1; continue
            if ty == 'E': newE[(L, o)] += 1; continue
            for y, m in affine_orbits(J, t, p):
                xc = (x[0] + p ** k * y[0], x[1] + p ** k * y[1])
                if not in_res(xc, L * m, k + 1): nxt_explicit.append((xc, L * m))
        for L, n in G.items(): census[L] += n
        for (L, o), n in E.items(): census[L] += n
        for R in resonant:
            census[R.L] += R.count(k)
        for L, n in newG.items(): census[L] += 0                  # already counted above as explicit
        history[k] = (dict(sorted(census.items())), len(explicit))
        if cap is not None and len(explicit) > cap: raise CapExceeded(k)
        if k == K: break
        # advance aggregates
        G2, E2 = Counter(), Counter()
        for L, n in list(G.items()) + list(newG.items()): G2[p * L] += p * n
        for (L, o), n in list(E.items()) + list(newE.items()):
            E2[(p * L, o)] += n; G2[p * o * L] += n * (p - 1) // o
        for R in resonant:
            for L, n in R.leave(k): G2[L] += n
        G, E, explicit = G2, E2, nxt_explicit
    return history
