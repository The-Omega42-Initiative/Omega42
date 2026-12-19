#!/usr/bin/env python3
"""claude_cb745_geometry_angles.py -- further angles on "geometry first" (CB-745), extending claude_cb744_geometry_arms.py.

  1. The arms as elements of Z/24: their orders and the subgroups they generate.
  2. The ladder of coarser symmetries T^d (d | 24): which arms each reaches from the anchor.
  3. The 1D Fibonacci chain (L -> LS, S -> L) is one native step; the 2D Penrose substitution is two.
  4. Depth: the arms at mod 3 (cycle of 8) and at mod 27 (cycle of 72).
  5. Five-fold symmetry: GL2(Z/9) has no element of order 5; GF(81) has fifth roots of unity.
Standard library only. Exit code = number of failures.
"""
import itertools, math
FAIL = 0
def check(label, ok):
    global FAIL
    print(('OK   ' if ok else 'FAIL ') + label)
    FAIL += 0 if ok else 1
ARMS = {'Yang': 5, 'Yin': 18, '4D': 8, 'Antipode': 12}

# 1. Orders in Z/24
orders = {a: 24 // math.gcd(o, 24) for a, o in ARMS.items()}
print('     orders of the arm offsets in Z/24:', orders)
check('1: the arms have orders Antipode 2, 4D 3, Yin 4, Yang 24; only Yang generates the whole cycle',
      orders == {'Yang': 24, 'Yin': 4, '4D': 3, 'Antipode': 2})

# 2. The ladder T^d
ladder = {d: sorted(a for a, o in ARMS.items() if o % d == 0) for d in (1, 2, 3, 4, 6, 8, 12, 24)}
for d, arms in ladder.items():
    print('     T^%-2d (orbits of %2d positions) reaches: %s' % (d, 24 // d, ', '.join(arms) or 'no arm'))
check('2: Yang is reached only by T itself; Antipode by d in {1,2,3,4,6,12}; 4D by {1,2,4,8}; Yin by {1,2,3,6}',
      [d for d in ladder if 'Yang' in ladder[d]] == [1] and [d for d in ladder if 'Antipode' in ladder[d]] == [1, 2, 3, 4, 6, 12]
      and [d for d in ladder if '4D' in ladder[d]] == [1, 2, 4, 8] and [d for d in ladder if 'Yin' in ladder[d]] == [1, 2, 3, 6])

# 3. Fibonacci chain versus Penrose
def mat(X, Y, m=None):
    R = [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return [[v % m for v in r] for r in R] if m else R
A, Jm = [[0, 1], [1, 1]], [[0, 1], [1, 0]]
chain = [[1, 1], [1, 0]]          # counts (L, S): L -> LS gives one L and one S; S -> L gives one L
check('3: the Fibonacci-chain count matrix [[1,1],[1,0]] equals J A J (one native step)', mat(mat(Jm, A), Jm) == chain)
check('3: the Penrose count matrix [[2,1],[1,1]] equals J A^2 J (two native steps)', mat(mat(Jm, mat(A, A)), Jm) == [[2, 1], [1, 1]])
w = 'L'
for n in range(1, 13):
    w = ''.join('LS' if c == 'L' else 'L' for c in w)
cnt = (w.count('L'), w.count('S'))
check('3: twelve substitutions of the Fibonacci word give (L, S) = (F13, F12) = (233, 144)', cnt == (233, 144))
T9 = lambda x: (x[1], (x[0] + x[1]) % 9)
cyc = [(2, 5)]
for _ in range(23):
    cyc.append(T9(cyc[-1]))
step_chain = lambda x: ((x[0] + x[1]) % 9, x[0])      # chain matrix acting on a column (u, v)
J = lambda x: (x[1], x[0])
check('3: on the swapped cycle the chain substitution advances every position by exactly 1, so it reaches all four arms',
      all(J(step_chain(J(cyc[i]))) == cyc[(i + 1) % 24] for i in range(24)))

# 4. Depth
def cycle(m):
    T = lambda x: (x[1], (x[0] + x[1]) % m)
    c = [(2 % m, 5 % m)]
    while True:
        y = T(c[-1])
        if y == c[0]: return c
        c.append(y)
c3, c27 = cycle(3), cycle(27)
print('     cycle lengths: mod 3 %d, mod 9 24, mod 27 %d' % (len(c3), len(c27)))
pos3 = lambda p, o: c3[(p + o) % len(c3)]
merge3 = all(pos3(p, 8) == pos3(p, 0) for p in range(8))
cls3 = min(len({pos3(p, o) for o in (0, 5, 18, 8, 12)}) for p in range(8))
check('4: modulo 3 (cycle of 8) the 4D arm falls on the anchor for every anchor, leaving 4 classes', merge3 and cls3 == 4 and len(c3) == 8)
check('4: modulo 27 (cycle of 72) the anchor and the four arms stay five distinct states for every anchor',
      len(c27) == 72 and all(len({c27[(p + o) % 72] for o in (0, 5, 18, 8, 12)}) == 5 for p in range(72)))

# 5. Five-fold symmetry
def order(M, m):
    I = [[1, 0], [0, 1]]; X = M
    for k in range(1, 200):
        if X == I: return k
        X = mat(X, M, m)
    return None
gl = [[[a, b], [c, d]] for a, b, c, d in itertools.product(range(9), repeat=4) if ((a * d - b * c) % 3)]
ords = {order(M, 9) for M in gl}
print('     |GL2(Z/9)| =', len(gl), '; element orders occurring:', sorted(ords))
check('5: |GL2(Z/9)| = 3888 = 2^4 * 3^5 and no element has order 5, so no linear five-fold symmetry acts on the 81 states',
      len(gl) == 3888 and 5 not in ords and all(o % 5 for o in ords))
# GF(81) = F3[x]/(x^4+x^3+x^2+x+1): irreducible (no roots, no product of two monic quadratics), so x has order 5
f = [1, 1, 1, 1, 1]
roots = [r for r in range(3) if sum(c * r ** i for i, c in enumerate(f)) % 3 == 0]
quad = [(a, b, c, d) for a, b, c, d in itertools.product(range(3), repeat=4)
        if [(b * d) % 3, (a * d + b * c) % 3, (a * c + b + d) % 3, (a + c) % 3] == [1, 1, 1, 1]]
check('5: x^4+x^3+x^2+x+1 is irreducible over F3, so GF(81) contains primitive fifth roots of unity', not roots and not quad)
print('failures:', FAIL)
raise SystemExit(FAIL)
