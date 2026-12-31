"""Claude (CB-938 batch 01): square-grid control of CB-229 part II. 10x10 square patch: V, E, F, Euler characteristic,
and, with one interior face removed from the face constraints, the number of Z9 1-cocycles modulo coboundaries
(counted exactly by brute-force-free linear algebra over Z/9 via Smith-type elimination). Expected Z9 (9 classes)."""
import itertools
n = 10
V = [(i, j) for i in range(n + 1) for j in range(n + 1)]; vid = {v: k for k, v in enumerate(V)}
E = [((i, j), (i + 1, j)) for i in range(n) for j in range(n + 1)] + [((i, j), (i, j + 1)) for i in range(n + 1) for j in range(n)]
eid = {e: k for k, e in enumerate(E)}
F = [(i, j) for i in range(n) for j in range(n)]
print('V E F Euler stated (121,220,100,1) recomputed', (len(V), len(E), len(F), len(V) - len(E) + len(F)))
def face_row(i, j):
    r = [0] * len(E)
    r[eid[((i, j), (i + 1, j))]] += 1; r[eid[((i + 1, j), (i + 1, j + 1))]] += 1
    r[eid[((i, j + 1), (i + 1, j + 1))]] -= 1; r[eid[((i, j), (i, j + 1))]] -= 1
    return r
removed = (4, 4)
rows = [face_row(*f) for f in F if f != removed]
def count_solutions_mod9(rows, ncols):
    # number of x in (Z/9)^ncols with rows*x = 0, via elimination over Z/9 (track 3-adic pivots)
    M = [r[:] for r in rows]; m = 9; size = 1; col = 0; r0 = 0; pivots = []
    for c in range(ncols):
        best = None
        for r in range(r0, len(M)):
            v = M[r][c] % m
            if v and (best is None or (v % 3 != 0 and M[best][c] % 3 == 0)): best = r
        if best is None: continue
        M[r0], M[best] = M[best], M[r0]; v = M[r0][c] % m
        if v % 3 == 0: return None  # not needed for unimodular incidence matrices
        inv = pow(v, -1, m); M[r0] = [x * inv % m for x in M[r0]]
        for r in range(len(M)):
            if r != r0 and M[r][c] % m:
                f = M[r][c]; M[r] = [(a - f * b) % m for a, b in zip(M[r], M[r0])]
        r0 += 1; pivots.append(c)
    return m ** (ncols - r0)
Z1 = count_solutions_mod9(rows, len(E)); B1 = 9 ** (len(V) - 1)  # coboundaries of a connected complex
print('Z9 cocycles / coboundaries (H^1 of the annulus) stated 9 recomputed', Z1 // B1)
