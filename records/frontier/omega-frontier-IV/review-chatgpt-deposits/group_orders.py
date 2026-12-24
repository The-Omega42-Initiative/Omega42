"""group_orders.py -- order of the group <zeta30, phi> in (Z[zeta30] / pi^j)^x, pi = 1 + zeta30^5 (pi^2 = 3 eta),
phi = 1 + z + z^-1, z = zeta30^6. Elements are integer vectors in the power basis modulo Phi_30; reduction modulo the
lattice pi^j S uses an explicit integer row Hermite normal form (full rank, pivot in every column). Checks ChatGPT's
g1 = 40, gj = 120 * 3^(ceil(j/2) - 1) for j >= 2, and the k = 1 orbit census 1 + 80/g1 + 6480/g2 = 57 (1 fixed, 2 of 40, 54 of 120),
and whether the group is cyclic at j = 2, 4."""
import sympy as sp
x = sp.symbols('x'); Phi = sp.Poly(sp.cyclotomic_poly(30, x), x)
def vec(P):
    c = sp.Poly(P, x).rem(Phi).all_coeffs()[::-1]; return [int(t) for t in c] + [0] * (8 - len(c))
def mul(a, b):
    out = [0] * 15
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b): out[i + j] += ai * bj
    return vec(sum(c * x ** i for i, c in enumerate(out)))
def hnf_rows(gens):
    """row-style upper-triangular HNF of the integer lattice spanned by gens (assumed full rank 8)"""
    rows = [list(g) for g in gens]; basis = []
    for col in range(8):
        cand = [r for r in rows if r[col] != 0]
        while len(cand) > 1:
            cand.sort(key=lambda r: abs(r[col])); p = cand[0]
            new = [p]
            for r in cand[1:]:
                q = r[col] // p[col]; r2 = [a - q * b for a, b in zip(r, p)]
                if r2[col] != 0: new.append(r2)
                else: rows.append(r2)
            rows = [r for r in rows if r[col] == 0 or r in new]
            cand = new
        p = cand[0]
        if p[col] < 0: p = [-t for t in p]
        basis.append(p); rows = [r for r in rows if r is not cand[0] and r != cand[0] and r[col] == 0]
    return basis
def make_reducer(j):
    pi = vec(1 + x ** 5); P = [1] + [0] * 7
    for _ in range(j): P = mul(P, pi)
    gens = []
    xi = [1] + [0] * 7
    for i in range(8):
        gens.append(mul(P, xi)); xi = mul(xi, [0, 1] + [0] * 6)
    B = hnf_rows(gens)
    def red(v):
        v = list(v)
        for i in range(8):
            q = v[i] // B[i][i]; v = [a - q * b for a, b in zip(v, B[i])]
        return tuple(v)
    return red
def group(j):
    red = make_reducer(j)
    z30 = red([0, 1] + [0] * 6); phi = red(vec(1 + x ** 6 + x ** 24)); one = red([1] + [0] * 7)
    G = {one}; fr = [one]
    while fr:
        nf = []
        for g in fr:
            for s in (z30, phi):
                y = red(mul(g, s))
                if y not in G: G.add(y); nf.append(y)
        fr = nf
    def order(g):
        y = g; n = 1
        while y != one: y = red(mul(y, g)); n += 1
        return n
    return len(G), max(order(g) for g in G)
res = {j: group(j) for j in (1, 2, 3, 4)}
claim = {1: 40, 2: 120, 3: 360, 4: 360}
for j, (n, mo) in res.items():
    print('j=%d: |G| = %d (claim %d) %s; maximal element order %d -> cyclic %s' % (j, n, claim[j], 'AGREES' if n == claim[j] else 'DIFFERS', mo, mo == n))
print('k = 1 orbit census 1 + 80/g1 + 6480/g2 =', 1 + 80 // res[1][0] + 6480 // res[2][0], '(claim 57 = 1 + 2 + 54)')
