"""compare_deep.py -- independent check of the depth-30 instrument beyond exhaustive reach: tree-search counts
|S_k(L)| and exact-period-L point counts (fixedL / fixedLc, files deep/*.txt) against the propagator's predictions."""
import json, re, glob, os
d = json.load(open('depth30.json'))
tot = bad = 0
for f in sorted(glob.glob('deep/*.txt')):
    tag, L = os.path.basename(f)[0], int(os.path.basename(f)[1:-4])
    for line in open(f):
        m = re.match(r'k=(\d+) \|S_k\|=(\d+)(?: exact_period_points=(\d+))?', line)
        if not m: continue
        k = int(m.group(1))
        if k < 2: continue
        dist = {int(a): b for a, b in d[tag][str(k)]['dist'].items()}
        S = sum(l * n for l, n in dist.items() if L % l == 0)
        ok = S == int(m.group(2))
        if m.group(3) is not None: ok = ok and L * dist.get(L, 0) == int(m.group(3))
        tot += 1; bad += not ok
        print('%s L=%-3d k=%-2d tree |S|=%-10s predicted %-10d %s' % (tag, L, k, m.group(2), S, 'AGREES' if ok else 'DIFFERS'))
print('%d comparisons, %d differ' % (tot, bad))
