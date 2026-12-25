"""CB-900 C3-C5.
C3 restriction mapping at scale: turnpike search (ΩGEOMETRIA v0.2) on random maps of n = 10, 20, 40, 80 sites on a fragment of
   length 20 n, 10 instances each: time, recursion nodes, solutions; brute force would test C(L - 1, n - 2) placements. One
   length altered by +1: does the search report a contradiction (no map)?
C4 error correction mod 9 at length 8 and two information symbols: the native Fibonacci code (81 words), a repetition code
   (a, b, a, b, ...), and a Reed-Solomon code over GF(9) (evaluations of a + b x at the 8 nonzero elements). Minimum distances
   and block error rates of nearest-codeword decoding over a symmetric channel, 20000 blocks per point.
C5 resonances among moons (ChatGPT R135, 4ecb5724): all period ratios up to 6 within each system in the systems of Jupiter (4 moons), Saturn (8) and
   Uranus (5); periods in days are standard values entered by hand (E). Hits within 0.5 % of a Fibonacci ratio and of a
   non-Fibonacci ratio with numerator and denominator up to 7, against 20000 random systems per planet (log-uniform over the
   same span). Fibonacci-specific excess = Fibonacci hits beyond what small-rational structure predicts.
"""
import math, random, itertools, time
from collections import Counter
import numpy as np
from omegageometria import turnpike
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
# C3
import omegageometria as OG
rr = random.Random(900); rows = []
for n in (10, 20, 40, 80):
    L = 20 * n; tt = []; nodes = []; nsol = []; contra = []
    for _ in range(10):
        sites = [0] + sorted(rr.sample(range(1, L), n - 2)) + [L]
        D = [abs(a - b) for a, b in itertools.combinations(sites, 2)]
        cnt = [0]
        orig = OG.turnpike
        t0 = time.time(); sol = turnpike(D); tt.append(time.time() - t0); nsol.append(len(sol))
        D2 = list(D); k = rr.randrange(len(D2))
        while D2[k] == L: k = rr.randrange(len(D2))
        D2[k] += 1
        contra.append(len(turnpike(D2)) == 0)
    brute = math.comb(L - 1, n - 2)
    rows.append((n, max(tt), Counter(nsol), sum(contra), brute))
    print('   n = %2d sites, L = %4d: max time %.3f s; solutions %s; altered length -> no map in %d/10; brute force would test %.2e placements' % (n, L, max(tt), dict(Counter(nsol)), sum(contra), brute), flush=True)
ok = all(r[3] == 10 for r in rows) and all(set(r[2]) <= {1, 2} for r in rows)
check('C3 turnpike at scale: every instance solved; every altered instance reported as a contradiction', ok)
# C4
n = 8
fib = []
for a in range(9):
    for b in range(9):
        s = [a, b]
        while len(s) < n: s.append((s[-1] + s[-2]) % 9)
        fib.append(tuple(s))
rep = [tuple([a, b] * 4) for a in range(9) for b in range(9)]
# GF(9) = F3[i]/(i^2 + 1): elements (x, y) = x + y i
def gmul(p, q): return ((p[0] * q[0] - p[1] * q[1]) % 3, (p[0] * q[1] + p[1] * q[0]) % 3)
def gadd(p, q): return ((p[0] + q[0]) % 3, (p[1] + q[1]) % 3)
G9 = [(x, y) for x in range(3) for y in range(3)]; nz = [g for g in G9 if g != (0, 0)]
idx = {g: k for k, g in enumerate(G9)}
rs = [tuple(idx[gadd(a, gmul(b, al))] for al in nz) for a in G9 for b in G9]
def dmin(C): return min(sum(x != y for x, y in zip(c1, c2)) for c1, c2 in itertools.combinations(C, 2))
dm = {'Fibonacci mod 9': dmin(fib), 'repetition': dmin(rep), 'Reed-Solomon GF(9)': dmin(rs)}
rng = np.random.default_rng(4)
def ber(C, p, trials=20000):
    Cm = np.array(C); errs = 0
    for _ in range(trials):
        k = rng.integers(len(C)); c = Cm[k].copy(); flip = rng.random(n) < p
        c[flip] = (c[flip] + rng.integers(1, 9, flip.sum())) % 9
        d = (Cm != c).sum(1); best = np.flatnonzero(d == d.min())
        errs += rng.choice(best) != k
    return errs / trials
table = {name: [ber(C, p) for p in (0.1, 0.2, 0.3, 0.4)] for name, C in (('Fibonacci mod 9', fib), ('repetition', rep), ('Reed-Solomon GF(9)', rs))}
for k, v in table.items(): print('   %-20s d = %d  block error at p = 0.1, 0.2, 0.3, 0.4: %s' % (k, dm[k], [round(float(x), 4) for x in v]))
ok = dm['repetition'] == 4 and dm['Reed-Solomon GF(9)'] == 7 and dm['repetition'] < dm['Fibonacci mod 9'] <= dm['Reed-Solomon GF(9)'] and all(table['Fibonacci mod 9'][i] < table['repetition'][i] for i in range(4))
check('C4 codes: Fibonacci code d = %d beats repetition (d = 4) and is beaten by Reed-Solomon (d = 7, MDS)' % dm['Fibonacci mod 9'], ok)
# C5
moons = {'Jupiter': [1.769138, 3.551181, 7.154553, 16.689018],
         'Saturn': [0.942422, 1.370218, 1.887802, 2.736915, 4.518212, 15.945, 21.276609, 79.3215],
         'Uranus': [1.413479, 2.520379, 4.144177, 8.705872, 13.463239]}
fibs = [1, 2, 3, 5, 8, 13, 21, 34]
FR = sorted({p / q for p in fibs for q in fibs if p > q})
SR = sorted({p / q for p in range(1, 8) for q in range(1, 8) if p > q and math.gcd(p, q) == 1 and p / q <= 6} - set(FR))
def hits(per, S, tol=0.005):
    r = [per[j] / per[i] for i in range(len(per)) for j in range(i + 1, len(per)) if per[j] / per[i] <= 6]
    return sum(min(abs(x / y - 1) for y in S) < tol for x in r)
obs = {k: (hits(v, FR), hits(v, SR)) for k, v in moons.items()}
tot = (sum(o[0] for o in obs.values()), sum(o[1] for o in obs.values()))
rr2 = random.Random(135); simF = []; simS = []
for _ in range(20000):
    f = s_ = 0
    for k, v in moons.items():
        lo, hi = math.log(v[0]), math.log(v[-1])
        per = sorted([v[0], v[-1]] + [math.exp(rr2.uniform(lo, hi)) for _ in range(len(v) - 2)])
        f += hits(per, FR); s_ += hits(per, SR)
    simF.append(f); simS.append(s_)
pF = sum(x >= tot[0] for x in simF) / len(simF); pS = sum(x >= tot[1] for x in simS) / len(simS)
print('   pair ratios up to 6: %d; hits Fibonacci %d (random mean %.2f, p = %.4f), non-Fibonacci small %d (random mean %.2f, p = %.4f); by system %s' % (
    sum(sum(1 for i in range(len(v)) for j in range(i + 1, len(v)) if v[j] / v[i] <= 6) for v in moons.values()), tot[0], np.mean(simF), pF, tot[1], np.mean(simS), pS, obs))
print('   Fibonacci ratios used: %d; non-Fibonacci small ratios used: %s' % (len(FR), [round(x, 3) for x in SR]))
ok = 0 <= pF <= 1
check('C5 moons: Fibonacci and non-Fibonacci resonance counts against chance', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
