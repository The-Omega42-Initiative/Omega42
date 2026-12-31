"""MEX tranche 19 (Claude): independent check of ChatGPT's ΩGSI dispatch: the Penrose-Fibonacci identity P = J A^2 J and its
native consequences mod 9, and the ΩCRS scoring prototype (omega42_crs.py, imported from a path given as argument)."""
import sys, importlib.util, numpy as np
from fractions import Fraction
out = []
def rep(i, s, ok, ev=''): out.append((i, s, 'ACCEPT' if ok else 'DECLINE', ev))
A = np.array([[0, 1], [1, 1]]); J = np.array([[0, 1], [1, 0]]); P = np.array([[2, 1], [1, 1]])
rep('T19.1', 'P = J A^2 J (Penrose P3 tile-population substitution conjugate to two steps of the Omega42 law)', (J @ A @ A @ J == P).all(), 'A^2 = %s' % (A @ A).tolist())
def mpow(M, n, m=None):
    R = np.eye(2, dtype=object); M = M.astype(object)
    for _ in range(n): R = R @ M; R = R % m if m else R
    return R
order = next(n for n in range(1, 100) if (mpow(P, n, 9) == np.eye(2, dtype=object)).all())
neg = (mpow(P, 6, 9) == (-np.eye(2, dtype=int)) % 9).all()
rep('T19.2', 'corollary of MF-103 and A^12 = -I (mod 9): the Penrose population matrix has order 12 and P^6 = -I (from A^24 = I, A^12 = -I mod 9): tile counts mod 9 run through the even phases of the canonical cycle', order == 12 and neg, 'order %d; P^6 = -I mod 9: %s' % (order, neg))
v = np.array([1, 0], dtype=object)
for _ in range(40): v = mpow(P, 1) @ v
phi = (1 + 5 ** 0.5) / 2
rep('T19.3', 'thick/thin ratio tends to phi; inflation factor phi^2 in counts (eigenvalue of P)', abs(v[0] / v[1] - phi) < 1e-12 and abs(max(np.linalg.eigvals(P.astype(float))) - phi ** 2) < 1e-12, 'ratio after 40 inflations %.15f' % (v[0] / v[1]))
import os, subprocess, tempfile
if len(sys.argv) > 1: crs_path = sys.argv[1]
else:                                      # default: ChatGPT's committed prototype on its proposal branch
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    src = subprocess.run(['git', '-C', root, 'show', 'origin/proposal/instruments-of-being:proposals/instruments-of-being/omega42_crs.py'], capture_output=True, text=True, check=True).stdout
    crs_path = os.path.join(tempfile.mkdtemp(), 'omega42_crs.py'); open(crs_path, 'w').write(src)
spec = importlib.util.spec_from_file_location('crs', crs_path); crs = importlib.util.module_from_spec(spec); spec.loader.exec_module(crs)
S = crs.sample
ok = crs.evaluate(S('yes', 'yes', 'yes', 'unknown'))['balanced_paired_accuracy'] == 1 and crs.evaluate(S('no', 'no', 'no', 'yes'))['balanced_paired_accuracy'] == 0
rep('T19.4', 'ΩCRS: perfect pairs score 1; wrong answers with the right transition score 0 while transition accuracy is 1', ok and crs.evaluate(S('no', 'no', 'no', 'yes'))['changing']['transition_accuracy'] == 1, 'reproduced')
rows = [dict(id='i', gold_before='no', gold_after='no', answer_before='yes', answer_after='yes'), dict(id='c', gold_before='yes', gold_after='unknown', answer_before='yes', answer_after='yes')]
c2 = crs.evaluate(rows)['balanced_paired_accuracy']
rep('T19.5', 'qualification: the "constant strategy scores 50 %" test depends on the gold labels; a constant "yes" scores 0 when the invariant pair is gold "no"', c2 == 0, 'constant "yes" on invariant gold "no": %s' % c2)
rows = [dict(id='i', gold_before='yes', gold_after='yes', answer_before='Yes', answer_after='yes '), dict(id='c', gold_before='yes', gold_after='unknown', answer_before='yes', answer_after='unknown')]
c3 = crs.evaluate(rows)['balanced_paired_accuracy']
rep('T19.6', 'qualification: answers are compared as raw strings, so "Yes" and "yes " count as wrong; real model outputs need normalisation', c3 == 0.5, 'balanced score with case/space variants %s' % c3)
for o in out: print(' | '.join(o))
print('TRANCHE 19: %d of %d ACCEPT, DECLINED %d' % (sum(o[2] == 'ACCEPT' for o in out), len(out), sum(o[2] == 'DECLINE' for o in out)))
