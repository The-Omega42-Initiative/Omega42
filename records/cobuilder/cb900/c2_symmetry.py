"""CB-900 C2: symmetry detection on a cut-and-project quasicrystal and on lattices, with deletions, outliers and noise.
Quasicrystal: points sum n_j e_j (e_j at angles 2 pi j/5), n in Z^5 with sum 0 and |n_j| <= 5, kept when the internal image
sum n_j e'_j (angles 4 pi j/5) lies in a disk of radius 1.2; physical radius <= 6. Centered, so its point group is of order 10.
Lattices: triangular (6) and square (4) patches of radius 4.5 (spacing 1). 40 trials per cell.
Methods:
  G-EXACT   ΩGEOMETRIA v0.2 symmetry(): bijective bottleneck matching about the centroid (certifies a global point group)
  G-ROBUST  the same test about a searched center (centroid, nearby points, bond midpoints, triangle centers), returning the
            order with the best match score (ties to the larger order), provided that at least 70 % of the points (all but the outer spacing) have a rotated partner within 0.2 of the smallest (5th-percentile)
            neighbor distance (with the median spacing, the sparse quasicrystal also passes orders 9 and 11)
  BOO       conventional baseline from condensed-matter physics: bond-orientational order psi_n = |<exp(i n theta)>| over
            nearest-neighbor bonds; the order is the smallest n in 3..12 with psi_n > 0.5 (multiples of the order also score high) (translation-invariant, local)
Conditions: clean; noise 5 % of spacing; 20 % of points deleted; 10 % outliers added; deleted and shifted off-center by half a
spacing (the center unknown).
"""
import math, itertools, numpy as np
from scipy.spatial import cKDTree
from omegageometria import symmetry
rng = np.random.default_rng(900)
def quasi():
    e = np.array([(math.cos(2 * math.pi * j / 5), math.sin(2 * math.pi * j / 5)) for j in range(5)])
    ei = np.array([(math.cos(4 * math.pi * j / 5), math.sin(4 * math.pi * j / 5)) for j in range(5)])
    P = []
    for n in itertools.product(range(-5, 6), repeat=4):
        n5 = list(n) + [-sum(n)]
        if abs(n5[4]) > 5: continue
        v = np.array(n5) @ e; w = np.array(n5) @ ei
        if np.hypot(*w) <= 1.2 and np.hypot(*v) <= 6.0: P.append(v)
    P = np.unique(np.round(np.array(P), 9), axis=0); return P
def tri():
    return np.array([(i + j / 2, j * 3 ** .5 / 2) for i in range(-8, 9) for j in range(-8, 9) if (i + j / 2) ** 2 + 0.75 * j * j <= 4.5 ** 2])
def sqr():
    return np.array([(i, j) for i in range(-5, 6) for j in range(-5, 6) if i * i + j * j <= 4.5 ** 2])
def spacing(P): return np.median(cKDTree(P).query(P, 2)[0][:, 1])
def robust(P, frac=0.7, tol=0.2, maxn=12):
    tr = cKDTree(P); nn = cKDTree(P).query(P, 2)[0][:, 1]; s = np.percentile(nn, 5); c0 = P.mean(0)
    near = P[np.hypot(*(P - c0).T) <= 1.5 * np.median(nn)]
    mids = [(a + b) / 2 for a, b in itertools.combinations(near, 2) if np.hypot(*(a - b)) <= 1.1 * np.median(nn)]
    tris = [(a + b + c) / 3 for a, b, c in itertools.combinations(near, 3) if max(np.hypot(*(a - b)), np.hypot(*(b - c)), np.hypot(*(a - c))) <= 1.1 * np.median(nn)]
    centers = [c0] + list(near) + mids + tris
    score = {}
    for n in range(3, maxn + 1):
        c, si = math.cos(2 * math.pi / n), math.sin(2 * math.pi / n); Rm = np.array([[c, si], [-si, c]]); sc = 0
        for z in centers:
            Q = P - z; inner = np.hypot(*Q.T) <= np.max(np.hypot(*Q.T)) - np.median(nn)
            sc = max(sc, np.mean(tr.query(Q[inner] @ Rm + z)[0] < tol * s))
        score[n] = sc
    top = max(score.values())
    if top < frac: return 1
    return max(n for n, v in score.items() if v >= top - 1e-9)
def boo(P, thr=0.5):
    tr = cKDTree(P); s = spacing(P); pairs = tr.query_pairs(1.25 * s, output_type='ndarray')
    if len(pairs) == 0: return 1
    v = P[pairs[:, 1]] - P[pairs[:, 0]]; v = np.vstack([v, -v]); th = np.arctan2(v[:, 1], v[:, 0])
    for n in range(3, 13):
        if abs(np.mean(np.exp(1j * n * th))) > thr: return n
    return 1
pats = {'quasicrystal (10)': (quasi, 10), 'triangular (6)': (tri, 6), 'square (4)': (sqr, 4)}
conds = ['clean', 'noise 5 %', 'delete 20 %', 'outliers 10 %', 'delete 20 % + off-center']
tab = {}
for name, (g, truth) in pats.items():
    P0 = g(); s0 = spacing(P0)
    print('%s: %d points' % (name, len(P0)))
    for cnd in conds:
        hit = {'G-EXACT': 0, 'G-ROBUST': 0, 'BOO': 0}
        for _ in range(40):
            P = P0.copy()
            if cnd == 'noise 5 %': P = P + rng.normal(0, 0.05 * s0, P.shape)
            if cnd.startswith('delete'): P = P[rng.random(len(P)) > 0.2]
            if cnd == 'outliers 10 %': P = np.vstack([P, rng.uniform(-4.5, 4.5, (len(P) // 10, 2))])
            if cnd.endswith('off-center'): P = P[np.hypot(*(P - [0.5 * s0, 0]).T) <= 4.0]
            hit['G-EXACT'] += symmetry(P)[0] == truth; hit['G-ROBUST'] += robust(P) == truth; hit['BOO'] += boo(P) == truth
        tab[(name, cnd)] = {k: v / 40 for k, v in hit.items()}
        print('   %-26s G-EXACT %4.0f %%  G-ROBUST %4.0f %%  BOO %4.0f %%' % (cnd, 100 * hit['G-EXACT'] / 40, 100 * hit['G-ROBUST'] / 40, 100 * hit['BOO'] / 40), flush=True)
ok = all(tab[(n, 'clean')]['G-EXACT'] == 1 for n in pats)
print('PASS' if ok else 'FAIL', 'C2: exact certification on clean patterns; robustness table computed')
