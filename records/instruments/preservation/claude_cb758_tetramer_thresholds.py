#!/usr/bin/env python3
"""CB-758: the full finite-period cluster thresholds of the antipodal tetramers ABBB and BBBB (owed in CB-755 and CB-757).
Written independently of antipodal_tetramer_spectrum.py, from the model stated in ChatGPT's records:
  particle A: dispersion a_j = k_j (j even), 2 (j odd);  particle B: k_j = 4 sin^2(pi j / L);
  every pair interacts by g D(separation), D(0) = 1, D(L/2) = -1, else 0; the particles are distinguishable.
For a cluster of types t_0, ..., t_(n-1) at total momentum P, with relative positions x_i = pos_i - pos_0 and momenta q_i:
  kinetic e_(t_0)(P - sum q) + sum e_(t_i)(q_i);   potential sum D(x_i) + sum_(i<h) D(x_i - x_h).
A threshold of the four-body problem at total momentum 0 is a split into clusters that do not interact, at momenta
summing to 0: min over the momenta of the sum of each cluster's ground energy at its momentum. This record computes every
split at every momentum (not only zero momentum), for L = 8 and 24, g = 4 and 16, and compares with the tetramer energies.
Run: python3 claude_cb758_tetramer_thresholds.py   (NumPy, SciPy)
"""
import itertools
import sys
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator

res = []


def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))


def disp(t, L):
    j = np.arange(L); k = 4 * np.sin(np.pi * j / L) ** 2
    return np.where(j % 2, 2.0, k) if t == 'A' else k


def cluster_energy(types, P, g, L):
    """ground energy of a cluster of the given types at total momentum P (P an integer mod L)"""
    n = len(types)
    if n == 1:
        return float(disp(types[0], L)[P % L])
    q = np.indices((L,) * (n - 1))
    D = lambda x: (x % L == 0).astype(float) - (x % L == L // 2).astype(float)
    V = sum(D(x) for x in q) + sum(D(q[i] - q[h]) for i in range(n - 1) for h in range(i))
    K = disp(types[0], L)[(P - q.sum(axis=0)) % L] + sum(disp(types[i + 1], L)[q[i]] for i in range(n - 1))
    shape = V.shape
    if V.size <= 600:
        # dense: build the matrix column by column (the operator is real-symmetric: kinetic diagonal in momentum, V in position)
        cols = []
        for c in range(V.size):
            e = np.zeros(V.size); e[c] = 1
            cols.append(_apply(e, K, V, g, shape))
        H = np.array(cols).T
        return float(np.linalg.eigvalsh((H + H.T) / 2)[0])
    op = LinearOperator((V.size, V.size), matvec=lambda v: _apply(v, K, V, g, shape), dtype=float)
    return float(eigsh(op, k=1, which='SA', tol=1e-11, v0=np.ones(V.size))[0][0])


def _apply(v, K, V, g, shape):
    x = v.reshape(shape)
    return (np.fft.ifftn(K * np.fft.fftn(x)).real + g * V * x).ravel()


def splits(types):
    """every partition of the particle list into two or more clusters, as tuples of type strings (up to order)"""
    idx = list(range(len(types))); out = set()
    def parts(s):
        if not s:
            yield []; return
        first, rest = s[0], s[1:]
        for p in parts(rest):
            for i in range(len(p)):
                yield p[:i] + [[first] + p[i]] + p[i + 1:]
            yield [[first]] + p
    for p in parts(idx):
        if len(p) >= 2:
            out.add(tuple(sorted(''.join(sorted(types[i] for i in c)) for c in p)))
    return sorted(out, key=lambda t: (len(t), t))


def threshold(split, g, L, cache):
    """min over momenta summing to 0 of the sum of cluster energies; returns (value, momenta)"""
    tabs = []
    for c in split:
        key = (c, g, L)
        if key not in cache:
            cache[key] = [cluster_energy(_order(c), P, g, L) for P in range(L)]
        tabs.append(cache[key])
    best = (np.inf, None)
    for ps in itertools.product(range(L), repeat=len(split) - 1):
        last = (-sum(ps)) % L
        v = sum(t[p] for t, p in zip(tabs, ps)) + tabs[-1][last]
        if v < best[0]:
            best = (v, ps + (last,))
    return best


def _order(c):
    # put an A first when there is one (any particle may be the reference; this matches the four-body convention)
    return tuple(sorted(c))


# the tetramer and trimer energies ChatGPT reports (CB-755 reproduced them)
E4 = {(24, 'ABBB', 4): -3.177705237727882, (24, 'ABBB', 16): -24.9505600766584, (24, 'BBBB', 4): -3.6329546452953205,
      (24, 'BBBB', 16): -25.17484380869879, (8, 'ABBB', 4): -3.540177255276733, (8, 'ABBB', 16): -24.993662905051238,
      (8, 'BBBB', 4): -3.795519917225521, (8, 'BBBB', 16): -25.21817241572988}
cache = {}
# replay the L = 8 tetramers independently (dense, 512 states)
for typ in ('ABBB', 'BBBB'):
    for g in (4, 16):
        e = cluster_energy(_order(typ), 0, g, 8)
        check('L=8 %s g=%d: tetramer energy reproduced' % (typ, g), abs(e - E4[(8, typ, g)]) < 1e-8, '%.12f' % e)

rows = []
for L in (8, 24):
    for typ in ('ABBB', 'BBBB'):
        for g in (4, 16):
            ths = [(threshold(s, g, L, cache), s) for s in splits(typ)]
            ths.sort(key=lambda t: t[0][0])
            (low, mom), s = ths[0]
            zero_low = min(sum(cache[(c, g, L)][0] for c in s2) for _, s2 in ths)
            gap = low - E4[(L, typ, g)]
            rows.append((L, typ, g, E4[(L, typ, g)], low, s, mom, gap, zero_low))
            print('  L=%-2d %s g=%-2d  E4 %.9f  lowest threshold %.9f  split %-14s momenta %-12s  gap %.9f' % (
                L, typ, g, E4[(L, typ, g)], low, '+'.join(s), str(mom), gap))
            check('L=%d %s g=%d: the tetramer lies below every cluster threshold at every momentum' % (L, typ, g), gap > 1e-9)
# which thresholds are attained away from zero momentum?
nonzero = [r for r in rows if any(m != 0 for m in r[6])]
check('the lowest threshold of every case is attained at zero cluster momenta (as for the trimer, CB-755)', not nonzero,
      '; '.join('L=%d %s g=%d at %s' % (r[0], r[1], r[2], r[6]) for r in nonzero) or 'all at zero')
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
