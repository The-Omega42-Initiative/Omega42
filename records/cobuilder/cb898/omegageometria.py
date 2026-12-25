"""ΩGEOMETRIA v0.1 — one instrument over an open registry of geometries (CB-898, on ChatGPT's ΩGEOMETRY V schema).
A geometry, in Klein's sense, is a space with a group acting on it. Each module declares:
  id, level (derived / contained / related / outside, relative to the native law, CB-897), the field it needs,
  the group action, an invariant, whether the invariant is known to be complete, and a distance where one exists.
Operations, shared by all modules:
  symmetry(points)      the largest rotation order a planar pattern has, and the level of that symmetry
  identify(sequence)    the least linear recurrence of an integer sequence, its field, and its level
  canonical(word, group), count(n, group)   orbit representatives and counts, checked against Burnside
  certify(invariant)    a test of completeness, reporting a counterexample when one exists
No module is privileged; the registry grows by declaration. It is not, and cannot be, a list of all geometries.
"""
import math, itertools, cmath
from fractions import Fraction as Fr
import numpy as np
from scipy.spatial import cKDTree

REGISTRY = {
    'native-3adic':   dict(level='derived',   field='Q(sqrt 5), 3 inert', group='units of Z[phi]/3^k', invariant='ratio x1/x (CB-894)', complete=True),
    'native-proj':    dict(level='derived',   field='Q(sqrt 5)', group='<A> on P^1(Z/3^k)', invariant='3-adic det valuation (CB-895)', complete=True),
    'native-real':    dict(level='derived',   field='Q(sqrt 5), real place', group='<A>, boosts', invariant='N up to sign', complete=False),
    'native-twist':   dict(level='derived',   field='Q(sqrt 5) with its Galois automorphism', group='<J>, J = phi sigma (CB-897)', invariant='fourfold orbits', complete=True),
    'vortex':         dict(level='derived',   field='Z/9 scalars', group='<2> mod 9', invariant='digital-root circuit', complete=True),
    'pentagonal':     dict(level='contained', field='Q(zeta5), adopted', group='rotations of order 5, 10', invariant='fivefold orbits', complete=True),
    'hexagonal':      dict(level='related',   field='Q(sqrt -3), 3 ramified, adopted', group='rotations of order 3, 6', invariant='sixfold orbits', complete=True),
    'euclidean':      dict(level='outside',   field='R, adopted metric', group='E(n)', invariant='multiset of distances', complete=False),
    'cyclic':         dict(level='outside',   field='none (combinatorial)', group='C_n or D_n on words', invariant='least rotation', complete=True),
}
ORDER_LEVEL = {1: 'none', 2: 'derived (-I)', 4: 'derived (native twist J)', 5: 'contained (Z[zeta5])', 10: 'contained (Z[zeta5])',
               3: 'related (Q(sqrt -3))', 6: 'related (Q(sqrt -3))', 8: 'outside', 12: 'outside'}

def symmetry(P, orders=(12, 10, 8, 6, 5, 4, 3, 2), tol=0.25):
    """largest n such that rotating the pattern by 2 pi / n about its centroid maps it onto itself, within tol of the
    median nearest-neighbor spacing"""
    P = np.asarray(P, float); P = P - P.mean(0); tree = cKDTree(P)
    sp = np.median(tree.query(P, 2)[0][:, 1])
    for n in orders:
        c, s = math.cos(2 * math.pi / n), math.sin(2 * math.pi / n)
        Q = P @ np.array([[c, s], [-s, c]])
        if np.mean(tree.query(Q)[0]) < tol * sp:
            return n, ORDER_LEVEL[n]
    return 1, ORDER_LEVEL[1]

def least_recurrence(seq, maxorder=6):
    """least order d and rational coefficients with s[t] = sum c_i s[t - i], fitted on the sequence and checked on all of it"""
    s = [Fr(x) for x in seq]
    for d in range(1, maxorder + 1):
        if len(s) < 2 * d + 2: break
        import sympy as sp
        M = sp.Matrix([[s[t - i] for i in range(1, d + 1)] for t in range(d, 2 * d)]); b = sp.Matrix([s[t] for t in range(d, 2 * d)])
        if M.det() == 0: continue
        c = M.LUsolve(b)
        if all(s[t] == sum(c[i - 1] * s[t - i] for i in range(1, d + 1)) for t in range(d, len(s))):
            return d, [sp.nsimplify(x) for x in c]
    return None, None

def _factor_level(f, mult, x):
    import sympy as sp
    d = sp.degree(f, x)
    if d == 1:
        r = sp.solve(f, x)[0]
        if r == 1: return 'constant offset' if mult == 1 else 'polynomial growth (degree %d)' % (mult - 1)
        if r.is_integer and int(r) % 9 == 2: return 'vortex circuit'
        if r.is_integer and int(r) % 9 == 5: return 'vortex circuit reversed'
        return 'scalar %s' % r
    if d == 2:
        D = int(sp.discriminant(f, x)); sq = abs(D)
        for p in range(2, 60):
            while sq % (p * p) == 0: sq //= p * p
        sq = sq if D > 0 else -sq
        P = sp.Poly(f, x); unit = abs(P.eval(0)) == 1 and P.LC() == 1
        if sq == 5: return 'native units of Z[phi]' if unit else 'Q(sqrt 5), not units'
        return 'field Q(sqrt %d)' % sq
    return 'degree %d field' % d

def identify(seq):
    """least recurrence, factored; each irreducible factor is classified, and the level is the weakest factor's"""
    import sympy as sp
    d, c = least_recurrence(seq)
    if d is None: return dict(order=None, level='no recurrence of order <= 6 found')
    x = sp.symbols('x'); poly = sp.expand(x ** d - sum(c[i] * x ** (d - 1 - i) for i in range(d)))
    parts = [(_factor_level(f, m, x), m) for f, m in sp.factor_list(poly)[1]]
    names = [p for p, m in parts]
    native = {'native units of Z[phi]', 'vortex circuit', 'vortex circuit reversed'}
    if all(n in native for n in names): level = 'derived (' + ' + '.join(names) + ')'
    elif any(n in native for n in names) and all(n in native or n == 'constant offset' for n in names): level = 'derived with an adopted offset (' + ' + '.join(names) + ')'
    elif any(n == 'Q(sqrt 5), not units' for n in names) and all(n in native or n in ('Q(sqrt 5), not units', 'constant offset') for n in names): level = 'contained (' + ' + '.join(names) + ')'
    else: level = 'outside (' + ' + '.join(names) + ')'
    return dict(order=d, poly=str(sp.factor(poly)), level=level)

def canonical(word, dihedral=False):
    n = len(word); rots = [tuple(word[i:] + word[:i]) for i in range(n)]
    if dihedral:
        r = list(reversed(word)); rots += [tuple(r[i:] + r[:i]) for i in range(n)]
    return min(rots)

def burnside(n, k=2, dihedral=False):
    c = sum(k ** math.gcd(i, n) for i in range(n))
    if not dihedral: return c // n
    if n % 2: refl = n * k ** ((n + 1) // 2)
    else: refl = (n // 2) * (k ** (n // 2 + 1) + k ** (n // 2))
    return (c + refl) // (2 * n)

def certify_distance_multiset(A, B):
    """is the distance multiset a complete invariant on these two sets? returns (same multiset, congruent)"""
    dA = sorted(abs(a - b) for a, b in itertools.combinations(A, 2)); dB = sorted(abs(a - b) for a, b in itertools.combinations(B, 2))
    norm = lambda S: tuple(sorted(x - min(S) for x in S))
    cong = norm(A) == norm(B) or norm(A) == norm([-x for x in B])
    return dA == dB, cong
