"""CB-943: for one representative of each of the six classes found by phase_freedom.py, test whether the cubic defines a
Euclidean Albert algebra (instruments/exceptional_albert.Albert): trace form positive (dot/9), Jordan identity and the
adjoint identity (x#)# = N(x) x on random rational pairs, and negation invariance."""
import sys, random
sys.path.insert(0, 'runtime/pentome/instruments'); sys.path.insert(0, 'records/cobuilder/cb943')
import exceptional_albert as XA
src = open('records/cobuilder/cb943/phase_freedom.py').read().split("t0 = time.time(); real = []")[0]
exec(src)
reps = {}
for e in sols:
    XA.PHASES[:] = e; XA._D = None; XA._C = None
    k = tuple(sorted(XA.domain_cubic().items()))
    reps.setdefault(k, e)
print('representatives', len(reps))
rg = random.Random(943)
for n, e in enumerate(reps.values()):
    XA.PHASES[:] = e; XA._D = None; XA._C = None
    A = XA.Albert()
    diag = {A.G[i][i] for i in range(27)}; off = {A.G[i][j] for i in range(27) for j in range(27) if i != j}
    ok_j = ok_s = True
    for _ in range(2):
        x = [XA.Fr(rg.randint(-2, 2)) for _ in range(27)]; y = [XA.Fr(rg.randint(-2, 2)) for _ in range(27)]
        x2 = A.square(x)
        ok_j &= A.jordan(A.jordan(x2, y), x) == A.jordan(x2, A.jordan(y, x)); ok_s &= A.sharp(A.sharp(x)) == [A.norm(x) * v for v in x]
    neg = XA.invariant(XA.affine_perm((2, 0, 0), (0, 0, 0)))
    print('class', n, 'phases', e, '| trace form', sorted(diag), 'off-diagonal', sorted(off), '| Jordan', ok_j, 'adjoint', ok_s, '| invariant under negation', neg)
XA.PHASES[:] = [4, 2, 0, 0, 2, 0, 0, 2, 2, 0, 0, 0, 0]; XA._D = None; XA._C = None
