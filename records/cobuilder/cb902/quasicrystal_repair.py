"""CB-902 Part C: vacancy repair in a fivefold quasicrystal (a harder problem).
Truth: the cut-and-project set {sum n_j e_j : n in Z^5, sum n = 0, |internal| <= 1.3, |physical| <= 9}, e_j at angles 2 pi j/5,
internal e'_j at 4 pi j/5. The observed patch is rotated by an unknown angle, scaled by an unknown factor, has a fraction of its
points deleted and Gaussian noise added (as a fraction of the shortest bond).
LENS (ΩGEOMETRIA + ΩCOMPLETION):
  1 geometry: bond-orientational order identifies order 10 (contained, Z[zeta5]); its phase gives the rotation mod 36 deg, the
    shortest bond gives the scale (the shortest projected bond of the lattice is 2 sin(36 deg) = 1.1756)
  2 lift: breadth-first over neighbor pairs; each pair difference is matched to the unique short lattice vector delta (sum 0,
    entries in -2..2) whose physical image is within tolerance (one third of the least separation of those images); inconsistent lifts are counted (typed contradiction)
  3 window: the smallest disk containing the internal images of the lifted points (exact, Welzl's algorithm)
  4 completion, typed: a lattice point inside the convex hull of the observed points with no observed point nearby is
    CERTIFIED vacant when its internal image lies in the convex hull of the observed internal images (any convex window
    containing the observations contains it), and a CANDIDATE when it lies only in the smallest enclosing disk (which can
    protrude beyond the true window)
BASELINE (local motif): for each observed point and each of the 20 short bond vectors, the target position is predicted vacant
  when no observed point is near it, no observed point is closer than 0.8 of the shortest bond, and at least 3 observed points
  sit at short-bond distances from it.
Scored against the true deleted points inside the convex hull of the observed points: recall, precision; 20 trials per cell; default_rng(902).
"""
import math, itertools, numpy as np
from scipy.spatial import cKDTree
from scipy.spatial import Delaunay
from collections import deque
e = np.array([(math.cos(2 * math.pi * j / 5), math.sin(2 * math.pi * j / 5)) for j in range(5)])
ei = np.array([(math.cos(4 * math.pi * j / 5), math.sin(4 * math.pi * j / 5)) for j in range(5)])
RW, RP, B = 1.3, 9.0, 8
def rot(a): return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
def truth():
    pts = []
    for n in itertools.product(range(-B, B + 1), repeat=4):
        n5 = np.array(list(n) + [-sum(n)])
        if abs(n5[4]) > B: continue
        if np.hypot(*(n5 @ ei)) <= RW and np.hypot(*(n5 @ e)) <= RP: pts.append(n5 @ e)
    return np.array(pts)
TRUE = truth()
DELTAS = [np.array(d) for d in itertools.product(range(-2, 3), repeat=5) if sum(d) == 0 and any(d)]
DELTAS = [d for d in DELTAS if np.hypot(*(d @ e)) <= 2.2 and np.hypot(*(d @ ei)) <= 2 * RW]
DPHYS = np.array([d @ e for d in DELTAS])
# uniqueness of the physical images of the candidate deltas
sep = min(np.hypot(*(DPHYS[i] - DPHYS[j])) for i in range(len(DPHYS)) for j in range(i + 1, len(DPHYS)))
SHORT = 2 * math.sin(math.pi / 5)
def lens(Pobs, tol=None):
    # 1 geometry
    tol = sep / 3 if tol is None else tol
    tr = cKDTree(Pobs); nn = tr.query(Pobs, 2)[0][:, 1]; p10 = np.percentile(nn, 10)
    s_short = np.median(nn[nn < 1.3 * p10])   # the short-bond cluster (short and long bonds differ by the factor phi)
    scale = s_short / SHORT
    pairs = tr.query_pairs(1.3 * s_short, output_type='ndarray')
    v = Pobs[pairs[:, 1]] - Pobs[pairs[:, 0]]; v = np.vstack([v, -v]); th = np.arctan2(v[:, 1], v[:, 0])
    ang = np.angle(np.mean(np.exp(10j * th))) / 10
    # the lattice's bonds have phase 18 deg mod 36 deg; any multiple of 36 deg is a symmetry of the bond set and the lattice
    Q = (Pobs @ rot(math.pi / 10 - ang).T) / scale
    L, conflicts, root = lift(Q, tol)
    origin = Q[root]   # lifts are relative to the root point; physical images must be shifted back
    # 3 window
    known = [i for i in range(len(Q)) if L[i] is not None]
    if len(known) < 4: return None   # typed: insufficient (too few lifted points to bound a window)
    W = np.array([L[i] @ ei for i in known]); X = np.array([L[i] @ e for i in known])
    cw, rw = min_enclosing_circle(W)
    # 4 completion
    center = Q.mean(0); Rr = np.max(np.hypot(*(Q - center).T)) - 1.0
    region = Delaunay(Q)   # physical region: the convex hull of the observed points (it lies inside the sampled patch)
    root = np.array(L[known[0]]); lo = np.min([L[i] for i in known], 0) - 3; hi = np.max([L[i] for i in known], 0) + 3
    hull = Delaunay(W)
    preds, cert = [], []
    rng_ = [range(lo[j], hi[j] + 1) for j in range(4)]
    for n in itertools.product(*rng_):
        n5 = np.array(list(n) + [-sum(n)])
        if not (lo[4] <= n5[4] <= hi[4]): continue
        w = n5 @ ei; x = n5 @ e + origin
        if np.hypot(*(w - cw)) <= rw + 1e-6 and region.find_simplex(x) >= 0:
            preds.append(x); cert.append(hull.find_simplex(w, tol=1e-9) >= 0)
    preds = np.array(preds); cert = np.array(cert)
    tq = cKDTree(Q); d, _ = tq.query(preds)
    empty = d > 0.3
    return preds[empty & cert], preds[empty], Q, center, Rr, conflicts, len(known) / len(Q)
def _circ2(a, b): c = (a + b) / 2; return c, np.hypot(*(a - c))
def _circ3(a, b, c):
    ax, ay = a; bx, by = b; cx, cy = c; d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-14: return None
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    o = np.array([ux, uy]); return o, np.hypot(*(a - o))
def min_enclosing_circle(P, eps=1e-9):
    """exact smallest enclosing circle (Welzl, iterative form with a fixed shuffle)"""
    pts = [np.array(p) for p in P]; rs = np.random.default_rng(0); rs.shuffle(pts)
    inside = lambda c, r, p: np.hypot(*(p - c)) <= r + eps
    c, r = pts[0], 0.0
    for i in range(1, len(pts)):
        if inside(c, r, pts[i]): continue
        c, r = pts[i], 0.0
        for j in range(i):
            if inside(c, r, pts[j]): continue
            c, r = _circ2(pts[i], pts[j])
            for k in range(j):
                if inside(c, r, pts[k]): continue
                out = _circ3(pts[i], pts[j], pts[k])
                if out: c, r = out
    return c, r
def lift(Q, tol):
    tr = cKDTree(Q); n = len(Q); nn = tr.query(Q, 2)[0][:, 1]
    root = int(np.argmin(np.hypot(*(Q - Q.mean(0)).T)))
    L = [None] * n; L[root] = np.zeros(5, int); conflicts = 0; dq = deque([root])
    while dq:
        i = dq.popleft()
        for j in tr.query_ball_point(Q[i], 2.0):
            if j == i: continue
            dvec = Q[j] - Q[i]; k = np.argmin(np.hypot(*(DPHYS - dvec).T))
            if np.hypot(*(DPHYS[k] - dvec)) > tol: continue
            cand = L[i] + DELTAS[k]
            if L[j] is None: L[j] = cand; dq.append(j)
            elif not np.array_equal(L[j], cand): conflicts += 1
    return L, conflicts, root
def baseline(Q, tol=0.3):
    tr = cKDTree(Q); bonds = [d for d in DPHYS if abs(np.hypot(*d) - SHORT) < 1e-6]
    cands = []
    for p in Q:
        for b in bonds:
            c = p + b
            if tr.query(c)[0] < 0.8 * SHORT: continue
            dd = np.hypot(*(Q - c).T); sup = np.sum(np.abs(dd - SHORT) < tol)
            if sup >= 3: cands.append(c)
    if not cands: return np.zeros((0, 2))
    cands = np.array(cands); keep = []
    for c in cands:
        if all(np.hypot(*(c - k)) > 0.5 for k in keep): keep.append(c)
    return np.array(keep)
def score(pred, truth_vac, tol=0.3):
    if len(truth_vac) == 0: return None
    if len(pred) == 0: return 0.0, 1.0
    tp = sum(1 for t in truth_vac if np.min(np.hypot(*(pred - t).T)) < tol)
    fp = sum(1 for p in pred if np.min(np.hypot(*(truth_vac - p).T)) >= tol)
    return tp / len(truth_vac), (len(pred) - fp) / len(pred)
if __name__ == '__main__':
    rng = np.random.default_rng(902)
    print('truth: %d points; %d candidate lattice vectors, minimum separation of their images %.3f' % (len(TRUE), len(DELTAS), sep))
    results = {}
    for dele in (0.1, 0.3, 0.5):
        for noise in (0.0, 0.02, 0.05):
            R = {'CERT': [], 'CAND': [], 'BASE': []}; conf = []; liftfrac = []; abst = 0
            for _ in range(20):
                keep = rng.random(len(TRUE)) > dele; obs = TRUE[keep] + rng.normal(0, noise * SHORT, (keep.sum(), 2))
                th0 = rng.uniform(0, 2 * math.pi); s0 = rng.uniform(0.5, 2.0)
                Pobs = s0 * obs @ rot(th0).T
                out = lens(Pobs)
                if out is None: abst += 1; continue
                cert, cand, Q, center, Rr, conflicts, lf = out
                # map truth into the lens frame: find the similarity transform from observed to Q (same point order)
                A, _, _, _ = np.linalg.lstsq(np.c_[obs, np.ones(len(obs))], Q, rcond=None)
                tv = np.c_[TRUE[~keep], np.ones((~keep).sum())] @ A
                region = Delaunay(Q); tv = tv[region.find_simplex(tv) >= 0]
                base = baseline(Q); base = base[region.find_simplex(base) >= 0] if len(base) else base
                for name, pr in (('CERT', cert), ('CAND', cand), ('BASE', base)):
                    sc = score(pr, tv)
                    if sc: R[name].append(sc)
                conf.append(conflicts); liftfrac.append(lf)
            results[(dele, noise)] = R
            fmt = lambda v: 'recall %.3f precision %.3f' % (np.mean([a for a, b in v]), np.mean([b for a, b in v]))
            print('deleted %2d %%, noise %d %%: CERTIFIED %s | CANDIDATE %s | BASELINE %s | lifted %.1f %%, abstained %d/20' % (
                100 * dele, 100 * noise, fmt(R['CERT']), fmt(R['CAND']), fmt(R['BASE']), 100 * np.mean(liftfrac), abst), flush=True)
