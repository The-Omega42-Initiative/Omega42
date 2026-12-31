"""CB-943, Q-03 stage 1: the freedom in the phase choice of P0115 at depth one.
All phase vectors e (13 exponents mod 6, e_0 = 0, e_{-chi} = -e_chi) for which the domain cubic (instruments/exceptional_albert)
is invariant under multiplication by h = g^2 on the domains are found from the linear phase equations (mod 2 and mod 3,
then CRT); each is kept if its domain cubic is real; the real invariant cubics are then sorted into classes under relabeling
of the 27 domains by the 702 affine maps x -> u x + v of F27 (the native transport). One class = a native selection up to
relabeling; several = a measured freedom. Standard library only."""
import sys, itertools, time
sys.path.insert(0, 'runtime/pentome/instruments')
import exceptional_albert as XA
T = XA.tits_cubic()
def rows_for(H):
    perm = [XA.idx([sum(H[r][s] * XA.IDX[i][s] for s in range(3)) for r in range(3)]) for i in range(27)]
    rows = []
    for (a, b, c), u in T.items():
        v = T.get(tuple(sorted((perm[a], perm[b], perm[c]))))
        if v is None: return None
        k = next((k for k in range(6) if XA._mul(v, XA.ROOTS6[k]) == u), None)
        if k is None: return None
        row = [0] * 13
        for i in (a, b, c):
            for j, s in ((i, 1), (perm[i], -1)):        # mu_i = e_i - e_{perm i}
                vv = XA._var(j)
                if vv: row[vv[0]] += s * vv[1]
        rows.append((row, -k))   # convention fixed against the published solution (all 144 equations hold)
    return rows
def solutions(rows, p):
    A = [[x % p for x in r] + [k % p] for r, k in rows]; piv = []; rank = 0
    for j in range(13):
        i = next((i for i in range(rank, len(A)) if A[i][j]), None)
        if i is None: continue
        A[i], A[rank] = A[rank], A[i]; inv = pow(A[rank][j], -1, p); A[rank] = [x * inv % p for x in A[rank]]
        for t in range(len(A)):
            if t != rank and A[t][j]:
                f = A[t][j]; A[t] = [(x - f * y) % p for x, y in zip(A[t], A[rank])]
        piv.append(j); rank += 1
    if any(all(x == 0 for x in r[:13]) and r[13] for r in A): return []
    free = [j for j in range(13) if j not in piv]; out = []
    for vals in itertools.product(range(p), repeat=len(free)):
        e = [0] * 13
        for j, v in zip(free, vals): e[j] = v
        for r, j in enumerate(piv):
            e[j] = (A[r][13] - sum(A[r][f] * e[f] for f in free)) % p
        out.append(e)
    return out, rank
# the matrix of multiplication by g^2 on F27 coordinates (columns: images of 1, g, g^2)
def fmul_vec(u, x): return XA._fmul(u, x)
g2 = (0, 0, 1)
Hh = [[fmul_vec(g2, tuple(int(i == j) for i in range(3)))[r] for j in range(3)] for r in range(3)]
def transpose(M): return [[M[j][i] for j in range(3)] for i in range(3)]
def inv3(M):
    for X in itertools.product(range(3), repeat=9):
        Xm = [list(X[0:3]), list(X[3:6]), list(X[6:9])]
        if all(sum(M[i][k] * Xm[k][j] for k in range(3)) % 3 == int(i == j) for i in range(3) for j in range(3)): return Xm
cands = {'h^T': transpose(Hh), 'h^-T': transpose(inv3(Hh)), 'h': Hh, 'h^-1': inv3(Hh)}
pub = XA.PHASES[:]
chosen = None
for name, H in cands.items():
    R = rows_for(H)
    if R is None: print(name, 'no monomial lift'); continue
    ok = all((sum(c * e for c, e in zip(r, pub)) - k) % 6 == 0 for r, k in R)
    print(name, 'published phases satisfy the equations:', ok)
    if ok and chosen is None: chosen = (name, R)
name, R = chosen
s2, r2 = solutions(R, 2); s3, r3 = solutions(R, 3)
print('using', name, '| rank mod 2', r2, 'solutions', len(s2), '| rank mod 3', r3, 'solutions', len(s3))
sols = []
for a in s2:
    for b in s3:
        sols.append([next(x for x in range(6) if x % 2 == u and x % 3 == v) for u, v in zip(a, b)])
assert pub in sols
print('phase vectors satisfying the h-equations:', len(sols))
def cubic_for(e):
    XA.PHASES[:] = e; XA._D = None; XA._C = None
    return XA.domain_cubic()
t0 = time.time(); real = []
for e in sols:
    C = cubic_for(e)
    if C is not None: real.append((e, C))
print('with a real domain cubic:', len(real), '(%.0f s)' % (time.time() - t0))
# invariance under the 351 even affine maps (checked on generators: translations and h) for each real one
gens = [XA.affine_perm(g2, (0, 0, 0))] + [XA.affine_perm((1, 0, 0), v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
def inv_under(C, perm): return all(C[tuple(sorted((perm[a], perm[b], perm[c])))] == val for (a, b, c), val in C.items())
real = [(e, C) for e, C in real if all(inv_under(C, p) for p in gens)]
print('real and invariant under the even affine group:', len(real))
# classes under relabeling by the 702 affine maps of F27
F27 = [XA.IDX[i] for i in range(27)]
affs = [XA.affine_perm(u, v) for u in F27 if any(u) for v in F27]
def key(C): return tuple(sorted(C.items()))
canon = {}
classes = []
for e, C in real:
    k = key(C)
    if k in canon: continue
    cls = len(classes); classes.append(e)
    for p in affs:
        Cp = {tuple(sorted((p[a], p[b], p[c]))): val for (a, b, c), val in C.items()}
        canon.setdefault(key(Cp), cls)
labels = [canon[key(C)] for e, C in real]
from collections import Counter
print('classes under the 702 affine relabelings:', len(classes), dict(Counter(labels)))
print('class of the published phases:', canon[key(cubic_for(pub))])
distinct = len({key(C) for e, C in real}); print('distinct cubics among the solutions:', distinct)
XA.PHASES[:] = pub; XA._D = None; XA._C = None
