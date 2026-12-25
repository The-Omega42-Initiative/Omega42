#!/usr/bin/env python3
"""CB-867 (R89, remaining case): the eps b d record law W1 for j >= 1 at every depth, and ChatGPT ΩLEARNING II (b7463e67) recomputed.
Setting: X, Y primitive, D = X - Y = 3^j D' with D' primitive. In coordinates S = X + Y (primitive), D': D' -> A D' exactly, and
S -> A S + (eps/2)(s^2 - 3^(2j) v'^2) e2, record h = (eps/4)(s^2 - 3^(2j) v'^2). An S-digit at level L enters the records at level L; a
D'-digit at level L - 2j enters at level L. Two-speed lifting (all checks mod 3, eps = 1, 2):
T1 base: the S-only map S -> A S + (eps/2) s^2 e2 with records (eps/4) s^2 separates the eight primitive S mod 3, and each has a nonzero record.
T2 levels 1 to 2j - 1 (and every level when D is deeper): rank 2 of the S-only lifting rows (eps/2) s_t (J_t)_(row 2), J = [[0,1],[1,1 + eps s]].
T3 level 2j: for states equal below 2j, the digit-2j record difference is (eps/4)(2 s_t (Delta_t)_2 - (w2_t - w1_t)), with
   Delta_(t+1) = J_t Delta_t - (eps/2)(w2_t - w1_t) e2, Delta_0 = E, and w_t = v'_t^2 mod 3 (or 0 if D' is absent, that is D deeper).
   It vanishes for all t only if E = 0 and the two v'^2 patterns agree: D' is fixed up to sign, and its presence is seen.
T4 levels above 2j: rank 4 of the combined lifting, record digit (eps/2)(s_t (Delta_t)_2 - v'_t (A^t E_D)_2) with
   Delta_(t+1) = J_t Delta_t - eps v'_t (A^t E_D)_2 e2, for every primitive pair (S, D') mod 3.
Consequence (D): for 2j < k the class is S fixed, D' fixed up to sign modulo 3^(k - 2j), with 3^(2j) unseen lifts: 2 3^(2j) states; for
2j >= k, D is unseen and S is fixed: 3^(2(k - ceil(k/2))) states. With CB-866 this proves W1 and W2 at every depth.
L1 to L4 recompute ΩLEARNING II: the reversibility criterion (3 divides e), the three probes, the counts 6, 162, 4374 models and 54, 13122,
3188646 comparisons, 0, 108, 3888 nonlinear laws; the counterexample f + 3a(a - 1)."""
import itertools, sys
import numpy as np
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def rank3(M):
    M = [list(r) for r in M]; rk = 0
    for col in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][col] % 3), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = 1 if M[rk][col] % 3 == 1 else 2; M[rk] = [x * inv % 3 for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] % 3: f = M[i][col]; M[i] = [(x - f * y) % 3 for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
W = list(itertools.product(range(3), repeat=2)); P8 = [x for x in W if x != (0, 0)]
T = 96
half, quarter = 2, 1  # inverses of 2 and 4 mod 3
def Aorb(x):
    out = [x]
    for _ in range(T - 1): out.append((out[-1][1], (out[-1][0] + out[-1][1]) % 3))
    return out
ok1 = ok2 = ok3 = ok4 = True
for eps in (1, 2):
    def Sorb(S):
        out = [S]
        for _ in range(T - 1):
            a, s = out[-1]; out.append((s, (a + s + eps * half * s * s) % 3))
        return out
    hist = {S: tuple(eps * quarter * x[1] ** 2 % 3 for x in Sorb(S)) for S in P8}
    ok1 &= len(set(hist.values())) == 8 and all(any(h) for h in hist.values())
    for S in P8:
        orb = Sorb(S); P = np.eye(2, dtype=int); rows = []
        for t in range(T):
            s = orb[t][1]; rows.append([int(eps * half * s * P[1][0] % 3), int(eps * half * s * P[1][1] % 3)])
            P = (np.array([[0, 1], [1, (1 + eps * s) % 3]]) @ P) % 3
        ok2 &= rank3(rows) == 2
        opts = [None] + P8
        for D1 in opts:
            for D2 in opts:
                w1 = [0] * T if D1 is None else [x[1] ** 2 % 3 for x in Aorb(D1)]
                w2 = [0] * T if D2 is None else [x[1] ** 2 % 3 for x in Aorb(D2)]
                same_pattern = w1 == w2
                for E in W:
                    Dl = np.array(E); zero = True
                    for t in range(T):
                        s = orb[t][1]; dw = (w2[t] - w1[t]) % 3
                        r = eps * quarter * (2 * s * Dl[1] - dw) % 3
                        if r: zero = False; break
                        Dl = (np.array([[0, 1], [1, (1 + eps * s) % 3]]) @ Dl - np.array([0, eps * half * dw])) % 3
                    if zero: ok3 &= E == (0, 0) and same_pattern
        for Dp in P8:
            dorb = Aorb(Dp); rows = []
            for col in range(4):
                E = np.zeros(4, dtype=int); E[col] = 1
                Dl = E[:2].copy(); ED = (int(E[2]), int(E[3])); r = []
                for t in range(T):
                    s = orb[t][1]; v = dorb[t][1]; AtE = ED
                    r.append(int(eps * half * (s * Dl[1] - v * AtE[1]) % 3))
                    Dl = (np.array([[0, 1], [1, (1 + eps * s) % 3]]) @ Dl - np.array([0, eps * v * AtE[1]])) % 3
                    ED = (ED[1], (ED[0] + ED[1]) % 3)
                rows.append(r)
            ok4 &= rank3([list(x) for x in zip(*rows)]) == 4
    # T3 also requires that the v'^2 pattern identifies D' up to sign: check
    pats = {}
    for D in P8: pats.setdefault(tuple(x[1] ** 2 % 3 for x in Aorb(D)), set()).add(D)
    ok3 &= all(len(c) == 2 and all(((-d[0]) % 3, (-d[1]) % 3) in c for d in c) for c in pats.values())
check('T1 base: the S-only system separates the eight primitive S mod 3, each with a nonzero record (eps = 1, 2)', ok1)
check('T2 S-only lifting has rank 2 for every primitive S (levels below 2j, and every level when D is deeper)', ok2)
check('T3 level 2j: a vanishing digit-2j difference forces E = 0 and equal v\'^2 patterns, which fix D\' up to sign (or its absence)', ok3)
check('T4 levels above 2j: combined lifting rank 4 for every primitive pair (S, D\') mod 3', ok4)
okL = True; models = []; comps = []; nonlin = []
for k in (1, 2, 3):
    m = 3 ** k
    for c in range(m):
        for e in range(m):
            perm_all = all(len({(c * a + e * a * b) % m for a in range(m)}) == m for b in range(m))
            okL &= (perm_all == (c % 3 != 0 and e % 3 == 0)) if c % 3 else True
    fam = [(c, d, e) for c in range(m) if c % 3 for d in range(m) for e in range(0, m, 3)]
    models.append(len(fam)); comps.append(len(fam) * m * m); nonlin.append(sum(1 for f in fam if f[2]))
    for c, d, e in fam:
        f = lambda a, b: (c * a + d * b + e * a * b) % m
        okL &= (f(1, 0), f(0, 1), (f(1, 1) - f(1, 0) - f(0, 1)) % m) == (c, d, e)
check('L1 the recurrence (a, b) -> (b, ca + db + eab) is a permutation for every b exactly when 3 divides e (c a unit), k = 1 to 3', okL)
check('L2 three probes recover (c, d, e); models 6, 162, 4374; comparisons 54, 13122, 3188646; nonlinear laws 0, 108, 3888', models == [6, 162, 4374] and comps == [54, 13122, 3188646] and nonlin == [0, 108, 3888], (models, comps, nonlin))
ok3b = True
for k in (2, 3):
    m = 3 ** k
    for c, d, e in [(1, 0, 0), (2, 5, 3), (4, 1, 6)]:
        f = lambda a, b: (c * a + d * b + e * a * b) % m; g = lambda a, b: (f(a, b) + 3 * a * (a - 1)) % m
        ok3b &= all(f(*p) == g(*p) for p in [(1, 0), (0, 1), (1, 1)]) and f(2, 0) != g(2, 0)
        ok3b &= all(len({g(a, b) for a in range(m)}) == m for b in range(m))
check('L3 the counterexample f + 3a(a - 1) agrees on the three probes, is reversible, and differs at a = 2 (k = 2, 3)', ok3b)
check('L4 three scalar queries are needed for k >= 2: 2m^3/9 > m^2 laws', all(2 * (3 ** k) ** 3 // 9 > (3 ** k) ** 2 for k in (2, 3, 4)))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
