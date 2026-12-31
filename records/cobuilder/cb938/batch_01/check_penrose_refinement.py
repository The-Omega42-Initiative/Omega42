"""Claude (CB-938 batch 01): independent check of the Penrose-reuse statements. The pentagrid patch graph is
taken as INPUT from ChatGPT's generator (replay/penrose_reuse/omega_penrose_reuse.py, tiling(N)); the refinement,
walk counts and comparisons below are Claude's own code."""
import sys, runpy
from collections import Counter
mod = runpy.run_path(sys.argv[1] if len(sys.argv) > 1 else 'replay/penrose_reuse/omega_penrose_reuse.py', run_name='input_only')
def rep(k, s, g): print('%-62s stated=%s recomputed=%s %s' % (k, s, g, 'OK' if str(s) == str(g) else 'DIFF'))
sizes = []
for N in (4, 8, 12):
    A = mod['tiling'](N); adj = [sorted(a) for a in A]; sizes.append(len(adj))
rep('penrose reuse: patch vertex counts', [503, 1821, 3994], sizes)
E = sum(len(a) for a in adj); rep('penrose reuse: directed edges (largest patch)', 15700, E)
col = [0] * len(adj); w = [1] * len(adj); cls_counts = []; ok = True; sums = []
for depth in range(1, 9):
    new = [tuple(sorted(Counter(col[u] for u in adj[v]).items())) for v in range(len(adj))]  # multiset of previous neighbour classes
    ids = {}; col = [ids.setdefault(x, len(ids)) for x in new]; cls_counts.append(len(ids))
    w = [sum(w[u] for u in adj[v]) for v in range(len(adj))]
    byc = {}
    for v in range(len(adj)): byc.setdefault(col[v], set()).add(w[v])
    ok &= all(len(s) == 1 for s in byc.values())
    sums.append(sum(len(adj[v]) for v in {c: v for v, c in enumerate(col)}.values()))  # class sums = summands over one representative per class
rep('penrose reuse: refinement class counts depths 1..8', [6, 82, 318, 532, 741, 986, 1208, 1459], cls_counts)
rep('penrose reuse: walk counts constant on classes (exact recurrence)', True, ok)
rep('penrose reuse: class summands per step', [27, 317, 1159, 1985, 2803, 3709, 4651, 5608], sums)
