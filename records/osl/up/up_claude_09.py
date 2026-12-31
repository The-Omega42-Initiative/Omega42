"""ΩUP-C09 (Claude): the tribonacci-symmetric sector of ChatGPT's combined functional.

The native spatial law T3 = [[0,1,0],[0,0,1],[1,1,1]] acts linearly on AG(3,3): it fixes 0 and has two 13-cycles on the
26 nonzero points. A configuration on which T3 acts as an isometry with the same cycle structure, realised as the rotation
R_k by 2 pi k / 13 about the z-axis (k = 1..6; k and 13 - k are mirror images), is fixed by the seeds of the two cycles:
x_v = (r1, 0, h1), x_w = (r2 cos phi, r2 sin phi, h2), x_0 = (0, 0, 0) before centring and normalisation (4 free
parameters). The C26 subsector (-T3 realised as a rotoreflection) is the case where the w-cycle is the image of the
v-cycle under z -> -z composed with the half-turn; it is tested separately. We minimise E in each sector, compute the
full 81-dimensional Hessian, the number of AGL(3,3) relabellings acting as isometries, and compare with the glassy
minimum of UP-C07 (0.7631378378)."""
import os, sys, numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import up_claude_07 as c7
T3 = np.array([[0, 1, 0], [0, 0, 1], [1, 1, 1]])
def orbit(v):
    o = [tuple(v)]
    while True:
        u = tuple(T3 @ np.array(o[-1]) % 3)
        if u == o[0]: return o
        o.append(u)
v0 = (1, 0, 0); Ov = orbit(v0)
w0 = next(p for p in c7.pts if any(p) and p not in Ov); Ow = orbit(w0)
assert len(Ov) == 13 and len(Ow) == 13 and set(Ov) | set(Ow) | {(0, 0, 0)} == set(c7.pts)
neg_in_other = tuple((-np.array(v0)) % 3) in Ow                      # -v lies in the other cycle: the C26 subsector exists
def Rz(t): return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])
def build(q, k, c26=False):
    th = 2 * np.pi * k / 13; X = np.zeros((27, 3))
    if c26:                                   # w-cycle = image of the v-cycle under the point reflection x -> -x
        r1, h1 = q; xv = np.array([r1, 0, h1])
        for j, p in enumerate(Ov):
            X[c7.ix[p]] = Rz(j * th) @ xv; X[c7.ix[tuple((-np.array(p)) % 3)]] = -(Rz(j * th) @ xv)
    else:
        r1, h1, r2, phi, h2 = q; xv = np.array([r1, 0, h1]); xw = np.array([r2 * np.cos(phi), r2 * np.sin(phi), h2])
        for j, p in enumerate(Ov): X[c7.ix[p]] = Rz(j * th) @ xv
        for j, p in enumerate(Ow): X[c7.ix[p]] = Rz(j * th) @ xw
    return c7.norm(X.ravel())
def Es(q, k, c26=False):
    X = build(q, k, c26); ds = np.sum((X[c7.I] - X[c7.Jx]) ** 2, 1)
    return 1e3 if ds.min() <= 1e-12 else c7.energy(X)
def check_symmetry(X, k):                     # T3 relabelling must act as an isometry (positive control of the construction)
    g = np.array([c7.ix[tuple(T3 @ np.array(p) % 3)] for p in c7.pts]); D = np.sum((X[:, None] - X[None]) ** 2, 2)
    return np.abs(D[g][:, g] - D).max() < 1e-9
if __name__ == "__main__":
    full = '--full' in sys.argv                # default: k = 1, 2, 3 (C13) and 1, 2 (C26); --full: all six, 40 starts
    rng = np.random.default_rng(9); rows = []
    for c26 in (False, True):
        for k in (range(1, 7) if full else ((1, 2, 3) if not c26 else (1, 2))):
            best = None
            for _ in range((40 if full else 15) if not c26 else 12):
                q0 = rng.normal(size=2 if c26 else 5)
                r = minimize(Es, q0, args=(k, c26), method='Nelder-Mead', options={'xatol': 1e-11, 'fatol': 1e-15, 'maxiter': 40000})
                if best is None or r.fun < best.fun: best = r
            X = build(best.x, k, c26); inn = c7.hess_inertia(X)
            rows.append((('C26' if c26 else 'C13'), k, c7.energy(X), inn[:3], c7.symmetry(X), check_symmetry(X, k), float(np.linalg.eigvalsh(X.T @ X).min()), inn[3][:3]))
    # negative control: a random configuration is not T3-symmetric
    neg = not check_symmetry(c7.norm(rng.normal(size=81)), 1)
    print('cycles of T3: %d + %d + 1; -v in the other cycle: %s; negative control (random not symmetric): %s' % (len(Ov), len(Ow), neg_in_other, neg))
    for s, k, e, i3, sym, ok, gmin, low in rows:
        print('%s k=%d  E = %.10f  inertia %s  AGL isometries %d  T3 isometry %s  smallest Gram eigenvalue %.4f  lowest Hessian %s' % (s, k, e, i3, sym, ok, gmin, np.round(low, 6).tolist()))
    bestrow = min(rows, key=lambda r_: r_[2]); stable = [r_ for r_ in rows if r_[3][1] == 0]
    e_of = {(r_[0], r_[1]): r_[2] for r_ in rows}
    frob = abs(e_of[('C13', 1)] - e_of[('C13', 3)]) < 1e-8 and abs(e_of[('C13', 1)] - e_of[('C13', 2)]) > 1e-4
    print('Frobenius classes: k and 3k mod 13 give the same sector energy (k = 1, 3), k = 2 differs: %s' % frob)
    print('UP-C09 summary | sectors %d | locally stable sectors %d | lowest %s k=%d E=%.10f | below glassy minimum 0.7631378378: %s | all T3-isometric: %s' % (
        len(rows), len(stable), bestrow[0], bestrow[1], bestrow[2], bestrow[2] < 0.7631378378 - 1e-9, all(r_[5] for r_ in rows) and neg))
