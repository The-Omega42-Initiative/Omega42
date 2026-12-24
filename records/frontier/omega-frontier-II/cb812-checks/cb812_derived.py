"""cb812_derived.py -- recomputations behind the DERIVED table of CB-812, run against the frozen submissions."""
import json, os, re, subprocess, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
A = os.path.join(R, 'submission-A-ordinary'); B = os.path.join(R, 'submission-B-pentome')
out = []
d = json.load(open(os.path.join(A, 'depth30.json')))
P = {'A': 3, 'B': 3, 'C': 5, 'D': 7}
out.append(('sum L*n = p^60 at depth 30, A-D', all(sum(int(L) * n for L, n in d[t]['30']['dist'].items()) == P[t] ** 60 for t in 'ABCD')))
out.append(('depth-30 orbit totals equal the sum of the distribution', all(sum(d[t]['30']['dist'].values()) == d[t]['30']['orbits'] for t in 'ABCD')))
chk = open(os.path.join(A, 'check_gcp.txt')).read()
out.append(('instrument = exhaustive census, 25 comparisons', chk.count('match True') == 25 and 'match False' not in chk))
deep = open(os.path.join(A, 'compare_deep.txt')).read()
out.append(('instrument = tree search, 74 comparisons', '74 comparisons, 0 differ' in deep))
nf7 = subprocess.run([sys.executable, os.path.join(B, 'normal_form_split.py'), '7'], capture_output=True, text=True, cwd=B).stdout
out.append(('T_D unit coefficients at p = 7 (parametrized re-implementation in B)', 'True [0, 0, 0, 0]' in nf7))
c20 = [int(open(os.path.join(A, 'census20', 'p3_b1_k%d.txt' % k)).readline().split()[5]) for k in range(1, 7)]
out.append(('Sigma at p = 3 orbit counts (OmegaFRONTIER I: 4, 9, 40, 169, 736, 2923)', c20 == [4, 9, 40, 169, 736, 2923]))
fe = open(os.path.join(B, 'fresh_evidence.txt')).read()
out.append(('fresh samples: SUPPORT pass for A-D', fe.count('SUPPORT PASS') == 4))
neg = open(os.path.join(A, 'negative_D_model.txt')).read()
out.append(('cubic-only D model differs from tree search first at k = 6', 'k=5 tree 638672      cubic-only model 638672     AGREES' in neg and 'k=6 tree 11529608    cubic-only model 14353184   DIFFERS' in neg))
for name, ok in out: print('%-80s %s' % (name, 'PASS' if ok else 'FAIL'))
print('ALL PASS' if all(ok for _, ok in out) else 'SOME FAIL')
