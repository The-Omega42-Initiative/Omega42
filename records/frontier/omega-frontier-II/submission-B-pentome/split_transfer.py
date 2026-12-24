"""split_transfer.py -- PenTOME transfer of T_D from p = 7 to p = 13 (both split, p = 1 mod 3).
OmegaQUALIFY assumption checks: (d1) the normal form of Sigma^2 at the 2-cycle over Z_p has unit coefficients for
z1^2 z2, z2^5, z1 z2^2, z1^5 (normal_form_split.py 13); (d2) the support lemma is p-independent (support_lemma_D.py
uses only the resonance pattern i - j mod 6). Prediction: |S_k(12)| = 2 n_p(k, k) + c0, where c0 is the number of
points of period dividing 12 outside the two 2-cycle neighborhoods, read at k = 1 (c0 = 6) and assumed constant
(they are Hensel points). Tested against tree search (fixedL 13 12 K 1 1)."""
import re
def n_split(p, k, thr):
    tot = 0
    for a in range(1, k + 1):
        for b in range(1, k + 1):
            na = (p - 1) * p ** (k - a - 1) if a < k else 1
            nb = (p - 1) * p ** (k - b - 1) if b < k else 1
            if min(2 * a + b, 5 * b) >= thr and min(a + 2 * b, 5 * a) >= thr: tot += na * nb
    return tot
tree = {int(m.group(1)): int(m.group(2)) for m in (re.match(r'k=(\d+) \|S_k\|=(\d+)', l) for l in open('tree_p13_L12.txt')) if m}
c0 = tree[1] - 2 * n_split(13, 1, 1)
print('c0 read at k = 1:', c0)
for k in sorted(tree):
    pred = 2 * n_split(13, k, k) + c0
    print('p=13 k=%d: tree |S_k(12)| = %d, transferred T_D model = %d: %s' % (k, tree[k], pred, 'AGREES' if pred == tree[k] else 'DIFFERS'))
