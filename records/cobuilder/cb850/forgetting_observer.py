#!/usr/bin/env python3
"""CB-850 (R63): the observer that forgets. Joint state (X, Y) on W_k x W_k, X uniform, Y at (0, 1), couplings as in CB-848/849.
Each step: apply the coupled map, then the observer forgets its fine digits (X is replaced by a uniform draw within its class mod 3).
F1 (D) the joint entropy never decreases: the map is a bijection, forgetting is an average over classes (doubly stochastic).
F2 (X) it rises for at most 4 steps and is then constant: the arrow of time is a short transient, not a permanent drift.
F3 (D, given F2) once the entropy is constant, forgetting acts trivially (equality in the averaging), so the evolution is a permutation
   again and every record is periodic: period 8 for weak coupling (the depth-1 clock), 40 for unit and pair (the factor 5).
F4 (X) the entropy gained depends on the coupling: weak 0 (k = 2) and 2 trits (k = 3); unit 2(k - 1) trits; pair 16(k - 1)/9 trits;
   none 0. Under unit coupling the gain equals all the fine digits of Y: the observer's forgetting is pumped into the observed.
F5 (X) after saturation the unit-coupling record lives wholly at depth 1 (it equals the coarse record of CB-849, max 2.281 bits, period 40);
   the weak record (max log2 9 bits) has no coarse part: the coarse observer reads the fine digits of the observed.
F6 (X) the record I(X;Y) is not monotone in time for any coupling: forgetting does not make a record permanent."""
import numpy as np, math, sys
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def H(p): p = p[p > 1e-15]; return float(-(p * np.log2(p)).sum())
def run(kind, m, T):
    n = m * m; a, b, c, d = np.meshgrid(*[np.arange(m)] * 4, indexing='ij')
    h1 = {'none': 0 * b, 'weak': 3 * b * d, 'unit': b * d}.get(kind); h2 = h1
    if kind == 'pair': h1 = (b - d) ** 4; h2 = -h1
    perm = (((b * m + (a + b + h1) % m) * n) + d * m + (c + d + h2) % m).ravel()
    assert np.unique(perm).size == n * n
    cls = np.array([(x % 3) * 3 + (y % 3) for x in range(m) for y in range(m)])
    P = np.zeros((n, n)); P[:, 1] = 1 / n
    out = []
    for t in range(T):
        Mc = np.zeros((9, n)); np.add.at(Mc, cls, P)
        Mcc = np.zeros((9, 9)); np.add.at(Mcc.T, cls, Mc.T)
        Hj = H(P.ravel())
        out.append((Hj, H(P.sum(1)) + H(P.sum(0)) - Hj, H(Mcc.sum(1)) + H(Mcc.sum(0)) - H(Mcc.ravel())))
        Q = np.zeros(n * n); Q[perm] = P.ravel(); P = Q.reshape(n, n)
        Mc = np.zeros((9, n)); np.add.at(Mc, cls, P); P = Mc[cls] / (n // 9)
    return np.array(out)
R = {}
for m in (9, 27):
    for k in ('none', 'weak', 'unit', 'pair'):
        o = run(k, m, 320); Hj, I, Icc = o.T
        sat = next(t for t in range(320) if abs(Hj[t] - Hj[-1]) < 1e-9)
        tail = I[200:]; per = next((p for p in range(1, 100) if np.allclose(tail[p:], tail[:-p], atol=1e-9)), None)
        gain = (Hj[-1] - Hj[0]) / math.log2(3)
        R[(k, m)] = dict(mono=bool(np.all(np.diff(Hj) > -1e-9)), sat=sat, gain=gain, per=per, Imax=tail.max(), Iccmax=Icc[200:].max(),
                         coarse=bool(np.allclose(Icc[200:], tail)), Imono=bool(np.all(np.diff(I) <= 1e-9)))
        print('   m %2d %-4s entropy gain %.4f trits, constant from t = %d | late record period %s, max %.3f bits, coarse part max %.3f, wholly coarse %s'
              % (m, k, gain, sat, per, tail.max(), Icc[200:].max(), R[(k, m)]['coarse']))
check('F1 the joint entropy never decreases (all couplings, m = 9, 27)', all(r['mono'] for r in R.values()))
check('F2 it is constant from t = 4 at the latest', all(r['sat'] <= 4 for r in R.values()), [r['sat'] for r in R.values()])
check('F3 after saturation the record is periodic: 8 (weak), 40 (unit, pair)',
      all(R[('weak', m)]['per'] == 8 and R[('unit', m)]['per'] == 40 and R[('pair', m)]['per'] == 40 for m in (9, 27)))
want = {('none', 9): 0, ('none', 27): 0, ('weak', 9): 0, ('weak', 27): 2, ('unit', 9): 2, ('unit', 27): 4, ('pair', 9): 16 / 9, ('pair', 27): 32 / 9}
check('F4 entropy gain in trits: none 0; weak 0, 2; unit 2(k - 1); pair 16(k - 1)/9', all(abs(R[key]['gain'] - w) < 1e-6 for key, w in want.items()))
check('F5 late unit record wholly coarse (max 2.281); late weak record max log2 9 with no coarse part',
      all(R[('unit', m)]['coarse'] and abs(R[('unit', m)]['Imax'] - 2.281) < 1e-3 and abs(R[('weak', m)]['Imax'] - math.log2(9)) < 1e-6 and R[('weak', m)]['Iccmax'] < 1e-9 for m in (9, 27)))
check('F6 the record is not monotone for any coupling', not any(R[(k, m)]['Imono'] for k in ('weak', 'unit', 'pair') for m in (9, 27)))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
