"""verify_dec24_batch.py -- CB-816: recomputation of ChatGPT's 24 December deposits 8d596a4c, b10750da, a3eb2252,
cb8348b5, d7d10e4e, 4662a13f, ecd961d5 (own code; no ChatGPT code used)."""
import itertools, random, subprocess
from collections import Counter
import sympy as sp
def census(p, k, beta, c, h=None):
    q = p ** k; seen = set(); out = Counter()
    for a0 in range(q):
        for b0 in range(q):
            if (a0, b0) in seen: continue
            x = (a0, b0); L = 0
            while x not in seen:
                seen.add(x); L += 1
                a, b = x
                x = (b, (a + beta * b + c * b * b) % q) if h is None else (b, (a + b + 3 * h(b)) % q)
            out[L] += 1
    return dict(sorted(out.items()))
R = {}
# 1. ChatGPT's prospective tests (anti-symplectic family)
exp = [(7, 61, 7, 1, {1: 1, 3: 2, 6: 7}), (7, 61, 7, 2, {1: 1, 3: 16, 6: 49, 42: 49}), (7, 61, 49, 2, {1: 1, 3: 16, 6: 392}),
       (7, 19, 7, 1, {1: 1, 3: 2, 6: 7}), (7, 19, 7, 2, {1: 1, 3: 2, 6: 7, 21: 2, 42: 55}),
       (7, 19, 7, 3, {1: 1, 3: 2, 6: 7, 21: 2, 42: 55, 147: 2, 294: 391})]
R['1 prospective census rows (6)'] = all(census(p, k, b, c) == d for p, b, c, k, d in exp)
R['1 linear rows (6)'] = all(census(p, k, b, 0) == {(7, 61, 7, 1): {1: 1, 3: 2, 6: 7}, (7, 61, 7, 2): {1: 1, 3: 16, 6: 392}, (7, 61, 49, 2): {1: 1, 3: 16, 6: 392},
    (7, 19, 7, 1): {1: 1, 3: 2, 6: 7}, (7, 19, 7, 2): {1: 1, 3: 2, 6: 7, 21: 2, 42: 55}, (7, 19, 7, 3): {1: 1, 3: 2, 6: 7, 21: 2, 42: 55, 147: 2, 294: 391}}[(p, b, c, k)] for p, b, c, k, d in exp)
def it(x, n, beta, c, q):
    for _ in range(n): x = (x[1], (x[0] + beta * x[1] + c * x[1] * x[1]) % q)
    return x
wit = [it((1, 0), 10, 103, 11, 11 ** k) for k in range(1, 5)]
lin = [(it((1, 0), 10, 103, 0, 11 ** k), it((0, 1), 10, 103, 0, 11 ** k)) for k in range(1, 5)]
R['1 p=11 witness F^10(1,0) = (1,0),(1,0),(1,0),(13311,2662); L^10 = I on basis'] = wit == [(1, 0), (1, 0), (1, 0), (13311, 2662)] and all(l == ((1, 0), (0, 1)) for l in lin)
# 2. partial-review replay p = 3, beta = 5, c = 3
R['2 p=3 beta=5 c=3 k=1..3 rows'] = [census(3, k, 5, 3) for k in (1, 2, 3)] == [{1: 1, 8: 1}, {1: 1, 8: 10}, {1: 1, 8: 10, 24: 27}] and census(3, 3, 5, 0) == {1: 1, 8: 91}
# 3. polynomial stability: F_h = (b, a + b + 3 h(b)), h = u b + v b^2 + w b^3; criterion: Fibonacci genealogy iff u != 1 and u+w != 1 mod 3
lin_cen = {k: census(3, k, 1, 0) for k in range(2, 7)}
rows = []; agree_full = agree_d2 = 0
for u, v, w in itertools.product(range(3), repeat=3):
    h = lambda b, u=u, v=v, w=w: u * b + v * b * b + w * b ** 3
    eq = [census(3, k, 0, 0, h) == lin_cen[k] for k in range(2, 7)]
    pred_full = (u % 3 != 1) and ((u + w) % 3 != 1)
    agree_full += (all(eq) == pred_full); agree_d2 += (eq[0] == ((u + w) % 3 != 1))
    rows.append(((u, v, w), eq))
R['3 polynomial stability: all-depth (k <= 6) equality iff u != 1 and u+w != 1 (27 h)'] = '%d/27 agree; %d pass' % (agree_full, sum(all(e) for _, e in rows))
R['3 depth-2 (mod 9) equality iff t = u+w != 1 (27 h)'] = '%d/27 agree; %d pass at depth 2' % (agree_d2, sum(e[0] for _, e in rows))
# 4. SACRA XII: K4 over F3
edges = [(i, j) for i in range(4) for j in range(i + 1, 4)]
code = {tuple((x[j] - x[i]) % 3 for i, j in edges) for x in ((0, a, b, c) for a in range(3) for b in range(3) for c in range(3))}
def dist(s, t): return sum(1 for a, b in zip(s, t) if a != b)
hist = Counter(); ties = bad = 0
for r in itertools.product(range(3), repeat=6):
    ds = sorted(dist(r, cw) for cw in code); best = ds[0]; hist[best] += 1
    ties += ds[1] == best
    x = (0, r[0], r[1], r[2]); star = tuple((x[j] - x[i]) % 3 for i, j in edges)
    bad += dist(r, star) > best
mind = min(dist(a, b) for a in code for b in code if a != b)
R['4 SACRA XII K4/F3: 27 codewords, hist {0:27,1:324,2:378}, ties 378, star suboptimal 378, d = 3'] = (len(code) == 27 and dict(hist) == {0: 27, 1: 324, 2: 378} and ties == 378 and bad == 378 and mind == 3)
def mind_Kn(n, q):
    E = [(i, j) for i in range(n) for j in range(i + 1, n)]
    C = {tuple((x[j] - x[i]) % q for i, j in E) for x in itertools.product(range(q), repeat=n) if x[0] == 0}
    return min(dist(a, b) for a in C for b in C if a != b)
R['4 SACRA XII theorem: minimum distance n-1 for K_n, n = 3..6, q = 2, 3'] = all(mind_Kn(n, q) == n - 1 for n in range(3, 7) for q in (2, 3))
# 5. SACRA XIII: ambiguous words, candidate-set sizes, minimum separating edge sets
sizes = Counter(); hmin = Counter()
for r in itertools.product(range(3), repeat=6):
    ds = {cw: dist(r, cw) for cw in code}; best = min(ds.values()); C = [cw for cw, d in ds.items() if d == best]
    if len(C) < 2: continue
    sizes[len(C)] += 1
    m = min(len(S) for n_ in range(1, 7) for S in itertools.combinations(range(6), n_) if len({tuple(cw[e] for e in S) for cw in C}) == len(C))
    hmin[m] += 1
R['5 SACRA XIII: sizes {2:162,3:216}, minimum separating set 1 for all 378'] = dict(sizes) == {2: 162, 3: 216} and dict(hmin) == {1: 378}
# 6. tree correction on random graphs: coherent result, <= E-V+1 corrections, idempotent, and a counterexample to minimum edit
rng = random.Random(7); okT = True; worse = 0
for trial in range(300):
    n = rng.randint(3, 7); E = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.7]
    # connectivity via spanning path added
    E = sorted(set(E) | {(i, i + 1) for i in range(n - 1)}); q = 3
    r = {e: rng.randrange(q) for e in E}
    parent = {0: None}; pot = {0: 0}; order = [0]; tree = set()
    while len(pot) < n:
        for (i, j) in E:
            if i in pot and j not in pot: pot[j] = (pot[i] + r[(i, j)]) % q; tree.add((i, j))
            elif j in pot and i not in pot: pot[i] = (pot[j] - r[(i, j)]) % q; tree.add((i, j))
    corr = {e: (pot[e[1]] - pot[e[0]]) % q for e in E}
    nchg = sum(corr[e] != r[e] for e in E)
    okT &= all(corr[e] == r[e] for e in tree) and nchg <= len(E) - n + 1
    # idempotence: correcting a coherent word changes nothing (same tree)
    okT &= all((pot[e[1]] - pot[e[0]]) % q == corr[e] for e in E)
    if n <= 5:
        best = min(sum(((x[j] - x[i]) % q) != r[(i, j)] for i, j in E) for x in itertools.product(range(q), repeat=n) if x[0] == 0)
        worse += nchg > best
R['6 tree correction: coherent, <= E-V+1 changes, idempotent (300 random graphs); cases worse than minimum edit'] = '%s; %d' % (okT, worse)
# 7. Penrose / ramified algebra
phi = (1 + sp.sqrt(5)) / 2; h = phi - 1; Dv = sp.nsimplify(sp.expand(h ** 2 - 4))
R['7 D = h^2 - 4 = -2 - phi, norm 5'] = sp.simplify(Dv - (-2 - phi)) == 0 and sp.simplify((-2 - phi) * (-2 - (1 - sp.sqrt(5)) / 2)) == 5
x = sp.symbols('x'); Phi30 = sp.Poly(sp.cyclotomic_poly(30, x), x)
eta = x ** 5                          # primitive 6th root: eta^2 = eta - 1
R['7 eta = zeta30^5 satisfies eta^2 = eta - 1; (1+eta)^2 = 3 eta'] = sp.rem(sp.Poly(eta ** 2 - eta + 1, x), Phi30).is_zero and sp.rem(sp.Poly((1 + eta) ** 2 - 3 * eta, x), Phi30).is_zero
# group <zeta30, phi> modulo pi^j: phi = 1 + z + z^-1 with z = zeta30^6
def polyvec(P): c = sp.Poly(P, x).rem(Phi30).all_coeffs()[::-1]; return [int(t) for t in c] + [0] * (8 - len(c))
pi = 1 + x ** 5
from sympy.matrices.normalforms import hermite_normal_form
def lattice(j):
    g = [polyvec(sp.expand(pi ** j * x ** i)) for i in range(8)]
    return sp.Matrix(g)
def group_size(j):
    M = hermite_normal_form(lattice(j).T)  # columns span the lattice pi^j S
    H = M
    def red(v):
        v = list(v)
        for col in range(H.shape[1] - 1, -1, -1):
            piv = max(i for i in range(8) if H[i, col] != 0) if any(H[i, col] != 0 for i in range(8)) else None
        # generic reduction: solve via integer row-echelon of H^T
        return tuple(v)
    # simpler reduction: work modulo 3^m (m = ceil(j/2)) and modulo the F_3-structure via canonical coset reps by brute force on small sets
    return None
mod = lambda j: 3 ** ((j + 1) // 2)
def mulmod(a, b, m):
    P = sp.Poly(sum(int(a[i]) * x ** i for i in range(8)) * sum(int(b[i]) * x ** i for i in range(8)), x).rem(Phi30)
    c = P.all_coeffs()[::-1]; c = [int(t) % m for t in c] + [0] * (8 - len(c)); return tuple(c)
def gens_and_group(j):
    m = mod(j)
    Lmat = sp.Matrix([[v % m for v in polyvec(sp.expand(pi ** j * x ** i))] for i in range(8)] + [[m if r == cc else 0 for cc in range(8)] for r in range(8)])
    # canonical reduction: HNF of the lattice (rows) then reduce
    Hn = hermite_normal_form(Lmat.T).T  # rows basis of lattice in upper-triangular-ish form
    rowsb = [list(Hn.row(i)) for i in range(Hn.shape[0]) if any(Hn.row(i))]
    def canon(v):
        v = [int(t) for t in v]
        for rb in sorted(rowsb, key=lambda r: next(i for i, t in enumerate(r) if t != 0)):
            i = next(ii for ii, t in enumerate(rb) if t != 0); d = int(rb[i])
            if d < 0: rb = [-t for t in rb]; d = -d
            qq = v[i] // d
            v = [vv - qq * int(t) for vv, t in zip(v, rb)]
        return tuple(t % m for t in v)
    z30 = canon([0, 1, 0, 0, 0, 0, 0, 0]); phiv = canon(polyvec(sp.expand(1 + x ** 6 + x ** 24)))
    one = canon([1, 0, 0, 0, 0, 0, 0, 0]); G = {one}; frontier = [one]
    while frontier:
        nf = []
        for g in frontier:
            for s in (z30, phiv):
                y = canon(mulmod(g, s, m))
                if y not in G: G.add(y); nf.append(y)
        frontier = nf
    return len(G)
gs = {j: gens_and_group(j) for j in (1, 2, 3, 4)}
pred = {1: 40, 2: 120, 3: 120, 4: 360}
R['7 group <zeta30, phi> mod pi^j, j = 1..4 (claim 40, 120, 120, 360)'] = '%s (claim %s)' % (gs, pred)
R['7 first orbit census 1 + 80/g1 + 6480/g2 = 1 + 2 + 54'] = (1 + 80 // gs[1] + 6480 // gs[2]) == 57 if gs[1] and gs[2] else None
for k_, v_ in R.items(): print('%-100s %s' % (k_, v_), flush=True)
