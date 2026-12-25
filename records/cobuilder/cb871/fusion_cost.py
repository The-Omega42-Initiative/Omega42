"""CB-871: the cost of two-place fusion (R96).
For depth k and relative window width w, M(k, w) is the largest, over every unit
u of Z[phi]/3^k and every window [L, L + w] of log scale (L on a grid in [-6, 6]),
of the least |a| among phi^a 2^b with phi^a 2^b = u mod 3^k and
a log phi + b log 2 in [L, L + w].  Unit of phi^a 2^b depends on (a mod P, b mod V),
P = 8 3^(k-1), V = 2 3^(k-1); the group they make has 8 9^(k-1) elements.
"""
import math, numpy as np
lp, l2 = math.log((1 + 5 ** .5) / 2), math.log(2)
def mul(x, y, m):  # elements of Z[phi]: (x0, x1) = x0 + x1 phi, phi^2 = phi + 1
    return ((x[0]*y[0] + x[1]*y[1]) % m, (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % m)
def unit_index(k):
    m = 3 ** k; P = 8 * 3 ** (k - 1); V = 2 * 3 ** (k - 1)
    ph = [(1, 0)]
    for _ in range(P - 1): ph.append(mul(ph[-1], (0, 1), m))
    tw = [(pow(2, b, m), 0) for b in range(V)]
    ids = {}; tab = np.zeros((P, V), dtype=np.int64)
    for a in range(P):
        for b in range(V):
            u = mul(ph[a], tw[b], m); tab[a, b] = ids.setdefault(u, len(ids))
    return tab, len(ids), P, V
def M(k, w, R, grid):
    tab, n, P, V = unit_index(k)
    a = np.arange(-R, R + 1)
    bs = []; as_ = []
    for db in range(-12, 13):
        b = np.round(-a * lp / l2).astype(np.int64) + db
        as_.append(a); bs.append(b)
    a = np.concatenate(as_); b = np.concatenate(bs)
    s = a * lp + b * l2; keep = np.abs(s) <= 7
    a, b, s = a[keep], b[keep], s[keep]
    c = tab[a % P, b % V]; r = np.abs(a)
    worst = 0
    for u in range(n):
        su, ru = s[c == u], r[c == u]
        o = np.argsort(su); su, ru = su[o], ru[o]
        for L in grid:
            i, j = np.searchsorted(su, L), np.searchsorted(su, L + w, 'right')
            if i == j: return n, None
            worst = max(worst, int(ru[i:j].min()))
    return n, worst
grid = np.linspace(-6, 6, 49)
rows = []
for k in (1, 2, 3):
    for w in (0.04, 0.02, 0.01):
        R = 4000
        while True:
            n, m = M(k, w, R, grid)
            if m is not None: break
            R *= 2
        rows.append((k, w, n, m, m * w / n))
        print('k=%d w=%.2f units=%d  M=%d  M*w/units=%.3f' % rows[-1], flush=True)
