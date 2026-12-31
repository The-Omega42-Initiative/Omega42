"""CB-943: how the six classes move under e -> -e (complex conjugation of the phases) and e -> e + 3 (sign of every
nonzero character)."""
import sys
sys.path.insert(0, 'runtime/pentome/instruments')
import exceptional_albert as XA
exec(open('records/cobuilder/cb943/phase_freedom.py').read().split("t0 = time.time(); real = []")[0])
def ck(e):
    XA.PHASES[:] = e; XA._D = None; XA._C = None; return tuple(sorted(XA.domain_cubic().items()))
reps = [[4, 2, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 0], [2, 2, 0, 2, 0, 4, 4, 2, 4, 0, 0, 0, 4], [0, 2, 0, 4, 4, 2, 2, 2, 0, 0, 0, 0, 2],
        [1, 5, 3, 3, 5, 3, 3, 5, 5, 3, 3, 3, 3], [5, 5, 3, 5, 3, 1, 1, 5, 1, 3, 3, 3, 1], [3, 5, 3, 1, 1, 5, 5, 5, 3, 3, 3, 3, 5]]
F27 = [XA.IDX[i] for i in range(27)]; affs = [XA.affine_perm(u, v) for u in F27 if any(u) for v in F27]
K = [ck(e) for e in reps]
canon = {}
for n, k in enumerate(K):
    C = dict(k)
    for p in affs: canon.setdefault(tuple(sorted({tuple(sorted((p[a], p[b], p[c]))): v for (a, b, c), v in C.items()}.items())), n)
for n, e in enumerate(reps):
    neg = [(-x) % 6 for x in e]; sh = [(x + 3) % 6 for x in e]
    print('class', n, '-> under e -> -e: class', canon.get(ck(neg), 'not among the six' if neg not in sols else '?'), '| under e -> e + 3: class', canon.get(ck(sh), '?'))
XA.PHASES[:] = reps[0]; XA._D = None; XA._C = None
