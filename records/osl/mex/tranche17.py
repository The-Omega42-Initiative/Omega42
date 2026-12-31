"""MEX tranche 17 (Claude): check of ChatGPT's XXXIX (axis-free coherence, local stability of both native classes)
against the independent quotient Hessians of up_claude_12 (H(lambda) = H0 + lambda*HC)."""
import os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'up'))
import up_claude_12 as c12
out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'ACCEPT' if ok else 'DECLINE', ev))
lams = (0, .003, .01, .03, .05)
want = {1: ([-.0155092272, -.00495566736, .01966930559, .02540270728, .02540270728], [8, 2, 0, 0, 0]),
        2: ([-.02366302095, -.01310946111, -.00762662609, .00153689186, .01070040980], [16, 8, 4, 0, 0])}
got = {}
for k in (1, 2):
    X = c12.native(k); H0 = c12.quotient_hessian(X, 0.0); HC = c12.quotient_hessian(X, 1.0) - H0
    ev = [np.linalg.eigvalsh(H0 + l * HC) for l in lams]; got[k] = ([w[0] for w in ev], [int(sum(w < -1e-6)) for w in ev])
for k in (1, 2):
    rep('T17.%d' % k, 'XXXIX: class k = %d, smallest quotient eigenvalue and negative count at lambda = 0, 0.003, 0.01, 0.03, 0.05' % k,
        all(abs(a - b) < 1e-6 for a, b in zip(got[k][0], want[k][0])) and got[k][1] == want[k][1], 'mine %s, counts %s' % ([round(float(a), 8) for a in got[k][0]], got[k][1]))
for o in out: print(' | '.join(o))
print('TRANCHE 17: %d of %d ACCEPT, DECLINED %d' % (sum(o[2] == 'ACCEPT' for o in out), len(out), sum(o[2] == 'DECLINE' for o in out)))
