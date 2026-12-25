#!/usr/bin/env python3
"""CB-852 (R65): the forgetting observer at every depth. Setup of CB-850: X uniform, Y = (0, 1); each step the coupled map, then X is
redrawn within its class mod 3. Y's update depends on X only through b = b0 + 3 beta, beta the forgotten digits (fresh each step).
Decomposition (D): the joint entropy is H(X mod 3 class at t = 0) + H(fine digits of X) + H(Y_t | c0), with c0 the starting class of X
mod 3 (the coarse dynamics is a bijection of the nine classes, X's fine digits are fresh). The gain is the mean over c0 of H(Y_t | c0).
S1 (D) upper bound: H(Y_t | c0) <= 2(k - 1) trits (Y mod 3 is fixed by c0), so no coupling gains more than 2(k - 1) trits.
Lemma (D, 3-adic Hensel lifting): if eta = (Y_t - y)/3^l is a polynomial in the forgotten digits of the form g0 + J xi + 3 R(xi), with J of
   rank 2 mod 3, then eta is uniform mod 3^j for every j. Then Y_t is uniform on its class mod 3^l, at every depth.
S2 (D) the rank of J mod 3 along the coarse trajectory of each c0 (checked affine mod 3 on all xi in F_3^T):
   unit, level 1: rank 2 for all nine c0 exactly from T = 4; weak, level 2: rank 2 for all c0 from T = 2;
   pair, level 1: rank 2 for the eight non-synchronized c0 from T = 4; rank 0 for the synchronized class c0 = (0, 1) (X = Y mod 3).
   Consequences at every depth: unit gain 2(k - 1) from t = 4 exactly (the maximum of S1); weak gain 2(k - 2) from t = 2 (k >= 3; Y mod 9 is
   determined by c0); pair: the eight classes give 2(k - 1) from t = 4.
S3 (X) the exact per-class chain at k = 2 to 5 confirms S2 in every class.
S4 (D, X) the synchronized pair class: b - d = 0 mod 3 forever, so (b - d)^4 = 0 mod 81 and Y mod 81 is determined (gain 0 for k <= 4: D).
   For k >= 5 the forgotten digits enter at the fifth digit: the limiting gain is 2(k - 4) at k = 5, 6, 7 (X), approached geometrically and
   not reached in finite time (exact integer arithmetic: never uniform through 2000 steps at k = 5 and 6).
   Hence the CB-850 pair law 16(k - 1)/9 holds exactly for k <= 4 and fails from k = 5; the limiting pair gain is 2k - 8/3 for k = 4 to 7.
S5 (X) at k = 5 the one-period operator (period 216) of the fifth digit has eigenvalue 1 and eight eigenvalues of modulus 2.2552e-39:
   the slowest mode decays by 0.66234 per step (geometric mean)."""
import numpy as np, itertools, math, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def hY(kind, b, d):
    return {'weak': 3 * b * d, 'unit': b * d, 'pair': -((b - d) ** 4)}[kind]
def hX(kind, b, d):
    return {'weak': 0, 'unit': b * d, 'pair': (b - d) ** 4}[kind]
def coarse_traj(kind, c0, T):
    a, b = c0; c, d = 0, 1; out = []
    for t in range(T):
        out.append((a, b)); a, b, c, d = b, (a + b + hX(kind, b, d)) % 3, d, (c + d + hY(kind, b, d)) % 3
    return out
def Y_T(kind, c0, betas, M):
    c, d = 0, 1
    for (a0, b0), be in zip(coarse_traj(kind, c0, len(betas)), betas):
        c, d = d, (c + d + hY(kind, b0 + 3 * be, d)) % M
    return c, d
def rank3(J):
    J = [r[:] for r in J]; r = 0
    for col in range(len(J[0])):
        piv = next((i for i in range(r, len(J)) if J[i][col] % 3), None)
        if piv is None: continue
        J[r], J[piv] = J[piv], J[r]; inv = 1 if J[r][col] % 3 == 1 else 2; J[r] = [x * inv % 3 for x in J[r]]
        for i in range(len(J)):
            if i != r and J[i][col] % 3: f = J[i][col]; J[i] = [(x - f * y) % 3 for x, y in zip(J[i], J[r])]
        r += 1
    return r
classes = list(itertools.product(range(3), repeat=2)); M = 3 ** 7
def ranks(kind, lev, T):
    out = []; aff = True
    for c0 in classes:
        y0 = Y_T(kind, c0, [0] * T, M); cols = []
        for i in range(T):
            e = [0] * T; e[i] = 1; cols.append([((y - z) % M) // 3 ** lev % 3 for y, z in zip(Y_T(kind, c0, e, M), y0)])
        J = [[cols[i][r] for i in range(T)] for r in range(2)]
        for xi in itertools.product(range(3), repeat=T):
            dv = [(y - z) % M for y, z in zip(Y_T(kind, c0, list(xi), M), y0)]
            aff &= all(x % 3 ** lev == 0 for x in dv) and [x // 3 ** lev % 3 for x in dv] == [sum(J[r][i] * xi[i] for i in range(T)) % 3 for r in range(2)]
        out.append(rank3(J))
    return out, aff
RK = {(kind, T): ranks(kind, lev, T) for kind, lev in (('unit', 1), ('weak', 2), ('pair', 1)) for T in range(1, 8)}
for key in sorted(RK): print('   %-4s T = %d  ranks by c0 %s  affine mod 3 %s' % (key + RK[key]))
check('S2 all affine mod 3 (the lemma applies)', all(v[1] for v in RK.values()))
first = lambda kind, sel: next(T for T in range(1, 8) if all(RK[(kind, T)][0][i] == 2 for i in sel))
allc = range(9); nonsync = [i for i in range(9) if classes[i] != (0, 1)]
check('S2 unit: rank 2 for every class exactly from T = 4', first('unit', allc) == 4 and all(RK[('unit', T)][0] == [2] * 9 for T in range(4, 8)))
check('S2 weak (level 2): rank 2 for every class from T = 2', first('weak', allc) == 2 and all(RK[('weak', T)][0] == [2] * 9 for T in range(2, 8)))
check('S2 pair: rank 2 for the eight non-synchronized classes from T = 4; rank 0 for c0 = (0, 1) at every T',
      first('pair', nonsync) == 4 and all(RK[('pair', T)][0][classes.index((0, 1))] == 0 for T in range(1, 8)))
def per_class(kind, c0, k, T, track81=False):
    m = 3 ** k; n1 = 3 ** (k - 1); a0, b0 = c0
    ys = np.array([1], dtype=np.int64); ws = np.array([1.0]); out = []; det81 = True; be = np.arange(n1, dtype=np.int64)
    for t in range(T):
        out.append(float(-(ws * np.log2(ws)).sum() / math.log2(3)))
        if track81: det81 &= len(set((ys // m % 81 * 81 + ys % m % 81).tolist())) == 1
        c, d = ys // m, ys % m; d0 = int(d[0] % 3); b = (b0 + 3 * be)[None, :]
        nd = (c[:, None] + d[:, None] + hY(kind, b, d[:, None])) % m; ny = (np.broadcast_to(d[:, None], nd.shape) * m + nd).ravel()
        ys, inv = np.unique(ny, return_inverse=True); ws = np.bincount(inv, weights=np.broadcast_to((ws / n1)[:, None], nd.shape).ravel())
        a0, b0 = b0, (a0 + b0 + hX(kind, b0, d0)) % 3
    return np.array(out), det81
S3 = True; S1 = True
for kind in ('weak', 'unit', 'pair'):
    for k in (2, 3, 4, 5):
        G = {c0: per_class(kind, c0, k, 40)[0] for c0 in classes}
        S1 &= all(g.max() <= 2 * (k - 1) + 1e-9 for g in G.values())
        for c0, g in G.items():
            if kind == 'unit': S3 &= abs(g[4] - 2 * (k - 1)) < 1e-9 and abs(g[-1] - 2 * (k - 1)) < 1e-9
            if kind == 'weak': S3 &= abs(g[2:].min() - max(2 * (k - 2), 0)) < 1e-9 and abs(g.max() - max(2 * (k - 2), 0)) < 1e-9
            if kind == 'pair' and c0 != (0, 1): S3 &= abs(g[4] - 2 * (k - 1)) < 1e-9
            if kind == 'pair' and c0 == (0, 1) and k <= 4: S3 &= g.max() < 1e-9
        tot = np.mean([G[c0][-1] for c0 in classes])
        print('   %-4s k = %d  gain at t = 39: %.6f trits (x 9 = %.4f)' % (kind, k, tot, 9 * tot))
check('S1 no class ever exceeds 2(k - 1) trits (k = 2 to 5, all couplings)', S1)
check('S3 exact chain k = 2 to 5: unit 2(k - 1) in every class at t = 4; weak 2(k - 2) from t = 2; pair 2(k - 1) at t = 4 in the eight classes; synchronized class 0 for k <= 4', S3)
lim = {}; det = True
for k, T in ((5, 400), (6, 400), (7, 200)):
    g, d81 = per_class('pair', (0, 1), k, T, track81=(k <= 6)); lim[k] = g[-1]; det &= d81
    print('   synchronized pair class k = %d: H(Y | c0) at t = 10, 20, %d: %.8f, %.8f, %.8f' % (k, T - 1, g[10], g[20], g[-1]))
check('S4 synchronized class: Y mod 81 determined (k = 5, 6); limiting gain 2(k - 4) at k = 5, 6, 7', det and all(abs(lim[k] - 2 * (k - 4)) < 1e-6 for k in lim))
def never_uniform(k, Tmax):
    m = 3 ** k; n1 = 3 ** (k - 1); q = 3 ** (k - 4); Z = q * q
    s0 = (0, 1, 0, 1); traj = [s0]; s = s0
    while True:
        a0, b0, c, d = s; s = (b0, (a0 + b0) % 3, d, (c + d) % 81)
        if s == s0: break
        traj.append(s)
    P = len(traj); zz = np.arange(Z); zc, zd = zz // q, zz % q; be = np.arange(n1); prod = None; mats = []
    for t in range(Tmax):
        a0, b0, c, d = traj[t % P]; nx = traj[(t + 1) % P]
        C = (c + 81 * zc)[:, None]; D = (d + 81 * zd)[:, None]; b = b0 + 3 * be[None, :]
        nd = (C + D - (b - D) ** 4) % m; z2 = ((np.broadcast_to(D % m, nd.shape) - nx[2]) % m // 81) * q + ((nd - nx[3]) % m // 81)
        Mt = np.zeros((Z, Z), dtype=np.int64); np.add.at(Mt, (np.repeat(zz, n1), z2.ravel()), 1)
        if t < P: mats.append(Mt)
        prod = [int(x) for x in Mt[0]] if prod is None else list(np.array(prod, dtype=object).dot(Mt.astype(object)))
        if len(set(prod)) == 1: return False, P, mats
    return True, P, mats
nu5, P5, mats5 = never_uniform(5, 2000); nu6, P6, _ = never_uniform(6, 2000)
check('S4b the synchronized class is never exactly uniform: through 2000 steps at k = 5 and k = 6 (exact integers)', nu5 and nu6, 'periods %d, %d' % (P5, P6))
import mpmath
mpmath.mp.dps = 600
prod = np.eye(9, dtype=np.int64).astype(object)
for Mt in mats5: prod = prod.dot(Mt.astype(object))
A = mpmath.matrix([[mpmath.mpf(int(prod[i][j])) / mpmath.mpf(81) ** P5 for j in range(9)] for i in range(9)])
mods = sorted([abs(e) for e in mpmath.eig(A, left=False, right=False)], reverse=True)
rate = mods[1] ** (mpmath.mpf(1) / P5)
print('   k = 5 one-period eigenvalue moduli: %s' % [mpmath.nstr(x, 8) for x in mods])
check('S5 k = 5: eigenvalue 1 and eight of modulus 2.2552e-39 per period of 216; slowest decay 0.66234 per step',
      P5 == 216 and abs(mods[0] - 1) < 1e-30 and all(abs(x / mpmath.mpf('2.2551652e-39') - 1) < 1e-6 for x in mods[1:]) and abs(rate - mpmath.mpf('0.66234')) < 1e-5, mpmath.nstr(rate, 10))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
