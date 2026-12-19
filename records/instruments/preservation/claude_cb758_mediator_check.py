#!/usr/bin/env python3
"""CB-758 addendum: independent check of ChatGPT's shared quantum mediator sign theorem
(records/cobuilder/2026-12-19_chatgpt_shared_quantum_mediator.md) and of the CB-756 correction. NumPy.
Run: python3 claude_cb758_mediator_check.py"""
import sys
import numpy as np
res = []
def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))
def lower(s, lam, Dl):                       # the lower eigenvalue of H_g restricted to frozen d1 + d2 = s, by diagonalisation
    return np.linalg.eigvalsh(np.array([[0.0, lam * s], [lam * s, Dl]]))[0]
f = lambda s, lam, Dl: Dl / 2 - np.sqrt((Dl / 2) ** 2 + lam ** 2 * s ** 2)
rng = np.random.default_rng(758)
ok = all(abs(lower(s, lam, Dl) - f(s, lam, Dl)) < 1e-12 for s in (-2, -1, 0, 1, 2) for lam in (.25, .5, 1, 2, 4) for Dl in (.5, 2, 7))
check('f(s) = Delta/2 - sqrt((Delta/2)^2 + lambda^2 s^2) is the lower eigenvalue', ok)
C = lambda d1, d2, lam, Dl: f(d1 + d2, lam, Dl) - f(d1, lam, Dl) - f(d2, lam, Dl) + f(0, lam, Dl)
ok_pm = all((C(a, b, lam, 2) < 0) == (a * b > 0) and (C(a, b, lam, 2) > 0) == (a * b < 0)
            for a in (-1, 1) for b in (-1, 1) for lam in (.25, .5, 1, 2, 4))
check('d in {+1, -1}: connected energy negative for same signs, positive for opposite (lambda .25 to 4, Delta 2)', ok_pm)
ok_real = True
for _ in range(20000):
    a, b = rng.uniform(-3, 3, 2); lam = rng.uniform(.05, 5); Dl = rng.uniform(.1, 5)
    c = C(a, b, lam, Dl)
    if abs(a * b) > 1e-6: ok_real &= np.sign(c) == -np.sign(a * b)
check('the sign law holds for real d1, d2 (20,000 random draws): sign C = -sign(d1 d2), by strict concavity of f', ok_real)
lam = 1e-3
ok_w = all(abs(C(a, b, lam, 2) - (-2 * lam ** 2 * a * b / 2)) < 1e-10 for a in (-1, 1) for b in (-1, 1))
check('weak coupling: C = -2 lambda^2 d1 d2 / Delta + O(lambda^4)', ok_w)
check('C(d, 0) = 0: no connected energy without a second source', all(abs(C(a, 0, l, 2)) < 1e-15 for a in (-1, 1) for l in (.5, 2)))
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
