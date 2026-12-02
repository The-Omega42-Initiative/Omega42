"""MEX tranche 16 (Claude): check of ChatGPT's XXXVII (recurrence projector) and XXXVIII (native symmetry stabilisation,
proposed BT-DZ-034), with the independent code of up_claude_09/11/12 (sector search, quotient Hessian, projector rebuilt
from my own T3 labelling). The fixed-axis penalty beta |(I - Pi)X|^2 has Hessian 2 beta on the centred transverse space;
the quotient-Hessian check below tests the stated block numbers."""
import os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'up'))
import up_claude_07 as c7, up_claude_12 as c12
out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'ACCEPT' if ok else 'DECLINE', ev))
want = {1: (.7650051647424276, 8, -.015509225846234119, .007754612923), 2: (.7668428647093638, 16, -.02366302416294351, .011831512081)}
got = {}
for k in (1, 2):
    X = c12.native(k); H0 = c12.quotient_hessian(X, 0.0); w = np.linalg.eigvalsh(H0); A = c12.projector(k)
    got[k] = (c7.energy(X), int(sum(w < -1e-6)), w[0], -w[0] / 2, A, X)
A1 = got[1][4]; rng = np.random.default_rng(16); v = rng.normal(size=81)
rep('T16.1', 'XXXVII: Pi_k is an orthogonal projector of rank 6 for k = 1..6, fixes the native phase, and moves a random vector (negative control)',
    all(np.linalg.norm(c12.projector(k) @ c12.projector(k) - c12.projector(k)) < 1e-10 and np.linalg.matrix_rank(c12.projector(k), tol=1e-9) == 6 for k in range(1, 7))
    and np.linalg.norm(A1 @ got[1][5].ravel() - got[1][5].ravel()) < 1e-12 and np.linalg.norm(v - A1 @ v) > 1, 'six projectors checked')
rep('T16.2', 'XXXVIII: native representatives k = 1, 2 (energies 0.7650051647, 0.7668428647) with 8 and 16 negative modes (C09 independently reproduced by ChatGPT)',
    all(abs(got[k][0] - want[k][0]) < 1e-9 and got[k][1] == want[k][1] for k in (1, 2)), '%s' % {k: (round(float(got[k][0]), 10), got[k][1]) for k in (1, 2)})
rep('T16.3', 'XXXVIII: lowest transverse curvature and beta_crit = -lowest/2 (0.0077546, 0.0118315)',
    all(abs(got[k][2] - want[k][2]) < 1e-7 and abs(got[k][3] - want[k][3]) < 1e-7 for k in (1, 2)), '%s' % {k: (round(float(got[k][2]), 9), round(float(got[k][3]), 9)) for k in (1, 2)})
for o in out: print(' | '.join(o))
print('TRANCHE 16: %d of %d ACCEPT, DECLINED %d' % (sum(o[2] == 'ACCEPT' for o in out), len(out), sum(o[2] == 'DECLINE' for o in out)))
