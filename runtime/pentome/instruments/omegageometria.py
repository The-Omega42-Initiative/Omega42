"""ΩGEOMETRIA v0.3 (CB-902): v0.2 with the self-optimization fixes of ChatGPT ΩGEOMETRIA VII (a46489fb), measured in
CB-902 selfopt_instruments.py: two-pointer canonical form (O(n)); exact bottleneck matching; exact square-free part of a
rational discriminant; turnpike input checks.
ΩGEOMETRIA v0.2 (CB-899): v0.1 (CB-898) corrected after ChatGPT's review (6d651a33), and joined to ΩCOMPLETION.
Changes from v0.1:
  symmetry  every order n = 2..24 dividing the number of non-central points is tested (v0.1 missed 7 and called a
            heptagon order 8; without the divisibility rule a heptagon passes at 9); acceptance needs a perfect matching of
            the pattern onto its rotation with every matched distance below tol (bottleneck), not a mean.
            Fourfold is labeled 'related (Z[i]); abstract order 4 occurs natively as J', since the Euclidean
            realization of J is an adopted embedding.
  identify  the least recurrence is classified as unique, underdetermined, inconsistent or insufficient; square-free parts
            by exact factorization; a root 0 is a transient; a repeated irreducible factor is a Jordan block, not native;
            the vortex labels apply only to the scalars 2 and 5 themselves (11^n has the mod-9 circuit only).
  registry  native-proj: the determinant valuation is complete for ordered pairs of lines under GL2, not under <A>
            (3 orbits of ordered pairs mod 3 share one value); 'cyclic' states rotation or rotation-and-reflection.
  certify   renamed witness_distance_multiset: a test on a given pair, not a proof of completeness.
  turnpike  all point sets on a line with a given multiset of pairwise distances (ChatGPT's design, executed).
"""
import math, itertools
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
import sympy as sp
from scipy.spatial import cKDTree
from scipy.optimize import linear_sum_assignment
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

REGISTRY = {
    'native-3adic': dict(level='derived', group='units of Z[phi]/3^k acting on marked tuples with primitive anchor', invariant='ratios x_i/x', complete=True),
    'native-proj':  dict(level='derived', group='GL2(Z/3^k) on ordered pairs of lines', invariant='3-adic det valuation', complete=True,
                         note='not complete under <A> alone: the relative phase along the cycle is also needed'),
    'native-real':  dict(level='derived', group='<A>, boosts', invariant='N up to sign', complete=False),
    'native-twist': dict(level='derived', group='<J>, J = phi sigma, abstract order 4', invariant='fourfold orbits', complete=True),
    'vortex':       dict(level='derived', group='<2> on (Z/9)^*', invariant='digital-root circuit', complete=True),
    'pentagonal':   dict(level='contained', group='rotations of order 5, 10', invariant='fivefold orbits', complete=True),
    'hexagonal':    dict(level='related', group='rotations of order 3, 6', invariant='sixfold orbits', complete=True),
    'euclidean':    dict(level='outside', group='E(1) on finite sets of the line', invariant='multiset of distances', complete=False),
    'cyclic':       dict(level='outside', group='C_n (rotation) or D_n (rotation and reflection) on words', invariant='least rotation (or least of rotations and reflections)', complete=True),
}
def order_level(n):
    if n == 1: return 'none'
    if n == 2: return 'derived (-I)'
    if n == 4: return 'related (Z[i]); abstract order 4 occurs natively as J'
    if n in (5, 10): return 'contained (Z[zeta5])'
    if n in (3, 6): return 'related (Q(sqrt -3))'
    return 'outside (needs Q(zeta%d))' % n

def _bottleneck(D):
    vals = np.unique(D); lo, hi = 0, len(vals) - 1
    def perfect(th): return np.all(maximum_bipartite_matching(csr_matrix(D <= th), perm_type='column') >= 0)
    while lo < hi:
        mid = (lo + hi) // 2
        if perfect(vals[mid]): hi = mid
        else: lo = mid + 1
    return vals[lo]

def symmetry(P, max_order=24, tol=0.25):
    P = np.asarray(P, float); P = P - P.mean(0)
    sp_ = np.median(cKDTree(P).query(P, 2)[0][:, 1])
    noncentral = int(np.sum(np.linalg.norm(P, axis=1) > tol * sp_))
    best = 1
    for n in range(2, max_order + 1):
        if noncentral % n: continue   # rotation orbits of non-central points have exactly n elements
        c, s = math.cos(2 * math.pi / n), math.sin(2 * math.pi / n)
        Q = P @ np.array([[c, s], [-s, c]])
        D = np.linalg.norm(P[:, None] - Q[None], axis=2)
        if _bottleneck(D) < tol * sp_: best = n
    return best, order_level(best)

def least_recurrence(seq, maxorder=6):
    """returns (status, order, coefficients). status: unique, underdetermined, inconsistent, insufficient"""
    s = [sp.Rational(x) for x in seq]
    for d in range(1, maxorder + 1):
        rows = len(s) - d
        if rows < d + 1: return ('insufficient', None, None)
        M = sp.Matrix([[s[t - i] for i in range(1, d + 1)] for t in range(d, len(s))]); b = sp.Matrix([s[t] for t in range(d, len(s))])
        Mb = M.row_join(b)
        if M.rank() != Mb.rank(): continue
        if M.rank() < d: return ('underdetermined', d, None)
        c = (M.T * M).LUsolve(M.T * b)
        return ('unique', d, list(c))
    return ('inconsistent', None, None)

def _sqfree(D):
    D = sp.Rational(D); D = D.p * D.q
    sign = -1 if D < 0 else 1; f = sp.factorint(abs(D)); out = 1
    for p, e in f.items():
        if e % 2: out *= p
    return sign * out

def _factor_level(f, mult, x):
    d = sp.degree(f, x); P = sp.Poly(f, x); P = sp.Poly(P.as_expr() / P.LC(), x)
    integral = all(cf.is_integer for cf in P.all_coeffs())
    if mult > 1 and not (d == 1 and P.eval(0) == -1): return 'Jordan block (repeated factor of degree %d), not native' % d
    if d == 1:
        r = -P.eval(0)
        if r == 0: return 'transient (root 0)'
        if r == 1: return 'constant offset' if mult == 1 else 'polynomial growth (degree %d)' % (mult - 1)
        if r == 2: return 'vortex circuit'
        if r == 5: return 'vortex circuit reversed'
        if r.is_integer and int(r) % 9 in (2, 5): return 'scalar %s (mod-9 circuit only)' % r
        return 'scalar %s' % r
    if d == 2:
        q = _sqfree(sp.discriminant(P.as_expr(), x))
        unit = integral and abs(P.eval(0)) == 1
        if q == 5: return 'native units of Z[phi]' if unit else 'Q(sqrt 5), not units'
        return 'field Q(sqrt %d)' % q
    return 'degree %d field' % d

def identify(seq):
    st, d, c = least_recurrence(seq)
    if st != 'unique': return dict(status=st, order=d, level='undecided (%s)' % st)
    x = sp.symbols('x'); poly = sp.expand(x ** d - sum(c[i] * x ** (d - 1 - i) for i in range(d)))
    parts = [_factor_level(f, m, x) for f, m in sp.factor_list(poly)[1]]
    native = {'native units of Z[phi]', 'vortex circuit', 'vortex circuit reversed'}
    benign = {'constant offset', 'transient (root 0)'}
    if all(p in native for p in parts): level = 'derived (' + ' + '.join(parts) + ')'
    elif any(p in native for p in parts) and all(p in native | benign for p in parts): level = 'derived with ' + ', '.join(p for p in parts if p in benign) + ' (' + ' + '.join(parts) + ')'
    else: level = 'outside (' + ' + '.join(parts) + ')'
    return dict(status=st, order=d, poly=str(sp.factor(poly)), level=level)

def _least_rotation(w):
    n = len(w); i, j, k = 0, 1, 0
    while i < n and j < n and k < n:
        a, b = w[(i + k) % n], w[(j + k) % n]
        if a == b: k += 1; continue
        if a > b: i += k + 1
        else: j += k + 1
        if i == j: j += 1
        k = 0
    p = min(i, j); return tuple(w[p:]) + tuple(w[:p])

def canonical(word, dihedral=False):
    word = list(word)
    if len(word) == 0: raise ValueError('empty word: no canonical form defined')
    c = _least_rotation(word)
    return min(c, _least_rotation(word[::-1])) if dihedral else c

def burnside(n, k=2, dihedral=False):
    c = sum(k ** math.gcd(i, n) for i in range(n))
    if not dihedral: return c // n
    refl = n * k ** ((n + 1) // 2) if n % 2 else (n // 2) * (k ** (n // 2 + 1) + k ** (n // 2))
    return (c + refl) // (2 * n)

def witness_distance_multiset(A, B):
    dA = sorted(abs(a - b) for a, b in itertools.combinations(A, 2)); dB = sorted(abs(a - b) for a, b in itertools.combinations(B, 2))
    nrm = lambda S: tuple(sorted(x - min(S) for x in S))
    return dA == dB, nrm(A) == nrm(B) or nrm(A) == nrm([-x for x in B])

def turnpike(dists):
    """all point sets {0, ..., L} on the line (up to reflection) whose pairwise distances are the multiset dists"""
    d = list(dists)
    if not d: raise ValueError('empty distance multiset')
    if any(v <= 0 for v in d): raise ValueError('nonpositive distance')
    m = (1 + math.isqrt(1 + 8 * len(d))) // 2
    if m * (m - 1) // 2 != len(d): raise ValueError('multiset size %d is not triangular' % len(d))
    D = Counter(d); L = max(D); D[L] -= 1
    if D[L] == 0: del D[L]
    sols = set()
    def rec(placed, D):
        if not D: sols.add(tuple(sorted(placed))); return
        d = max(D)
        for y in {d, L - d}:
            need = Counter(abs(y - p) for p in placed)
            if all(D[k] >= v for k, v in need.items()):
                rec(placed + [y], D - need)
    rec([0, L], D)
    out = set()
    for s in sols:
        r = tuple(sorted(L - x for x in s)); out.add(min(s, r))
    return sorted(out)
