"""tree_check_p11.py -- |S_k(12)| for Sigma at p = 11 (tree search, fixedL 11 12 5 1 1) against the transferred T_C law
2 * 11^(2(k - m_k)) + c0, c0 read at k = 1."""
import re
t = {int(m.group(1)): int(m.group(2)) for m in (re.match(r'k=(\d+) \|S_k\|=(\d+)', l) for l in open('tree_p11_L12.txt')) if m}
c0 = t[1] - 2
for k in sorted(t):
    m = max(1, -(-k // 3)); pred = 2 * 11 ** (2 * (k - m)) + c0
    print('p=11 k=%d tree %d  transferred T_C %d %s' % (k, t[k], pred, 'AGREES' if pred == t[k] else 'DIFFERS'))
