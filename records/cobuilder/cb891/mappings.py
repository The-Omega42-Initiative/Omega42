"""CB-891: ΩCOMPLETION — the residual theorem (ChatGPT fd90cc8b) and four successful mappings of outside systems.
Each mapping is exact, is stated before any damage is applied, uses deliberate damage and a non-Fibonacci control,
and reports what the reference recovers. Exact rationals throughout unless noise is named.

R1 (D, ChatGPT D1) residual theorem: for a target cycle of length L mapped into W_k, residuals r are feasible iff
   S = sum A^(L-1-i) r_i lies in im(I - A^L); each feasible array has |ker(I - A^L)| maps. If 8 does not divide L every
   array is feasible with a unique map; if 8 | L the feasible fraction is 3^(-2h), h = min(k, 1 + v3(L/8)).
R2 (D, Latimer-MacDuffee with class number 1 of Z[phi]) relational criterion: an integer matrix is integrally
   conjugate to A iff its trace is 1 and its determinant -1, and to A^2 iff trace 3 and determinant 1; every such matrix
   with entries in [-4, 4] has an explicit conjugator in GL_2(Z) (search with entries <= 12).
M1 Age-structured population (Fibonacci's rabbits as a Leslie model): J' = A_dult, A' = A + J. The census vector evolves
   by a matrix integrally conjugate to A, and the total N obeys N(t+2) = N(t+1) + N(t). A missing census year is
   completed uniquely; a cull of c pairs after year j leaves the residual signature (-c, -c) at t = j-1, j, which gives
   j and c; a population with
   fecundity 2 is rejected (residual nonzero on clean data).
M2 Ladder network of unit resistors (series 1, shunt 1): node voltages obey V(n+1) = 3V(n) - V(n-1); the stage transfer
   matrix has trace 3 and determinant 1 and is integrally conjugate to A^2 (eigenvalues phi^(+-2)). A changed shunt
   resistor at node j gives one nonzero residual, from which j and the new value are recovered exactly; a changed series
   resistor gives a paired signature at j, j+1; every single fault (12 stages, values 1/2, 2, 3) is located and typed.
   Relational test: any passive ladder has det 1 (reciprocity) and trace 2 + Rs/Rp, so the reference applies iff
   Rs = Rp; a ladder with Rs/Rp = 2 is rejected. With measurement noise 1e-9 a threshold keeps false alarms at 0 of 200.
M3 Fibonacci substitution word (the one-dimensional quasicrystal, real place): a -> ab, b -> a. Letter counts after n
   substitutions are A^n (1, 0) up to the swap; every factor of length L has (#b) in {floor, ceil}(L/phi^2) (balance).
   A single flipped letter lies in the intersection of the unbalanced windows, which has one or two positions. Balance
   alone leaves two admissible completions in some cases (an ab/ba swap is also balanced: the "multiple completions"
   outcome); the stronger real-place reference, the cut-and-project test b(n) = floor((n+1)/phi^2 + rho) - floor(n/phi^2
   + rho) for some rho (scanned on a grid of 200000 values), selects the true one in 10 of the 12 ambiguous cases from the
   233 letters; in the other 2 both completions are consistent with every observation, and a longer observation (377
   letters) resolves them: "multiple completions" turned into a unique one by more data. A random word of the
   same density is rejected (unbalanced windows everywhere).
M4 Arnold's cat map on the torus: its points with denominator 3^k form an invariant set on which it is A^2 on W_k
   exactly; the predicted period of every primitive such point, 4 3^(k-1), is the observed one (k = 1..5).
"""
import itertools, math, random
from fractions import Fraction as Fr
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def matmul(X, Y, m=None):
    Z = [[X[i][0] * Y[0][j] + X[i][1] * Y[1][j] for j in range(2)] for i in range(2)]
    return [[v % m for v in r] for r in Z] if m else Z
def matpow(X, e, m=None):
    Rm = [[1, 0], [0, 1]]
    while e:
        if e & 1: Rm = matmul(Rm, X, m)
        X = matmul(X, X, m); e >>= 1
    return Rm
A = [[0, 1], [1, 1]]
def v3(n):
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
ok = True; note = []
for k in (1, 2, 3):
    m = 3 ** k; pts = list(itertools.product(range(m), repeat=2))
    for L in (5, 7, 8, 16, 24, 40, 72):
        AL = matpow(A, L, m); IA = [[(int(i == j) - AL[i][j]) % m for j in range(2)] for i in range(2)]
        img = {((IA[0][0] * x + IA[0][1] * y) % m, (IA[1][0] * x + IA[1][1] * y) % m) for x, y in pts}
        ker = sum(1 for x, y in pts if (IA[0][0] * x + IA[0][1] * y) % m == 0 and (IA[1][0] * x + IA[1][1] * y) % m == 0)
        if L % 8:
            ok &= len(img) == m * m and ker == 1
        else:
            h = min(k, 1 + v3(L // 8)); ok &= len(img) * 3 ** (2 * h) == m * m and ker == 3 ** (2 * h)
        note.append('k=%d L=%d: feasible %d/%d, maps %d' % (k, L, len(img), m * m, ker))
check('R1 residual theorem: feasible fraction 1 if 8 does not divide L, 3^(-2h) if it does; |ker| maps per array', ok, '; '.join(n for n in note if 'k=2' in n))
def conj_to(M, B, bound=12):
    for a, b, c, d in itertools.product(range(-bound, bound + 1), repeat=4):
        if a * d - b * c not in (1, -1): continue
        Pm = [[a, b], [c, d]]
        if matmul(M, Pm) == matmul(Pm, B): return Pm
    return None
ok = True; cnt = 0
for a, b, c, d in itertools.product(range(-4, 5), repeat=4):
    tr, dt = a + d, a * d - b * c
    for target, (T0, D0) in ((A, (1, -1)), (matmul(A, A), (3, 1))):
        if (tr, dt) == (T0, D0):
            cnt += 1; ok &= conj_to([[a, b], [c, d]], target) is not None
check('R2 every integer matrix (entries in [-4, 4]) with trace 1, det -1 is conjugate to A, and with trace 3, det 1 to A^2, in GL_2(Z)', ok, '%d matrices' % cnt)
def leslie(J0, A0, T, f=1, cull=None):
    J, Ad = J0, A0; out = []
    for t in range(T):
        out.append((J, Ad))
        J, Ad = f * Ad, Ad + J
        if cull and cull[0] == t: Ad -= cull[1]
    return out
N = [j + a for j, a in leslie(1, 0, 16)]
P = [[1, 1], [1, 0]]
ok = all(N[t + 2] == N[t + 1] + N[t] for t in range(14))
ok &= matmul([[0, 1], [1, 0]], matmul([[1, 1], [1, 0]], [[0, 1], [1, 0]])) == [[0, 1], [1, 1]]
miss = list(N); j = 7; miss[j] = None
cands = [c for c in range(0, 10 ** 4) if all((miss[t + 2] if t + 2 != j else c) == (miss[t + 1] if t + 1 != j else c) + (miss[t] if t != j else c) for t in range(14))]
ok &= cands == [N[j]]
found = []
for jj in range(2, 12):
    for c in (1, 2, 3):
        Nc = [a + b for a, b in leslie(1, 0, 16, cull=(jj, c))]
        r = [Nc[t + 2] - Nc[t + 1] - Nc[t] for t in range(14)]
        nz = [t for t in range(14) if r[t]]
        found.append((jj, c, nz, r[nz[0]] if nz else 0))
ok_cull = all(nz == [jj - 1, jj] and -val == c for jj, c, nz, val in found)
Nf = [a + b for a, b in leslie(1, 0, 16, f=2)]
reject = sum(1 for t in range(14) if Nf[t + 2] != Nf[t + 1] + Nf[t]) > 10
check('M1 population: total obeys the Fibonacci law; missing year completed uniquely; a cull is located and sized; fecundity 2 rejected', ok and ok_cull and reject,
      'cull signatures (year, pairs, first nonzero residual, size): %s' % found[:3])
def ladder(Rs, Rp, n=12):
    # nodes 0..n; V0 = 1 (source); series Rs[i] between node i and i+1; shunt Rp[i] at node i (i >= 1); end node n open
    import sympy as sp
    V = sp.symbols('v1:%d' % (n + 1)); Vs = [sp.Integer(1)] + list(V); eqs = []
    for i in range(1, n + 1):
        left = (Vs[i - 1] - Vs[i]) / Rs[i - 1]
        right = ((Vs[i] - Vs[i + 1]) / Rs[i]) if i < n else 0
        eqs.append(sp.Eq(left, right + Vs[i] / Rp[i]))
    sol = sp.solve(eqs, V, dict=True)[0]
    return [Fr(1)] + [Fr(str(sol[v])) for v in V]
n = 12
clean = ladder([1] * n, [None] + [1] * n)
resid = lambda V: [V[i + 1] - 3 * V[i] + V[i - 1] for i in range(1, n)]
ok = all(r == 0 for r in resid(clean))
T = [[0, 1], [-1, 3]]; A2 = matpow(A, 2); Pm = [[1, 0], [1, 1]]   # T P = P A^2 ?
Pinv = [[1, 0], [-1, 1]]
ok &= matmul(Pinv, matmul(T, Pm)) == A2 and T[0][0] + T[1][1] == 3
types = []
for j in range(2, n - 1):
    for val in (Fr(1, 2), Fr(2), Fr(3)):
        Rp = [None] + [1] * n; Rp[j] = val; V = ladder([1] * n, Rp); r = resid(V)
        nz = [i + 1 for i, x in enumerate(r) if x != 0]
        est = 1 / (1 + r[j - 1] / V[j]) if nz == [j] else None
        types.append(nz == [j] and est == val)
        Rs = [1] * n; Rs[j] = val; V = ladder(Rs, [None] + [1] * n); r = resid(V)
        nz = [i + 1 for i, x in enumerate(r) if x != 0]
        types.append(nz == [j, j + 1])
ok_f = all(types)
ctrl = ladder([2] * n, [None] + [1] * n); rej = sum(1 for x in resid(ctrl) if x != 0) >= n - 2
rng = random.Random(891); fa = 0; det = 0
for trial in range(200):
    noisy = [float(v) + rng.gauss(0, 1e-9) for v in clean]
    if max(abs(noisy[i + 1] - 3 * noisy[i] + noisy[i - 1]) for i in range(1, n)) > 1e-7: fa += 1
Rp = [None] + [1] * n; Rp[6] = Fr(11, 10); faulty = [float(v) for v in ladder([1] * n, Rp)]
for trial in range(200):
    noisy = [v + rng.gauss(0, 1e-9) for v in faulty]
    if max(abs(noisy[i + 1] - 3 * noisy[i] + noisy[i - 1]) for i in range(1, n)) > 1e-7: det += 1
check('M2 unit ladder: residual zero; transfer conjugate to A^2; every single fault located, typed, shunt value recovered; Rs/Rp = 2 rejected; noise 1e-9: false alarms 0/200, a 10% shunt fault detected 200/200',
      ok and ok_f and rej and fa == 0 and det == 200, 'false alarms %d/200, detections %d/200' % (fa, det))
w = 'a'
for _ in range(12): w = ''.join('ab' if c == 'a' else 'a' for c in w)
w = w[:233]
counts_ok = True; s = 'a'
for k in range(1, 12):
    s = ''.join('ab' if c == 'a' else 'a' for c in s)
    Mk = matpow([[1, 1], [1, 0]], k); counts_ok &= (s.count('a'), s.count('b')) == (Mk[0][0], Mk[1][0])
phi = (1 + 5 ** .5) / 2; g = 1 / phi ** 2
def unbalanced(word, Lmax=40):
    bad = []
    for L in range(2, Lmax):
        lo, hi = math.floor(L * g), math.ceil(L * g)
        for i in range(len(word) - L + 1):
            nb = word[i:i + L].count('b')
            if not (lo <= nb <= hi): bad.append((i, i + L - 1))
    return bad
import numpy as np
RH = np.linspace(0, 1, 200001)[:-1][:, None]
def mech_ok(word):
    # the cut-and-project (mechanical) test at the real place: b at n iff floor((n+1)g + rho) - floor(n g + rho) = 1
    n_ = np.arange(len(word)); want = np.array([1 if c == 'b' else 0 for c in word])
    return bool(((np.floor((n_ + 1) * g + RH) - np.floor(n_ * g + RH)) == want).all(axis=1).any())
ok = counts_ok and unbalanced(w) == [] and mech_ok(w)
loc = True; exact = pair = amb = still = 0
wl = 'a'
for _ in range(14): wl = ''.join('ab' if c == 'a' else 'a' for c in wl)
wl = wl[:377]
flip = lambda c: 'a' if c == 'b' else 'b'
for p in range(20, 213):
    y = list(w); y[p] = flip(y[p]); bad = unbalanced(''.join(y))
    if not bad: loc = False; break
    lo = max(i for i, _ in bad); hi = min(j for _, j in bad)
    cand = list(range(lo, hi + 1)); loc &= p in cand and len(cand) <= 2
    exact += len(cand) == 1; pair += len(cand) == 2
    fixes = [q for q in cand if not unbalanced(''.join(y[:q] + [flip(y[q])] + y[q + 1:]))]
    loc &= p in fixes
    if len(fixes) > 1:
        amb += 1
        mech = [q for q in fixes if mech_ok(''.join(y[:q] + [flip(y[q])] + y[q + 1:]))]
        if len(mech) > 1:
            still += 1   # both completions consistent with 233 letters: observe more (377 letters)
            yl = list(wl); yl[p] = flip(yl[p])
            mech = [q for q in mech if mech_ok(''.join(yl[:q] + [flip(yl[q])] + yl[q + 1:]))]
        loc &= mech == [p]
rnd = ''.join('b' if rng.random() < g else 'a' for _ in range(233)); badr = unbalanced(rnd)
spread = len({i // 20 for i, _ in badr}) >= 10
check('M3 Fibonacci word: counts = A^n; balanced and mechanical; every interior flip localized to <= 2 positions; balance leaves 2 completions in some cases, the cut-and-project test selects the true one; random word rejected', ok and loc and spread,
      'localized to one position %d, to two %d (of 193); balance alone ambiguous in %d; the mechanical test resolves %d with 233 letters and the remaining %d with 377; random word: %d unbalanced windows over %d of 12 blocks' % (exact, pair, amb, amb - still, still, len(badr), len({i // 20 for i, _ in badr})))
ok = True
for k in range(1, 6):
    m = 3 ** k; C = [[2, 1], [1, 1]]
    for x in [(1, 0), (0, 1), (1, 1), (2, 5 % m)]:
        y = x; t = 0
        while True:
            y = ((C[0][0] * y[0] + C[0][1] * y[1]) % m, (C[1][0] * y[0] + C[1][1] * y[1]) % m); t += 1
            if y == x: break
        ok &= t == 4 * 3 ** (k - 1)
    ok &= matmul(A, A) == [[1, 1], [1, 2]] and [[1, 1], [1, 2]] == matmul([[0, 1], [1, 0]], matmul(C, [[0, 1], [1, 0]]))
check('M4 cat map on 3^k-torsion points = A^2 on W_k (up to the coordinate swap); primitive periods 4 3^(k-1) (k = 1..5)', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
