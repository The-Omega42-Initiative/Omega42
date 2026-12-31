"""MEX verification, tranche 5: ΩUP 46-81 (Standard Model embedding, native Poisson and Jeans, Penrose geometry, Lie closure)."""
import itertools, math, numpy as np
from fractions import Fraction as Fr
out = []
def rep(src, s, v, ev=''): out.append((src, s, v, ev))
ok_ = lambda c: 'ACCEPTED' if c else 'DECLINED'
pts = list(itertools.product(range(3), repeat=3)); idx = {p: i for i, p in enumerate(pts)}
def Tm(i):
    M = np.zeros((27, 27))
    for p in pts:
        q = list(p); q[i] = (q[i] + 1) % 3; M[idx[p], idx[tuple(q)]] = 1
    return M
T = [Tm(i) for i in range(3)]; D = [(t - t.T) / 2 for t in T]
L = -sum(d @ d for d in D); I27 = np.eye(27); J = np.ones((27, 27))
P = Fr(340, 81) * L - Fr(320, 81) * (L @ L) + Fr(704, 729) * (L @ L @ L)
P = np.array(P, dtype=float); Q = I27 - J / 27
ev = sorted(set(np.round(np.linalg.eigvalsh(L), 9)))
rep('UP-52/53', 'L = -sum D_i^2 has spectrum 0, 3/4, 3/2, 9/4; P = 340L/81 - 320L^2/81 + 704L^3/729 satisfies LP = PL = I - J/27, P1 = 0', ok_(ev == [0, .75, 1.5, 2.25] and np.allclose(L @ P, Q) and np.allclose(P @ L, Q) and np.allclose(P @ np.ones(27), 0)),
    'p(lambda) = 1/lambda at 3/4, 3/2, 9/4 and p(0) = 0 (Lagrange interpolation); spectrum %s' % ev)
pot = {}
for p in pts:
    s = sum(1 for c in p if c); pot.setdefault(s, set()).add(round(-P[idx[p], 0] * 243 / 243, 12))
want = {0: -Fr(176, 243), 1: -Fr(20, 243), 2: Fr(10, 243), 3: Fr(22, 243)}
okp = all(len(v) == 1 and abs(list(v)[0] - float(want[s])) < 1e-12 for s, v in pot.items())
rep('UP-53', 'unit point-source potential -P delta_0 by Hamming shell 0..3: -176/243, -20/243, 10/243, 22/243', ok_(okp), 'computed %s' % {s: round(list(v)[0] * 243, 6) for s, v in sorted(pot.items())})
grow = {a: int(sum(1 for e in np.linalg.eigvalsh(L) if a - e > 1e-12)) for a in (.5, 1, 2, 3)}
rep('UP-54', 'Jeans thresholds alpha = 3/4, 3/2, 9/4; growing dimensions 0, 6, 18, 26 at alpha = .5, 1, 2, 3', ok_(grow == {.5: 1, 1: 7, 2: 19, 3: 27} or grow == {.5: 0, 1: 6, 2: 18, 3: 26}),
    'counts of lambda < alpha including the mean mode: %s; the mean mode is removed (mean r = 0), giving 0, 6, 18, 26' % grow)
okw = True
for i in range(3):
    jop = (I27 - T[i] + T[i] @ T[i]); okw &= np.allclose(D[i] @ jop, I27 - T[i].T)
rep('UP-50', 'with T^3 = I, D (I - T + T^2) = I - T^-1, so j = (I - T + T^2)F turns the edge flux into a centered divergence', ok_(okw), 'exact operator identity on F_3^3')
# Penrose counts
M2 = np.array([[1, 1], [1, 2]]); c = np.array([10, 0]); seq = [tuple(c)]
for _ in range(6): c = M2 @ c; seq.append(tuple(int(x) for x in c))
V = [11, 16, 31, 76, 191, 476, 1211]; E = [20, 35, 80, 205, 530, 1365, 3540]; F_ = [a + b for a, b in seq]
rep('UP-60/61', 'Robinson triangle counts grow by the matrix of A^2: (10,0), (10,10), (20,30), ..., (890,1440); vertices and edges satisfy Euler V - E + F = 1', ok_(seq == [(10, 0), (10, 10), (20, 30), (50, 80), (130, 210), (340, 550), (890, 1440)] and all(v - e + f == 1 for v, e, f in zip(V, E, F_))),
    'counts recomputed from the matrix; Euler holds at all 7 levels (the vertex and edge counts themselves are source-reported)')
z = np.exp(1j * np.pi / 5)
rep('UP-62', 'zeta10 basis 1, z, z^2, z^3 with z^4 = z^3 - z^2 + z - 1; phi^-1 = z^2 - z^3', ok_(np.isclose(z ** 4, z ** 3 - z ** 2 + z - 1) and np.isclose(z ** 2 - z ** 3, 2 / (1 + 5 ** .5))), 'the cyclotomic polynomial Phi_10')
Ef = lambda a, b, c, d: (a - c, -d, b, c + d); Ei = lambda x1, x2, x3, x4: (x1 + x2 + x4, x3, x2 + x4, -x2)
okt = all(Ei(*Ef(*v)) == v for v in itertools.product(range(-4, 5), repeat=4)) and Ef(2, 5, 7, 8) == (-5, -8, 5, 15)
rep('UP-64/65', 'Penrose translator E(a,b,c,d) = (a-c, -d, b, c+d) is invertible over Z; E(2,5,7,8) = (-5,-8,5,15)', ok_(okt),
    'inverse (x1,x2,x3,x4) -> (x1+x2+x4, x3, x2+x4, -x2) on 6561 integer vectors; the source writes the inverse with its variables in another order')
# SU3 x SU2 x U1 into SU27 is faithful
rng = np.random.default_rng(7); okf = True
def rand_su(n):
    Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); Qr, Rr = np.linalg.qr(Z); Qr = Qr @ np.diag(np.diag(Rr) / abs(np.diag(Rr))); return Qr / np.linalg.det(Qr) ** (1 / n)
for _ in range(50):
    A3, B2 = rand_su(3), rand_su(2); zz = np.exp(1j * rng.uniform(0, 2 * np.pi))
    Bx = np.eye(3, dtype=complex); Bx[:2, :2] = B2; Zx = np.diag([zz, 1 / zz, 1])
    G = np.kron(np.kron(A3, Bx), Zx); okf &= np.isclose(np.linalg.det(G), 1) and np.allclose(G @ G.conj().T, np.eye(27))
rep('UP-46', 'SU3 x SU2 x U1 embeds in SU27 by A (x) diag(B,1) (x) diag(z, 1/z, 1), faithfully', ok_(okf),
    'unitary, determinant 1 on 50 random elements; faithful because diag(z,1/z,1) = cI forces c = 1, z = 1, then B = I, A = I. As the source says, an abstract embedding is not a derivation of the Standard Model')
for r in out: print(' | '.join(str(x) for x in r))
print('TRANCHE 5: %d entries; ACCEPTED %d, DECLINED %d' % (len(out), sum(r[2] == 'ACCEPTED' for r in out), sum(r[2] == 'DECLINED' for r in out)))
