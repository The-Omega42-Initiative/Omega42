"""CB-893: recompute ChatGPT ΩCOMPLETION VI (af9327e4).
V1 (D1) Smith valuation spectrum of 2x2 matrices mod 9: the L1 distance to the zero spectrum equals log_3 |ker| (all 6561).
V2 (D2) subgroup distance d(K, L) = log_3(|K||L| / |K n L|^2) on all subgroups of (Z/9)^2: a metric (triangle on all
   triples); the key inequality |K n M||M n L| <= |M||K n L|; the coordinate-kernel example (spectral 0, subgroup 4, gain 2).
V3 (R119) the mod-5 identity tr(CA) = 3 - c^2 det(u, Pu)^2 / det P for P in GL2(Z) (2000 random P); the census of class
   members with entries in [-30, 30] gives residues {2: 25, 3: 14, 4: 25}; no residue 0 or 1.
V4 (R120) decorated chain of CB-888: the antipodal sector X_c = -Y_c, Z = 0 is invariant for non-uniform cells, each cell
   follows the pair map u'' = u + u' + 8 u'^4 exactly, and a one-cell perturbation of the period-two vacuum escapes.
"""
import itertools, math, random
import numpy as np
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
m = 9
def v3(n):
    if n % m == 0: return 2
    return 1 if n % 3 == 0 else 0
def smith_vals(M):
    a, b, c, d = M
    g = min(v3(a), v3(b), v3(c), v3(d)); dv = v3((a * d - b * c) % m)
    return tuple(sorted((g, min(2, dv - g if dv < 2 else 2 - g)))) if True else None
vecs = list(itertools.product(range(m), repeat=2))
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy import ZZ
def tv(n):
    n = abs(int(n))
    if n == 0: return 2
    c = 0
    while n % 3 == 0 and c < 2: n //= 3; c += 1
    return c
ok = True; spectra = {}
for M in itertools.product(range(m), repeat=4):
    a, b, c, d = M
    ker = sum(1 for x, y in vecs if (a * x + b * y) % m == 0 and (c * x + d * y) % m == 0)
    S = smith_normal_form(Matrix([[a, b], [c, d]]), domain=ZZ)
    spec = tuple(sorted((tv(S[0, 0]), tv(S[1, 1]))))
    spectra[spec] = spectra.get(spec, 0) + 1
    ok &= 3 ** sum(spec) == ker
check('V1 L1 distance of the Smith valuation spectrum to zero = log_3 |ker| (all 6561 matrices mod 9)', ok, 'spectrum counts %s' % dict(sorted(spectra.items())))
def span(gens):
    S = {(0, 0)}; frontier = [(0, 0)]
    while frontier:
        x = frontier.pop()
        for g in gens:
            y = ((x[0] + g[0]) % m, (x[1] + g[1]) % m)
            if y not in S: S.add(y); frontier.append(y)
    return frozenset(S)
subs = {span([g, h]) for g in vecs for h in vecs}
subs = list(subs)
L3 = lambda n: math.log(n, 3)
def d(K, L): return L3(len(K) * len(L) / len(K & L) ** 2)
ok = all(len(K & M) * len(M & L) <= len(M) * len(K & L) for K in subs for L in subs for M in subs)
ok &= all(d(K, L) <= d(K, M) + d(M, L) + 1e-12 for K in subs for L in subs for M in subs)
ok &= all((d(K, L) > 1e-12) == (K != L) for K in subs for L in subs)
Kx = frozenset((0, y) for y in range(m)); Ky = frozenset((x, 0) for x in range(m))
ex = (d(Kx, Ky), L3(len(Kx) / len(Kx & Ky)))
ok &= abs(ex[0] - 4) < 1e-12 and abs(ex[1] - 2) < 1e-12
check('V2 subgroup distance is a metric on all %d subgroups of (Z/9)^2; key inequality; coordinate kernels distance 4, gain 2' % len(subs), ok, str(ex))
A = np.array([[0, 1], [1, 1]])
N5 = (A - 3 * np.eye(2, dtype=int)) % 5
u = np.array([1, 3]) % 5     # N5 = u v^T, check below
J = np.array([[0, 1], [-1, 0]])
ok = True; found = False
for cc in range(1, 5):
    vT = (cc * u @ J) % 5
    if np.array_equal(np.outer(u, vT) % 5, N5): found = cc
ok &= bool(found)
rng = random.Random(5)
def rand_gl2z():
    P = np.eye(2, dtype=object)
    for _ in range(rng.randint(1, 12)):
        E = np.array([[1, rng.randint(-3, 3)], [0, 1]], dtype=object) if rng.random() < .5 else np.array([[1, 0], [rng.randint(-3, 3), 1]], dtype=object)
        P = P.dot(E)
        if rng.random() < .2: P = P.dot(np.array([[0, 1], [1, 0]], dtype=object))
    return P
for _ in range(2000):
    P = rand_gl2z(); dP = int(P[0, 0] * P[1, 1] - P[0, 1] * P[1, 0]); Pinv = np.array([[P[1, 1], -P[0, 1]], [-P[1, 0], P[0, 0]]], dtype=object) * dP
    C = P.dot(np.array(A, dtype=object)).dot(Pinv); tr = int((C.dot(np.array(A, dtype=object))).trace())
    Pu = P.dot(np.array(u, dtype=object)); du = int(u[0] * Pu[1] - u[1] * Pu[0])
    ok &= (tr - (3 - found ** 2 * du ** 2 * dP)) % 5 == 0   # 1/det P = det P for det P = +-1
census = {}
for a in range(-30, 31):
    for b in range(-30, 31):
        for c in range(-30, 31):
            dd = 1 - a
            if a * dd - b * c == -1:
                t = int((np.array([[a, b], [c, dd]]) @ A).trace() % 5); census[t] = census.get(t, 0) + 1
ok &= census == {2: 25, 3: 14, 4: 25}
check('V3 R119: mod-5 trace identity (2000 random P in GL2(Z), c = %d); census residues in [-30, 30]' % found, ok, str({int(k): v for k, v in sorted(census.items())}))
Nc = 6; w = 4.0; idx = {}
for c in range(Nc): idx[('X', c)] = len(idx); idx[('Y', c)] = len(idx)
for c in range(Nc): idx[('Z', c)] = len(idx)
n = len(idx); E = []
for c in range(Nc):
    for g in ((c - 1) % Nc, c):
        E.append((idx[('X', c)], idx[('Z', g)], w)); E.append((idx[('Z', g)], idx[('Y', c)], w))
def step(a, b):
    h = np.zeros(n)
    for i, j, ww in E:
        f = ww * (b[i] - b[j]) ** 4; h[i] += f; h[j] -= f
    return b.copy(), a + b + h
s = -0.5; rngn = np.random.default_rng(3)
ok = True
a = np.zeros(n); b = np.zeros(n); pa = rngn.normal(0, .1, Nc); pb = rngn.normal(0, .1, Nc)
for c in range(Nc): a[idx[('X', c)]] = pa[c]; a[idx[('Y', c)]] = -pa[c]; b[idx[('X', c)]] = pb[c]; b[idx[('Y', c)]] = -pb[c]
pu, pv = pa.copy(), pb.copy()
for t in range(6):
    a, b = step(a, b); pu, pv = pv, pu + pv + 8 * pv ** 4
    ok &= np.allclose([b[idx[('Z', c)]] for c in range(Nc)], 0) and np.allclose([b[idx[('X', c)]] + b[idx[('Y', c)]] for c in range(Nc)], 0)
    ok &= np.allclose([b[idx[('X', c)]] for c in range(Nc)], pv)
def run(delta, T=200000):
    a = np.zeros(n); b = np.zeros(n)
    for c in range(Nc): b[idx[('X', c)]] = s; b[idx[('Y', c)]] = -s
    a[idx[('X', 0)]] += delta; a[idx[('Y', 0)]] -= delta
    for t in range(T):
        a, b = step(a, b)
        if np.max(np.abs(b)) > 10: return t
    return None
esc = {dl: run(dl) for dl in (1e-2, 1e-3)}
ok &= all(v is not None for v in esc.values())
check('V4 R120: antipodal sector invariant for non-uniform cells, cells follow the pair map; one-cell perturbation escapes', ok, 'escape steps %s' % esc)
print('ALL PASS' if all(res) else 'SOME FAIL')
