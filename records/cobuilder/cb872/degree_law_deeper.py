"""CB-872: the vortex degree law at depths 2 to 6 (mod 9 to mod 729), r = 2 to 8.
For each degree r, the predicted coupling classes are the cosets of <2^(r-1)> among the units e;
the relative world F_e(u, v) = (v, u + v + 2 e v^r) has a cycle type (computed in ctype.c).
K1: at each depth from 3 to 6 the predicted classes are exactly the classes of equal cycle type.
K2: depth 2 (mod 9) fails only at r = 7 (the CB-870 coincidence).
"""
import subprocess, sys, os
EXE = sys.argv[1] if len(sys.argv) > 1 else './ctype'
def ct(m, r, e): return subprocess.run([EXE, str(m), str(r), str(e)], capture_output=True, text=True).stdout
bad = []; table = {}
for k in range(2, 7):
    m = 3 ** k
    for r in range(2, 9):
        units = [e for e in range(m) if e % 3]; H = {pow(2, (r - 1) * n, m) for n in range(2 * m)}
        cl = []
        for e in units:
            c = frozenset(e * h % m for h in H)
            if c not in cl: cl.append(c)
        types = []; inside = True
        for c in cl:
            ts = {ct(m, r, e) for e in c}; inside &= len(ts) == 1; types.append(ts.pop())
        exact = inside and len(set(types)) == len(cl)
        table[(k, r)] = (len(cl), len(set(types)), exact)
        print('depth %d r=%d predicted %d classes, %d cycle types, exact=%s' % (k, r, len(cl), len(set(types)), exact), flush=True)
K1 = all(table[(k, r)][2] for k in range(3, 7) for r in range(2, 9))
K2 = [r for r in range(2, 9) if not table[(2, r)][2]] == [7]
print('PASS' if K1 else 'FAIL', 'K1 depths 3 to 6, r = 2 to 8: classes = cycle-type classes')
print('PASS' if K2 else 'FAIL', 'K2 depth 2 fails only at r = 7')
print('ALL PASS' if K1 and K2 else 'SOME FAIL')
