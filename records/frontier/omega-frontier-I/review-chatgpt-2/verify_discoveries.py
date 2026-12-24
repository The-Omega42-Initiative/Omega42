"""verify_discoveries.py -- independent checks of ChatGPT's two follow-up derivations (OmegaFRONTIER I) and of the
question whether the small-valuation checks of Theorem T can be replaced by a proof.

D1  the cubic part of Sigma^12 - id at p = (0, -1) factorises as A(w) = 4 Q(w) (I - 2J) w, Q(s, t) = s^2 - st + t^2,
    J = [[1, -1], [1, 0]]; and the valuation identity v_pi(A(w)) = 3 v_pi(w) + 1 follows from v_pi(Q(w)) = 2 v_pi(w)
    and v_pi(I - 2J) = 1 (norm 3).  ChatGPT's factorisation I - 2J = (I + J)(I - J) is tested separately.
D2  for an integral polynomial return map G(u) = u + pH(u), Delta_G^n f lies in p^n Z[u]; with decimation by the order
    of the affine reduction of the return map in AGL(2, 3), every Sigma_1 cycle's decimated observable sequence has
    Newton coefficients 0 mod 3^k for n >= k.  Coefficientwise versus pointwise congruence: a negative control.
R   jet valuations of Sigma^12 - id at p in degrees 4 to 8: whether they make the exhaustive small-valuation check
    unnecessary."""
import itertools, random, sys
import taylor as T
import lift_analysis as LA

def mm(A, B): return ((A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]), (A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]))
def mv(A, w): return (A[0][0]*w[0]+A[0][1]*w[1], A[1][0]*w[0]+A[1][1]*w[1])
I2 = ((1, 0), (0, 1)); J = ((1, -1), (1, 0))
def lin(a, M, b, N): return tuple(tuple(a*M[i][j] + b*N[i][j] for j in range(2)) for i in range(2))
def v3(n, cap=99):
    if n == 0: return cap
    v = 0
    while n % 3 == 0: n //= 3; v += 1
    return v
def vpi_vec(y, cap=99):
    a = min(v3(y[0]), v3(y[1]))
    if a >= cap: return 2 * cap
    y0, y1 = y[0] // 3 ** a, y[1] // 3 ** a
    return 2 * a + (1 if (y0 + y1) % 3 == 0 else 0)

ok = True
X, Y = T.expansion((0, -1), 12, D=3)
A = (T.by_degree(X)[3], T.by_degree(Y)[3])
Aev = lambda w: (sum(c * w[0]**i * w[1]**j for (i, j), c in A[0].items()), sum(c * w[0]**i * w[1]**j for (i, j), c in A[1].items()))
Q = lambda w: w[0]**2 - w[0]*w[1] + w[1]**2
M = lin(1, I2, -2, J)
d1 = all(Aev(w) == tuple(4 * Q(w) * c for c in mv(M, w)) for w in itertools.product(range(-9, 10), repeat=2))
print('D1a  A(w) = 4 Q(w) (I - 2J) w on a 19 x 19 integer box:', d1); ok &= d1
JJ = mm(J, J)
print('D1b  J^2 - J + I = 0:', lin(1, JJ, -1, J) == lin(-1, I2, 0, I2))
fac = mm(lin(1, I2, 1, J), lin(1, I2, -1, J))
print('     (I + J)(I - J) =', fac, '; I - 2J =', M, '; equal:', fac == M, '(ChatGPT\'s factorisation)')
fac2 = tuple(tuple(-x for x in row) for row in mm(J, lin(1, I2, 1, J)))
print('     -J (I + J) =', fac2, '; equal to I - 2J:', fac2 == M, '(a correct factorisation: uniformiser times the unit -J)')
ok &= fac2 == M
det = lambda N: N[0][0]*N[1][1] - N[0][1]*N[1][0]
print('D1c  det(I - 2J) = %d (norm 3, so v_pi = 1); det(I - J) = %d (unit)' % (det(M), det(lin(1, I2, -1, J))))
ok &= det(M) == 3
qv = all(2 * v3(Q(w)) == vpi_vec(w) * 1 for w in itertools.product(range(-13, 14), repeat=2) if w != (0, 0))
# v_pi(Q(w)) = 2 v_pi(w) means v_3(Q(w)) = v_pi(w) (v_pi(3) = 2)
qv = all(v3(Q(w)) == vpi_vec(w) for w in itertools.product(range(-13, 14), repeat=2) if w != (0, 0))
print('D1d  v_3(Q(w)) = v_pi(w), i.e. v_pi(Q(w)) = 2 v_pi(w), for every w != 0 in a 27 x 27 box:', qv); ok &= qv
d1e = all(vpi_vec(Aev(w)) == 3 * vpi_vec(w) + 1 for w in itertools.product(range(-13, 14), repeat=2) if w != (0, 0))
print('D1e  hence v_pi(A(w)) = 3 v_pi(w) + 1 (rechecked on the box):', d1e); ok &= d1e

# R: jet valuations of H in degrees 4..8
X8, Y8 = T.expansion((0, -1), 12, D=8)
mins = {}
for P in (X8, Y8):
    for d, terms in T.by_degree(P).items():
        if d >= 4:
            mins[d] = min(mins.get(d, 99), min(v3(c) for c in terms.values()))
print('R    minimal 3-adic valuation of the coefficients of H in degrees 4..8:', dict(sorted(mins.items())))
# dominance with coefficient valuations c_d: need 2 c_d + 2 d j > v_pi(A(w)), v_pi(A) <= 6 j + 4, for j = 1 and 2 and d >= 4
need = {j: all(2 * mins.get(d, 0) + 2 * d * j > 6 * j + 4 for d in range(4, 9)) and all(2 * d * j > 6 * j + 4 for d in range(9, 4100)) for j in (1, 2)}
print('     dominance from coefficient valuations for v_3(w) = 1, 2:', need)

# D2: coefficientwise qualification with decimation by ord(A_C) for the level-1 discs
def sig(x, q): return (x[1], (x[0] + x[1] + x[1] * x[1]) % q)
def newton_max(seq, q):
    cur = list(seq); last = -1
    for n in range(len(seq)):
        if cur[0] % q: last = n
        cur = [(cur[i + 1] - cur[i]) % q for i in range(len(cur) - 1)]
    return last
D = {(0, 0): 8, (2, 2): 8, (0, 2): 12, (2, 0): 12}   # level-1 disc -> decimation L1 * ord(A)
rng = random.Random(9)
for k in (4, 5, 6):
    q = 3 ** k; worst = {}
    f = lambda x: (x[0] ** 4 + 5 * x[0] * x[1] ** 2 + 7 * x[1] ** 3 + x[0] + 2) % q
    for o in LA.cycles(k, 1):
        x = o[0]; r = (x[0] % 3, x[1] % 3)
        Dd = D.get(r, 30)                                # every other residue lies on the 5-cycle mod 3
        y, seq = x, []
        for m in range(3 * k + 3):
            seq.append(f(y))
            for _ in range(Dd): y = sig(y, q)
        worst[Dd] = max(worst.get(Dd, -1), newton_max(seq, q))
    good = all(v < k for v in worst.values())
    print('D2a  depth %d: every cycle, decimation by L1 * ord(A) (8, 12, 30): largest nonzero Newton index %s < k: %s' % (k, worst, good))
    ok &= good
# D2b: the coefficientwise condition itself.  With x = x0 + 3u, the degree-d term of Sigma^D(x0 + w) contributes 3^(d-1) c u^d
# to G(u) = (Sigma^D(x0 + 3u) - x0)/3, which is 0 mod 3 for d >= 2; so G = id mod 3 coefficientwise iff
# Sigma^D(x0) = x0 mod 9 and D(Sigma^D)(x0) = I mod 3 (the affine reduction of the return map is the identity)
for x0, Dd in (((0, 0), 8), ((-1, -1), 8), ((0, -1), 12), ((1, 1), 30)):
    q81 = 81; x = (x0[0] % q81, x0[1] % q81); Jd = ((1, 0), (0, 1))
    for _ in range(Dd):                                 # exact residues: Sigma^D(x0) mod 81, D(Sigma^D)(x0) mod 9
        Jd = mm(((0, 1), (1, (1 + 2 * x[1]) % 9)), Jd); Jd = tuple(tuple(v % 9 for v in r) for r in Jd)
        x = (x[1], (x[0] + x[1] + x[1] * x[1]) % q81)
    c0 = ((x[0] - x0[0]) % q81, (x[1] - x0[1]) % q81)
    cond = c0[0] % 9 == 0 and c0[1] % 9 == 0 and all((Jd[i][j] - (1 if i == j else 0)) % 3 == 0 for i in range(2) for j in range(2))
    print('D2b  disc of %s, return map Sigma^%d: Sigma^D(x0) - x0 = %s mod 81 (0 mod 9) and Jacobian = I mod 3: coefficientwise identity mod 3: %s' % (
        x0, Dd, c0, cond))
    ok &= cond
# D2c: pointwise is not coefficientwise -- G(u) = u^3 on Z_3 is = u pointwise mod 3 but not coefficientwise
q = 27; seqs = []
for u in range(1, 27):
    s, y = [], u
    for m in range(9): s.append(y % q); y = pow(y, 3, q)
    seqs.append(newton_max(s, q))
print('D2c  negative control: G(u) = u^3 (pointwise = u mod 3, not coefficientwise): largest nonzero Newton index over u: %d (>= k = 3: %s)' % (max(seqs), max(seqs) >= 3))
G2 = lambda u, q: (u + 3 * (u * u + 1)) % q
seq2 = []
for u in range(27):
    s, y = [], u
    for m in range(9): s.append(y); y = G2(y, q)
    seq2.append(newton_max(s, q))
print('     control: G(u) = u + 3(u^2 + 1) (coefficientwise = id mod 3): largest nonzero Newton index %d (< 3: %s)' % (max(seq2), max(seq2) < 3))
print('VERIFY DISCOVERIES:', 'PASS' if ok else 'FAIL')
