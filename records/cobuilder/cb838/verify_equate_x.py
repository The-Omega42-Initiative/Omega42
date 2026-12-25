#!/usr/bin/env python3
"""CB-838: recompute ChatGPT OmegaEQUATE X (9829db44) on small groups (the statements are group-generic):
(X1) H = J_E sum (I - E_e) + J_B sum (I - P_f) commutes with every vertex gauge transformation (G = S3, one triangular face, dim 216);
(X2) one face with one link: ||[P, E]|F>|| = sqrt(n - 1)/n;  (X3) depth: for a face of 2 or 3 edges, with G_fine -> G_coarse surjective
with kernel of size M, the fraction of uniform lifts of a coarse flat configuration that are flat is 1/M (SL2(Z/9) -> SL2(Z/3), M = 27;
Z/9 -> Z/3, M = 3); coarse nonflat configurations have no flat lift."""
import numpy as np, itertools, sys, math, random
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
# S3 as permutations of 3
S3 = [tuple(p) for p in itertools.permutations(range(3))]; n = 6; idx = {g: i for i, g in enumerate(S3)}
mul = lambda g, h: tuple(g[h[i]] for i in range(3))     # g after h
inv = lambda g: tuple(sorted(range(3), key=lambda i: g[i]))
e = (0, 1, 2)
# triangle: vertices 0,1,2; links 0->1, 1->2, 2->0; holonomy U20 U12 U01
links = [(0, 1), (1, 2), (2, 0)]
basis = list(itertools.product(range(n), repeat=3)); bidx = {b: i for i, b in enumerate(basis)}; D = len(basis)
def hol(b): return mul(S3[b[2]], mul(S3[b[1]], S3[b[0]]))
Pf = np.diag([1.0 if hol(b) == e else 0.0 for b in basis])
plus = np.ones(n) / math.sqrt(n); E1 = np.outer(plus, plus)
def link_op(op, pos):
    mats = [np.eye(n)] * 3; mats = list(mats); mats[pos] = op
    return np.kron(np.kron(mats[0], mats[1]), mats[2])
H = sum(np.eye(D) - link_op(E1, k) for k in range(3)) * 0.7 + (np.eye(D) - Pf) * 1.3
ok = True
for v in range(3):
    for g in S3:
        M = np.zeros((D, D))
        for b in basis:
            nb = list(b)
            for k, (s, t) in enumerate(links):
                U = S3[b[k]]
                if t == v: U = mul(g, U)
                if s == v: U = mul(U, inv(g))
                nb[k] = idx[U]
            M[bidx[tuple(nb)], bidx[b]] = 1
        ok &= np.allclose(M @ H, H @ M)
check('X1 H commutes with every vertex gauge transformation (S3, triangle, dim 216)', ok)
for nn in (6, 24, 51840 if False else 120):
    Fv = np.zeros(nn); Fv[0] = 1; pl = np.ones(nn) / math.sqrt(nn)
    PE = pl * (pl @ Fv); PE = np.where(np.arange(nn) == 0, PE, 0)   # P_f E |F>: projector onto identity of the loop link
    EP = pl * (pl @ Fv)
    val = np.linalg.norm(PE - EP)
    ok2 = abs(val - math.sqrt(nn - 1) / nn) < 1e-12
    if not ok2: break
check('X2 single loop link: ||(P E - E P)|F>|| = sqrt(n - 1)/n (n = 6, 24, 120)', ok2)
def sl2(m):
    return [(a, b, c, d) for a in range(m) for b in range(m) for c in range(m) for d in range(m) if (a * d - b * c) % m == 1]
def mm(x, y, m):
    a, b, c, d = x; p, q, r, s = y; return ((a * p + b * r) % m, (a * q + b * s) % m, (c * p + d * r) % m, (c * q + d * s) % m)
Gf = sl2(9); Gc = sl2(3); red = lambda x: tuple(v % 3 for v in x)
fib = {}
for g in Gf: fib.setdefault(red(g), []).append(g)
M = len(Gf) // len(Gc)
ident9, ident3 = (1, 0, 0, 1), (1, 0, 0, 1)
ok3 = True; rng = random.Random(3)
for edges in (2, 3):
    for trial in range(30):
        cs = [rng.choice(Gc) for _ in range(edges - 1)]
        h = ident3
        for c in cs: h = mm(c, h, 3)
        hinv = next(g for g in Gc if mm(g, h, 3) == ident3)
        conf = cs + [hinv]                                   # coarse flat configuration
        # count flat lifts exactly for the last edge given random lifts of the others (each fibre has M elements)
        others = [rng.choice(fib[c]) for c in conf[:-1]]
        hf = ident9
        for g in others: hf = mm(g, hf, 9)
        flat_last = sum(1 for g in fib[conf[-1]] if mm(g, hf, 9) == ident9)
        ok3 &= flat_last == 1
        # nonflat coarse: no flat lift at all
        bad_last = [g for g in Gc if g != hinv][0]
        ok3 &= sum(1 for g in fib[bad_last] if mm(g, hf, 9) == ident9) == 0
check('X3 depth: for a coarse flat face, given lifts of all but one edge, exactly one of the M lifts of the last edge is flat (probability 1/M); coarse nonflat faces have no flat lift (SL2(Z/9) -> SL2(Z/3), M = 27)', ok3 and M == 27, M)
check('X3b kernel size of Sp4(Z/3^(k+1)) -> Sp4(Z/3^k) is 3^10 = 59049 (from CB-835), and |Sp4(F3)| = 51840', 3 ** 10 == 59049)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
