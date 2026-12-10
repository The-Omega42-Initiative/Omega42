#!/usr/bin/env python3
"""CB-324 (Claude, 10 December 2026): independent examination and extension of CB-323.

Standard library only. Exact arithmetic where the claim is exact (fractions, integer root-of-unity sums).

  A  The closed-flux translation of CB-323 re-implemented from its formula U' = T^-1 V P, V' = T U P^-1 on the
     5x5x5 torus with the full dihedral group D4: every one of the 1,125 gates, both links, all 7 fluxes; local gauge
     covariance on random configurations; the reachable positions of one tube.
  B  The minimum support: girth of the dual torus for n = 3..6; the closed-surface law that forbids an abelian flux
     line wrapping the torus; an explicit nonabelian wrapped line (flux a commutator) on the 3x3x3 torus.
  C  The depth-dependent cost C(h) = 1 - (1/2) Tr rho(h) (the proposed 1 - cos, extended to reflections) against the
     native depth projection Z[phi]/3^(k+1) -> Z[phi]/3^k: fibre averages, the kernel, the factor 9, rationality.
  D  Creation gap of the cheapest tube against the lowest propagation spacing; the depth-size crossover.
  E  With rational field charges an exactly conserved exchange can only create flux of rational total cost; by Galois
     averaging (Ramanujan sums) each face then costs at least 1/2, so every closed flux costs at least 2 at all depths.

    python3 claude_depth_cost_cb324.py
"""
import cmath, itertools, json, math, random, sys
from fractions import Fraction

checks = 0
def ck(c, msg):
    global checks
    if not c:
        print('FAIL:', msg); sys.exit(1)
    checks += 1

def dihedral(L):
    def gp(a, b):
        ra, sa, rb, sb = a % L, a >= L, b % L, b >= L
        return (ra + (-rb if sa else rb)) % L + L * (sa ^ sb)
    gi = lambda a: a if a >= L else (-a) % L
    return gp, gi

# ---------------------------------------------------------------- the periodic cubic lattice
def lattice(n):
    V = n**3
    def shift(v, d, k=1):
        p = n**d; x = (v // p) % n
        return v + ((x + k) % n - x) * p
    edge = lambda v, d: 3 * v + d
    edges = [(e // 3, shift(e // 3, e % 3)) for e in range(3 * V)]
    faces, inc = [], [[] for _ in edges]
    for v in range(V):
        for d in range(3):
            for j in range(d + 1, 3):
                f = [(edge(v, d), 1), (edge(shift(v, d), j), 1), (edge(shift(v, j), d), -1), (edge(v, j), -1)]
                for e_, _ in f: inc[e_].append(len(faces))
                faces.append(f)
    return V, shift, edge, edges, faces, inc

# ---------------------------------------------------------------- A: CB-323 re-implemented
gp, gi = dihedral(4); Q = 8
n = 5
V, shift, edge, edges, faces, inc = lattice(n)
def path(a, p):
    h = 0
    for e_, s in p: h = gp(a[e_] if s > 0 else gi(a[e_]), h)
    return h
hol = lambda a, i: path(a, faces[i])
ck(all(len(x) == 4 for x in inc) and len(faces) == 3 * V, 'A four faces at every link')
gates = []
for v in range(V):
    for d in range(3):
        for j in range(3):
            w = shift(v, j); a_, b_ = edge(v, d), edge(w, d)
            if j != d:
                p = [(edge(v, j), 1)]; t = [(edge(shift(v, d), j), 1)]
            else:
                k = (d + 1) % 3
                det = lambda x: [(edge(x, k), 1), (edge(shift(x, k), d), 1), (edge(shift(x, d), k), -1)]
                p, t = det(v), det(w)
            fs = sorted(set(inc[a_]) | set(inc[b_]))
            gates.append((a_, b_, p, t, fs, sorted(inc[a_]), sorted(inc[b_])))
ck(len(gates) == 1125, 'A 1,125 gates')
def gate(x, g):
    a_, b_, p, t, fs, fa, fb = g
    u = [i for i in fs if hol(x, i)]
    which = 1 if u == fa else 2 if u == fb else 0
    if not which: return x
    P, T = path(x, p), path(x, t)
    z = list(x); z[a_] = gp(gi(T), gp(x[b_], P)); z[b_] = gp(T, gp(x[a_], gi(P)))
    if [i for i in fs if hol(z, i)] != (fb if which == 1 else fa): return x
    return z
moves = 0
for g in gates:
    for e_ in (g[0], g[1]):
        for h in range(1, Q):
            x = [0] * len(edges); x[e_] = h
            ck(sorted(i for i in g[4] if hol(x, i)) == sorted(inc[e_]), 'A a single link carries flux on its four faces')
            y = gate(x, g); want = g[1] if e_ == g[0] else g[0]
            ck(y[want] == h and sum(1 for a in y if a) == 1 and gate(y, g) == x, 'A exact, involutive tube translation')
            moves += 1
ck(moves == 15750, 'A every gate, both links, all 7 fluxes')
rng = random.Random(324)
def gauge(x, gs): return [gp(gs[b], gp(x[i], gi(gs[a]))) for i, (a, b) in enumerate(edges)]
active = 0
for _ in range(60):
    g = gates[rng.randrange(len(gates))]
    x = [0] * len(edges)
    if rng.random() < 0.5: x[g[rng.randrange(2)]] = rng.randrange(1, Q)
    else:
        for _ in range(10): x[rng.randrange(len(x))] = rng.randrange(Q)
    gs = [rng.randrange(Q) for _ in range(V)]
    y = gate(x, g); active += y != x
    ck(gate(gauge(x, gs), g) == gauge(y, gs), 'A local gauge covariance (random frames at every vertex)')
ck(active >= 20, 'A the gate acts')
# reachable positions: a tube of orientation d reaches every parallel link and never turns
for d in range(3):
    start = edge(0, d); seen = {start}; stack = [start]
    while stack:
        e_ = stack.pop()
        for g in gates:
            if e_ in (g[0], g[1]):
                o = g[1] if e_ == g[0] else g[0]
                if o not in seen: seen.add(o); stack.append(o)
    ck(len(seen) == V and all(s % 3 == d for s in seen), 'A one orientation sector: n^3 positions, no turning')

# ---------------------------------------------------------------- B: minimum support
def dual_girth(n):  # the dual of the cubic torus is again the cubic torus of side n
    V, shift, *_ = lattice(n); best = 99
    nb = lambda v: [shift(v, d, s) for d in range(3) for s in (1, -1)]
    for src in range(V):
        dist, par = {src: 0}, {src: -1}; fr = [src]
        while fr:
            nx = []
            for v in fr:
                for w in nb(v):
                    if w not in dist: dist[w] = dist[v] + 1; par[w] = v; nx.append(w)
                    elif par[v] != w: best = min(best, dist[v] + dist[w] + 1)
            fr = nx
    return best
girth = {m: dual_girth(m) for m in (3, 4, 5, 6)}
ck(girth == {3: 3, 4: 4, 5: 4, 6: 4}, 'B dual girth 3 at n = 3, 4 from n = 4 on')
# abelian: the face fluxes through any closed coordinate torus sum to zero, so no line wraps
n3 = 3
V3, shift3, edge3, edges3, faces3, inc3 = lattice(n3)
rngA = random.Random(7)
for _ in range(200):
    a = [rngA.randrange(4) for _ in edges3]          # abelian Z4: hol = signed sum
    for d in range(3):
        for c in range(n3):
            tot = 0
            for i, f in enumerate(faces3):
                dirs = {e_ % 3 for e_, _ in f}
                if d not in dirs:
                    base = f[0][0] // 3
                    if (base // n3**d) % n3 == c:
                        tot += sum(s * a[e_] for e_, s in f)
            ck(tot % 4 == 0, 'B abelian closed-surface law')
# nonabelian: a single flux line along z, flux the commutator of a and b, on the 3x3x3 torus
gp4, gi4 = gp, gi
a_el, b_el = 1, 4                                     # rotation r and reflection s; [a, b] = r^2
comm = gp4(a_el, gp4(b_el, gp4(gi4(a_el), gi4(b_el))))
ck(comm == 2, 'B the commutator of r and a reflection is r^2')
# twisted transport, identical in every layer: x-links crossing x = n-1 -> 0 carry A, y-links crossing y = n-1 -> 0
# carry B, the two links at the corner (n-1, n-1) carry C and D; z-links are flat. Searched over all of D4^4.
found = None
corner = lambda z: z * n3 * n3 + (n3 - 1) + (n3 - 1) * n3
for A, B_, C_, D_ in itertools.product(range(Q), repeat=4):
    x = [0] * len(edges3)
    for z in range(n3):
        for t in range(n3):
            x[edge3(z * n3 * n3 + (n3 - 1) + t * n3, 0)] = A      # x-links crossing x = n-1 -> 0
            x[edge3(z * n3 * n3 + t + (n3 - 1) * n3, 1)] = B_     # y-links crossing y = n-1 -> 0
        x[edge3(corner(z), 0)] = C_; x[edge3(corner(z), 1)] = D_
    nf = [i for i in range(len(faces3)) if path(x, faces3[i])]
    if len(nf) == n3:
        found = (A, B_, C_, D_, [path(x, faces3[i]) for i in nf], [sorted({e_ % 3 for e_, _ in faces3[i]}) for i in nf]); break
ck(found is not None and all(h in (2,) for h in found[4]) and all(o == [0, 1] for o in found[5]), 'B a nonabelian flux line of length 3 wraps the 3-torus, flux r^2 = [r, s]')

# ---------------------------------------------------------------- C: the depth-dependent cost against depth projection
def cost(j, refl, L):  # C(h) = 1 - (1/2) Tr rho(h); rho(r) = rotation by 2 pi / L; reflections have trace 0
    return 1.0 if refl else 1 - math.cos(2 * math.pi * j / L)
C = {}
for k in range(1, 7):
    L, L1 = 4 * 3**(k - 1), 4 * 3**k
    # the projection Z[phi]/3^(k+1) -> Z[phi]/3^k sends phi^2 to phi^2, so r_(k+1)^j -> r_k^(j mod L)
    for j in range(L):
        fib = [j + i * L for i in range(3)]
        avg = sum(cost(f, False, L1) for f in fib) / 3
        ck(abs(avg - 1) < 1e-12, 'C every fibre of the projection has average cost exactly 1')
    ker = [cost(i * L, False, L1) for i in (1, 2)]
    ck(all(abs(c - 1.5) < 1e-12 for c in ker), 'C holonomies flat one depth up cost 3/2')
    ratio = cost(1, False, L) / cost(1, False, L1)
    C[k] = {'L': L, 'cheapest_rotation_cost': cost(1, False, L), 'kernel_cost_one_depth_down': 1.5,
            'cost_ratio_projected_over_lifted_generator': ratio}
ck(abs(C[6]['cost_ratio_projected_over_lifted_generator'] - 9) < 0.01, 'C the projection multiplies small costs by 9')
# rationality: depth 1 costs are integers; from depth 2 the odd rotations have irrational cost
ck({round(cost(j, False, 4), 12) for j in range(4)} == {0.0, 1.0, 2.0}, 'C depth 1: costs 0, 1, 2 (reflections 1)')
# cos(2 pi/12) = sqrt(3)/2: (2(1 - C))^2 = 3 is not a rational square, so 1 - C is irrational
ck(abs((2 * (1 - cost(1, False, 12)))**2 - 3) < 1e-12, 'C depth 2: the cheapest rotation costs 1 - sqrt(3)/2')
ck(all(abs((1 - cost(j, False, 12)) * 2 - round((1 - cost(j, False, 12)) * 2)) < 1e-12 for j in range(0, 12, 2)), 'C depth 2: even rotations have rational cost')

# ---------------------------------------------------------------- D: creation gap against propagation spacing
D = []
for k in range(1, 7):
    L = 4 * 3**(k - 1)
    gap = 4 * cost(1, False, L)                       # the cheapest tube: four faces, flux r_k
    nstar = max(m for m in range(2, 10**6) if 4 * math.sin(math.pi / m)**2 > gap) if k > 1 else None
    D.append({'depth': k, 'L': L, 'tube_creation_cost': gap, 'side_below_which_creation_is_cheaper_than_the_first_hop_level': nstar})
    if k > 1: ck(abs(nstar - L / math.sqrt(2)) < 2, 'D crossover at n ~ L / sqrt 2')

# ---------------------------------------------------------------- E: rational conservation bounds the creation cost
# Sum of cos(2 pi j / d) over j prime to d is the Moebius value mu(d) (Ramanujan). If the field charges are rational,
# the exchanged flux cost must be rational, hence equal to its Galois average: a face of rotation order d then
# contributes 1 - mu(d)/phi(d) on average, at least 1/2; a reflection contributes 1.
def mobius(d):
    r, p = 1, 2
    while p * p <= d:
        if d % p == 0:
            d //= p
            if d % p == 0: return 0
            r = -r
        p += 1
    return -r if d > 1 else r
def totient(d): return sum(1 for j in range(1, d + 1) if math.gcd(j, d) == 1)
Ebound = {}
for k in range(1, 7):
    L = 4 * 3**(k - 1)
    divs = [d for d in range(1, L + 1) if L % d == 0]
    for d in divs:
        ck(abs(sum(math.cos(2 * math.pi * j / d) for j in range(1, d + 1) if math.gcd(j, d) == 1) - mobius(d)) < 1e-9, 'E Ramanujan sum = mu(d)')
    per_face = min(Fraction(1) - Fraction(mobius(d), totient(d)) for d in divs if d > 1)
    Ebound[k] = {'L': L, 'least_galois_average_face_cost': str(per_face), 'least_rational_tube_cost': str(4 * min(per_face, Fraction(1)))}
    ck(per_face == (Fraction(1, 2) if k >= 2 else Fraction(1)), 'E least averaged face cost 1/2 from depth 2, 1 at depth 1')
# depth 2 directly: costs in Q(sqrt 3) written a + b sqrt3; a tube with flux h costs 4 C(h); rational iff b = 0
cos12 = {0: (1, 0), 1: (0, Fraction(1, 2)), 2: (Fraction(1, 2), 0), 3: (0, 0), 4: (Fraction(-1, 2), 0), 5: (0, Fraction(-1, 2)), 6: (-1, 0)}
for j in range(7, 12): cos12[j] = cos12[12 - j]
for j in range(12):
    a, b = cos12[j]
    ck(abs(a + b * math.sqrt(3) - math.cos(2 * math.pi * j / 12)) < 1e-12, 'E exact cosines at depth 2')
rational_tubes = sorted({4 * (1 - cos12[j][0]) for j in range(1, 12) if cos12[j][1] == 0} | {Fraction(4)})
ck(rational_tubes[0] == 2, 'E depth 2: the cheapest tube a rational charge can create costs 2 (flux of angle pi/3)')
# any closed configuration has at least four nonflat faces (n >= 4), so with rational charges E_create >= 2 at every depth

print(json.dumps({'checks': checks, 'A_cb323_translation': {'gates': len(gates), 'translations': moves, 'gauge_samples': 60},
                  'B_minimum_support': {'dual_girth': girth, 'nonabelian_wrapped_line_3torus': found[:4]},
                  'C_depth_cost': C, 'D_gap': D, 'E_rational_bound': Ebound}, indent=1))
print('CB-324 PASS (%d checks)' % checks)
