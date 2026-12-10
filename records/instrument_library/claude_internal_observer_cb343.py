#!/usr/bin/env python3
"""CB-343 (Claude, 10 December 2026): independent examination and extension of CB-341 (the internal observer).

Standard library only. Exact integer arithmetic.

  A  CB-341 re-derived. F(a,b,u,v) = (b, a+b, v, u+a) mod 3^k is reversible; from blank memory the memory at
     phase t is m_t = K_t x_0 with K_t = sum_{s<t} J^(t-1-s) D A^s; the conjugacy z = m - Cx gives (Ax, Jz).
     The fraction of phases with K_t invertible is 5/8 at depths 1, 2, 3 (counted, and lifted mod 3).
  B  The information profile phase by phase, and the observer that does not know the phase.
  C  Better observers. Every reversible linear coupling (x, m) -> (Ax, Bm + Dx) over F3, B invertible
     (48 x 81 = 3,888 couplings). The joint period is lcm(ord A, ord B) or three times it (a non-split extension
     keeps the memory from returning blank with the environment); at the joint period the memory is blank, so
     phase 0 is always blind. Census of the fraction of phases with full knowledge; the best couplings keep
     full knowledge at every phase but 0.
  D  The lift: if K_t is invertible mod 3 it is invertible mod 3^k, so every fraction found over F3 holds at
     every depth (checked at depth 2 for the best couplings).

    python3 claude_internal_observer_cb343.py
"""
import itertools, json, math, sys
from fractions import Fraction

checks = 0
def ck(c, msg):
    global checks
    if not c:
        print('FAIL:', msg); sys.exit(1)
    checks += 1

def mm(X, Y, m): return [[sum(X[i][k] * Y[k][j] for k in range(2)) % m for j in range(2)] for i in range(2)]
def ma(X, Y, m): return [[(X[i][j] + Y[i][j]) % m for j in range(2)] for i in range(2)]
def mv(X, v, m): return tuple(sum(X[i][k] * v[k] for k in range(2)) % m for i in range(2))
I2 = [[1, 0], [0, 1]]
A = [[0, 1], [1, 1]]; J = [[0, 1], [1, 0]]; D0 = [[0, 0], [1, 0]]; C = [[-1, 1], [1, 0]]
det = lambda X, m: (X[0][0] * X[1][1] - X[0][1] * X[1][0]) % m
def order(X, m):
    Y, k = X, 1
    while Y != [[1 % m, 0], [0, 1 % m]]: Y = mm(Y, X, m); k += 1
    return k

# ---------------------------------------------------------------- A: CB-341 re-derived
A_rows = {}
for k in (1, 2, 3):
    m = 3**k
    F = lambda s: (s[1], (s[0] + s[1]) % m, s[3], (s[2] + s[0]) % m)
    Finv = lambda s: ((s[1] - s[0]) % m, s[0], (s[3] - (s[1] - s[0])) % m, s[2])
    if k <= 2:
        for s in itertools.product(range(m), repeat=4):
            ck(Finv(F(s)) == s, 'A reversible')
    # conjugacy: D - C A = -J C  (so z' = J z)
    ck(ma(D0, [[(-x) % m for x in row] for row in mm(C, A, m)], m) == [[(-x) % m for x in row] for row in mm(J, C, m)], 'A conjugacy z = m - Cx gives (Ax, Jz)')
    P = order(A, m)
    K = [[0, 0], [0, 0]]; Apow = I2; full = 0; profile = []
    for t in range(P):
        if t > 0:
            K = ma(mm(J, K, m), mm(D0, Apow, m), m); Apow = mm(Apow, A, m)
        # check K_t against direct simulation on two basis inputs
        for e in ((1, 0), (0, 1)):
            s = (e[0], e[1], 0, 0)
            for _ in range(t): s = F(s)
            ck((s[2], s[3]) == mv(K, e, m), 'A m_t = K_t x_0')
        inv = det(K, 3) != 0
        full += inv
        imgs = len({mv(K, x, m) for x in itertools.product(range(m), repeat=2)})
        profile.append(round(math.log2(imgs), 4))
    A_rows[k] = {'period': P, 'full_phases': full, 'fraction': str(Fraction(full, P)), 'bits_by_phase': profile if k == 1 else profile[:9] + ['…']}
    ck(Fraction(full, P) == Fraction(5, 8), 'A 5/8 of phases give full knowledge')

# ---------------------------------------------------------------- B: an observer that does not know the phase
m = 9; P = order(A, m)
F = lambda s: (s[1], (s[0] + s[1]) % m, s[3], (s[2] + s[0]) % m)
joint = {}
for x in itertools.product(range(m), repeat=2):
    s = (x[0], x[1], 0, 0)
    for t in range(P):
        joint.setdefault((s[2], s[3]), []).append((t, x)); s = F(s)
tot = P * 81
H_x_given_m = 0.0
for mval, lst in joint.items():
    cnt = {}
    for t, x in lst: cnt[x] = cnt.get(x, 0) + 1
    w = len(lst) / tot
    H_x_given_m += w * -sum(c / len(lst) * math.log2(c / len(lst)) for c in cnt.values())
B = {'phase_known_full_fraction': '15/24', 'phase_unknown_bits_about_x0': round(math.log2(81) - H_x_given_m, 4), 'of': round(math.log2(81), 4)}
ck(0 < B['phase_unknown_bits_about_x0'] < math.log2(81), 'B without the phase the memory tells something but not everything')

# ---------------------------------------------------------------- C: every reversible linear coupling over F3
m = 3
mats = [[[a, b], [c, d]] for a, b, c, d in itertools.product(range(3), repeat=4)]
GL = [X for X in mats if det(X, 3)]
ck(len(GL) == 48, 'C |GL2(F3)| = 48')
hist = {}; best = []; longer = [0, 0]
for Bm in GL:
    for Dm in mats:
        L = math.lcm(order(A, 3), order(Bm, 3))
        K = [[0, 0], [0, 0]]; Apow = I2; Bpow = I2; invs = []; t = 0
        while True:                      # the joint period: environment, memory map and memory all return
            invs.append(det(K, 3) != 0)
            K = ma(mm(Bm, K, 3), mm(Dm, Apow, 3), 3); Apow = mm(Apow, A, 3); Bpow = mm(Bpow, Bm, 3); t += 1
            if Apow == I2 and Bpow == I2 and K == [[0, 0], [0, 0]]: break
        P = t
        ck(P in (L, 3 * L), 'C the joint period is lcm(ord A, ord B) or three times it')
        longer[P == 3 * L] += 1
        fr = Fraction(sum(invs), P)
        hist[str(fr)] = hist.get(str(fr), 0) + 1
        if fr == Fraction(P - 1, P) and P > 1: best.append((Bm, Dm, P))
ck(hist.get('5/8', 0) > 0, 'C the CB-341 coupling is in the census')
ck(len(best) > 0, 'C some couplings keep full knowledge at every phase but 0')
# ---------------------------------------------------------------- D: the lift to depth 2 for the best couplings
for Bm, Dm, P in best[:20]:
    K = [[0, 0], [0, 0]]; Apow = I2; Bpow = I2; full = 0; t = 0
    while True:
        full += det(K, 3) != 0 and len({mv(K, x, 9) for x in itertools.product(range(9), repeat=2)}) == 81
        K = ma(mm(Bm, K, 9), mm(Dm, Apow, 9), 9); Apow = mm(Apow, A, 9); Bpow = mm(Bpow, Bm, 9); t += 1
        if Apow == I2 and Bpow == I2 and K == [[0, 0], [0, 0]]: break
    P9 = t
    ck(Fraction(full, P9) == Fraction(P - 1, P), 'D the fraction lifts unchanged to depth 2')
best_eg = best[0]
print(json.dumps({'checks': checks, 'A_cb341': A_rows, 'B_unknown_phase': B,
                  'C_coupling_census_fraction_counts': dict(sorted(hist.items(), key=lambda kv: Fraction(kv[0]))),
                  'C_best_couplings': len(best), 'C_joint_period_three_times_lcm': longer[1], 'C_joint_period_lcm': longer[0], 'C_best_example': {'B': best_eg[0], 'D': best_eg[1], 'period': best_eg[2]}}, indent=1))
print('CB-343 PASS (%d checks)' % checks)
