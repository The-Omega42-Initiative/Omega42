"""CB-898: ΩGEOMETRIA v0.1 applied to four problems, and ChatGPT's ΩGEOMETRY V transport (0114cb50) recomputed.
G1 symmetry detection in noisy planar patterns (crystal vs quasicrystal): pentagonal rings (Penrose-type), triangular lattice,
   square lattice, random points; noise 0 to 10 percent of the spacing, 200 trials each; the instrument returns the order and
   its level.
G2 sequence identification: Fibonacci, Lucas, F_2n, powers of 2, 5^n, F_n + L_n, 3 F_n + 1 (native plus an offset), Pell, tribonacci, Padovan, squares, random.
G3 counting designs up to symmetry: binary necklaces and bracelets of length 4..16 by canonical forms, checked against Burnside.
G4 completeness: the homometric pair {0, 1, 4, 10, 12, 17}, {0, 1, 8, 11, 13, 17} has equal distance multisets and is not
   congruent: the Euclidean module's invariant is incomplete, as declared.
G5 ChatGPT ΩGEOMETRY V D2: R = T^2 is an involution, P+- = (I +- R)/2 are E-orthogonal, the chain map U conserves the summed E,
   the stated inverse holds, packets move one site per step; exact checks mod 3^k (k = 1..3) on 6-site rings. Control: the same
   conservation holds with T replaced by R or by the identity: it comes from the orthogonal split and the shift, not from T.
"""
import math, random, itertools
import numpy as np
import sympy as sp
from omegageometria import REGISTRY, symmetry, identify, canonical, burnside, certify_distance_multiset
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
phi = (1 + 5 ** .5) / 2; rng = np.random.default_rng(8)
def pent():
    P = [(0, 0)]
    for r, off in ((1, 0), (phi, math.pi / 5), (phi ** 2, 0), (phi ** 3, math.pi / 5)):
        P += [(r * math.cos(off + 2 * math.pi * j / 5), r * math.sin(off + 2 * math.pi * j / 5)) for j in range(5)]
    return np.array(P)
def tri(R=3.2):
    return np.array([(i + j / 2, j * 3 ** .5 / 2) for i in range(-5, 6) for j in range(-5, 6) if (i + j / 2) ** 2 + (j * 3 ** .5 / 2) ** 2 <= R * R])
def sq(R=3.2):
    return np.array([(i, j) for i in range(-4, 5) for j in range(-4, 5) if i * i + j * j <= R * R])
def rnd():
    t = rng.uniform(0, 2 * math.pi, 37); r = 3 * np.sqrt(rng.uniform(0, 1, 37)); return np.c_[r * np.cos(t), r * np.sin(t)]
pats = {'pentagonal rings': (pent, 5), 'triangular lattice': (tri, 6), 'square lattice': (sq, 4), 'random': (rnd, 1)}
table = {}
for name, (g, truth) in pats.items():
    row = []
    for sig in (0, 0.02, 0.05, 0.1):
        hits = 0
        for _ in range(200):
            P = g(); spc = np.median(np.sort(np.linalg.norm(P[:, None] - P[None], axis=2), 1)[:, 1])
            n, lvl = symmetry(P + rng.normal(0, sig * spc, P.shape)); hits += n == truth
        row.append(hits / 200)
    table[name] = row
    print('   %-20s true order %2d (%s): accuracy at noise 0, 2, 5, 10 %%: %s' % (name, truth, symmetry(g())[1] if truth > 1 else 'none', row))
ok = all(table[k][0] == 1.0 and table[k][1] >= 0.95 for k in pats) and symmetry(pent())[1].startswith('contained') and symmetry(tri())[1].startswith('related') and symmetry(sq())[1].startswith('derived')
check('G1 symmetry detection: exact at zero noise, at least 95 percent at 2 percent noise; levels pentagonal contained, sixfold related, fourfold derived', ok)
def lin(a, b, p, q, n=24):
    s = [a, b]
    while len(s) < n: s.append(p * s[-1] + q * s[-2])
    return s
F = lin(0, 1, 1, 1); seqs = {
    'Fibonacci': F, 'Lucas': lin(2, 1, 1, 1), 'F_2n': [F[2 * i] for i in range(12)], 'powers of 2': [2 ** i for i in range(20)],
    '3 F_n + 1': [3 * f + 1 for f in F], '5^n': [5 ** i for i in range(16)], 'F_n + L_n': [F[i] + lin(2, 1, 1, 1)[i] for i in range(24)], 'Pell': lin(0, 1, 2, 1), 'tribonacci': None, 'Padovan': None, 'squares': [i * i for i in range(20)], 'random': [int(x) for x in rng.integers(0, 100, 24)]}
t = [0, 0, 1]
while len(t) < 24: t.append(t[-1] + t[-2] + t[-3])
seqs['tribonacci'] = t
p_ = [1, 1, 1]
while len(p_) < 24: p_.append(p_[-2] + p_[-3])
seqs['Padovan'] = p_
ids = {k: identify(v) for k, v in seqs.items()}
for k, v in ids.items(): print('   %-12s %s' % (k, v))
ok = ids['Fibonacci']['level'].startswith('derived') and ids['Lucas']['level'].startswith('derived') and ids['F_2n']['level'].startswith('derived') \
     and ids['powers of 2']['level'] == 'derived (vortex circuit)' and ids['Pell']['level'] == 'outside (field Q(sqrt 2))' and ids['tribonacci']['order'] == 3 \
     and ids['Padovan']['order'] == 3 and ids['5^n']['level'] == 'derived (vortex circuit reversed)' and identify([7 ** i for i in range(16)])['level'] == 'outside (scalar 7)' and ids['F_n + L_n']['level'].startswith('derived') and ids['squares']['order'] == 3 and ids['random']['order'] is None and ids['3 F_n + 1']['level'] == 'derived with an adopted offset (constant offset + native units of Z[phi])' and ids['squares']['level'].startswith('outside (polynomial growth') and ids['tribonacci']['level'] == 'outside (degree 3 field)'
check('G2 sequence identification: native, vortex, outside and controls separated', ok)
ok = True; counts = []
for n in range(4, 17):
    words = list(itertools.product((0, 1), repeat=n))
    c1 = len({canonical(list(w)) for w in words}); c2 = len({canonical(list(w), True) for w in words})
    ok &= c1 == burnside(n) and c2 == burnside(n, dihedral=True); counts.append((n, c1, c2))
check('G3 canonical forms agree with Burnside, n = 4..16', ok, 'n = 12: %d necklaces, %d bracelets' % counts[8][1:])
same, cong = certify_distance_multiset([0, 1, 4, 10, 12, 17], [0, 1, 8, 11, 13, 17])
ok = same and not cong and REGISTRY['euclidean']['complete'] is False and REGISTRY['native-3adic']['complete'] is True
check('G4 homometric pair: same distance multiset, not congruent; the Euclidean invariant is declared incomplete', ok)
M = sp.Matrix([[1, -1, 0, 0], [1, -1, 0, 1], [1, 0, -1, 1], [0, 0, -1, 1]])   # T of ΩGEOMETRY IV (CB-897 M4)
R = M ** 2; I4 = sp.eye(4)
G = sum(((M ** j).T * (M ** j) for j in range(4)), sp.zeros(4))
Pp, Pm = (I4 + R) / 2, (I4 - R) / 2
ok = R * R == I4 and R != I4 and R != -I4 and M.T * G * M == G and Pp.T * G * Pm == sp.zeros(4) and Pp * M == M * Pp
def U(x, T=M):   # x: list of column vectors on a ring of L sites
    L = len(x); return [T * (Pp * x[(j - 1) % L] + Pm * x[(j + 1) % L]) for j in range(L)]
def Uinv(y, T=M):
    L = len(y); Ti = T.inv(); return [Ti * (Pp * y[(j + 1) % L] + Pm * y[(j - 1) % L]) for j in range(L)]
E = lambda x: sum((v.T * G * v)[0] for v in x)
rr = random.Random(5); L = 6
for _ in range(20):
    x = [sp.Matrix([rr.randint(-5, 5) for _ in range(4)]) for _ in range(L)]
    y = U(x); ok &= E(y) == E(x) and Uinv(y) == x
pulse = [sp.zeros(4, 1) for _ in range(L)]; pulse[0] = Pp * sp.Matrix([1, 0, 0, 0])
y = U(pulse); ok &= all(y[j] == sp.zeros(4, 1) for j in range(L) if j != 1)
pulse2 = [sp.zeros(4, 1) for _ in range(L)]; pulse2[0] = Pm * sp.Matrix([1, 0, 0, 0])
y2 = U(pulse2); ok &= all(y2[j] == sp.zeros(4, 1) for j in range(L) if j != L - 1)
nmod = 0
for k in (1, 2, 3):
    m = 3 ** k; i2 = pow(2, -1, m)
    Ppm = ((I4 + R) * i2).applyfunc(lambda e: e % m); Pmm = ((I4 - R) * i2).applyfunc(lambda e: e % m)
    ok &= ((Ppm * Ppm - Ppm).applyfunc(lambda e: e % m) == sp.zeros(4)) and ((Ppm * Pmm).applyfunc(lambda e: e % m) == sp.zeros(4)) and ((Ppm + Pmm - I4).applyfunc(lambda e: e % m) == sp.zeros(4))
    nmod += 1
# control: maps with no clock and no fivefold rotation in them: T' = R (order 2) and T' = I (no coin at all)
for Tc in (R, I4):
    ok &= Tc.T * G * Tc == G and Tc * R == R * Tc and Tc != M
    x = [sp.Matrix([rr.randint(-5, 5) for _ in range(4)]) for _ in range(L)]
    ok &= E(U(x, Tc)) == E(x)
check('G5 ChatGPT V: R involution, P+- E-orthogonal, E conserved and inverse exact on 6-site rings, packets move one site each way, projections valid mod 3^k (k = 1..3); controls T\' = R and T\' = I also conserve', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
