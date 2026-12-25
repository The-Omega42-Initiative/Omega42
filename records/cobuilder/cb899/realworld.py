"""CB-899: ΩGEOMETRIA v0.2 with ΩCOMPLETION on six real-world problems, and ChatGPT's review of v0.1 (6d651a33) recomputed.
External data (E): sidereal orbital periods in days, standard values (NASA planetary fact sheet), entered by hand:
Mercury 87.969, Venus 224.701, Earth 365.256, Mars 686.980, Jupiter 4332.59, Saturn 10759.22, Uranus 30685.4, Neptune 60189.
W1 astronomy: the pentagram of Venus. Inferior conjunctions in circular coplanar orbits; geometry of 5 successive conjunctions
   (symmetry), the 13:8 ratio, and completion: one conjunction removed and predicted, drift per 8-year cycle.
W2 test of a popular statement: are planetary period ratios close to Fibonacci ratios more often than chance? All 28 pairs,
   against 5000 random solar systems (8 log-uniform periods over the same span).
W3 music: which equal divisions of the octave approximate the fifth 3/2 best; the circle of fifths as a single cycle; the
   two-step scales (5, 7, 12 notes) from the three-gap structure of log2(3/2).
W4 audio: a 440 Hz tone sampled at 8 kHz with noise, 5 % random dropouts and a 20-sample burst; the recurrence is identified
   from the received samples and the gaps completed; baseline: linear interpolation.
W5 product codes: ISBN-13 978-0-306-40615-7 (EAN-13, weights 1, 3 mod 10): profiles for one erasure, two erasures, one
   substitution and one transposition.
W6 genomics: restriction mapping from a partial digest (all pairwise fragment lengths, positions unknown): reconstruction by
   the turnpike search; a random 12-site map, and the homometric pair, which has two solutions.
R1-R5 ChatGPT's review: heptagon, recurrence statuses, the <A> pair counterexample, Burnside n = 1..10, turnpike.
"""
import math, random, itertools
import numpy as np
from omegageometria import symmetry, identify, least_recurrence, burnside, canonical, turnpike, witness_distance_multiset, REGISTRY
from omegacompletion import Frame, coverage
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
T = dict(Mercury=87.969, Venus=224.701, Earth=365.256, Mars=686.980, Jupiter=4332.59, Saturn=10759.22, Uranus=30685.4, Neptune=60189.0)
phi = (1 + 5 ** .5) / 2
# W1
PV, PE = T['Venus'], T['Earth']; S = 1 / (1 / PV - 1 / PE)
step = (360 * S / PE) % 360
lon = [(k * step) % 360 for k in range(5)]
pts = np.array([(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in lon])
n, lvl = symmetry(pts, tol=0.25)
drift = (5 * step) % 360 - 360
r138 = PE / PV; err138 = (r138 - 13 / 8) / (13 / 8); errphi = (r138 - phi) / phi
# completion: hypothesis class = conjunction sequences with constant step (0.01 degree grid); observe 4 of the next 5, predict the missing one
Hs = [round(x * 0.01, 2) for x in range(20000, 23000)]
obs_idx = [0, 1, 2, 4]
F = Frame('Venus conjunctions', Hs, lambda h, i: round((i * h) % 360, 0), lambda h: round((3 * h) % 360, 0))
fib_ = F.fibre([(i, round(lon[i], 0)) for i in obs_idx])
preds = sorted({(3 * h) % 360 for h in fib_})
spread = preds[-1] - preds[0]; pred3 = (preds[0] + preds[-1]) / 2
prof = dict(outcome='unique to the nearest degree' if spread < 1 else 'an interval of %.2f deg' % spread)
ok = n == 5 and lvl.startswith('contained') and abs(S - 583.92) < 0.05 and abs(drift + 2.4) < 0.1 and abs(err138) < 4e-4 and preds[0] - 0.5 <= lon[3] <= preds[-1] + 0.5 and spread <= 2
check('W1 Venus: synodic %.2f d; five conjunctions form a fivefold figure (%s); 8 years = 13 Venus orbits to %.3f %% (phi is %.2f %% away); drift %.2f deg per cycle; missing conjunction completed: %s' % (S, lvl, 100 * err138, 100 * errphi, drift, prof['outcome']), ok,
      'from 4 conjunctions read to the nearest degree: predicted %.2f deg, true %.2f deg; full turn of the pentagram in %.0f years' % (pred3, lon[3], 8 * 360 / abs(drift)))
# W2
fibs = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
fibratios = sorted({p / q for p in fibs for q in fibs if p > q})
def near(r, S_, tol=0.005): return min(abs(r / x - 1) for x in S_) < tol
def near_small(r, tol=0.005): return any(abs(round(r * q) / (q * r) - 1) < tol for q in range(1, 14))
def counts(per):
    v = sorted(per); rs = [v[j] / v[i] for i in range(8) for j in range(i + 1, 8)]
    return sum(near(r, fibratios) for r in rs), sum(near_small(r) for r in rs)
obs = counts(list(T.values()))
rng = random.Random(7); lo, hi = math.log(min(T.values())), math.log(max(T.values()))
sims = [counts([math.exp(rng.uniform(lo, hi)) for _ in range(8)]) for _ in range(5000)]
pF = sum(s[0] >= obs[0] for s in sims) / len(sims); pR = sum(s[1] >= obs[1] for s in sims) / len(sims)
meanF = sum(s[0] for s in sims) / len(sims)
ok = 0 < pF < 1 and 0 < pR <= 1
check('W2 Fibonacci ratios among the 28 period ratios (within 0.5 %%): observed %d, random mean %.2f, p = %.3f; any ratio with denominator <= 13: observed %d, p = %.3f' % (obs[0], meanF, pF, obs[1], pR), ok)
# W3
L5 = math.log2(1.5)
records = []; best = 1
for N in range(1, 120):
    e = abs(round(N * L5) / N - L5)
    if e < best - 1e-15: best = e; records.append(N)
cents12 = 1200 * (7 / 12 - L5)
single = math.gcd(7, 12) == 1 and len({(7 * j) % 12 for j in range(12)}) == 12
def two_step(Nn):
    p = sorted(((j * L5) % 1) for j in range(Nn)); g = np.diff(p + [1 + p[0]]); return len(set(np.round(g, 9)))
mos = [Nn for Nn in range(2, 60) if two_step(Nn) == 2]
from fractions import Fraction
cf = []; x = Fraction(L5).limit_denominator(10 ** 12)
for _ in range(8):
    a = math.floor(x); cf.append(a); x = 1 / (x - a)
ok = records[:9] == [1, 2, 3, 5, 7, 12, 29, 41, 53] and single and mos[:6] == [2, 3, 5, 7, 12, 17] and cf[:6] == [0, 1, 1, 2, 2, 3]
check('W3 tuning: record equal divisions %s; 12-EDO fifth off by %.2f cents; circle of fifths one 12-cycle; two-step scales %s; log2(3/2) = %s, not all ones' % (records[:9], cents12, mos[:8], cf[:7]), ok)
# W4
fs, f0 = 8000, 440; Nn = 800; nrng = np.random.default_rng(1)
t = np.arange(Nn); clean = np.sin(2 * math.pi * f0 * t / fs + 0.3); x = clean + nrng.normal(0, 0.01, Nn)
miss = np.zeros(Nn, bool); miss[nrng.choice(np.arange(10, Nn - 10), 40, replace=False)] = True; miss[400:420] = True
ok_rows = [i for i in range(2, Nn) if not (miss[i] or miss[i - 1] or miss[i - 2])]
c = np.sum((x[ok_rows] + x[[i - 2 for i in ok_rows]]) * x[[i - 1 for i in ok_rows]]) / np.sum(x[[i - 1 for i in ok_rows]] ** 2)
fhat = fs * math.acos(c / 2) / (2 * math.pi)
idx = np.where(miss)[0]; pos = {j: k for k, j in enumerate(idx)}
rows, rhs = [], []
for i in range(2, Nn):
    if not (miss[i] or miss[i - 1] or miss[i - 2]): continue
    row = np.zeros(len(idx)); b = 0.0
    for j, w in ((i, 1.0), (i - 1, -c), (i - 2, 1.0)):
        if miss[j]: row[pos[j]] += w
        else: b -= w * x[j]
    rows.append(row); rhs.append(b)
fill = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]
rec = x.copy(); rec[idx] = fill
lin = x.copy(); lin[idx] = np.interp(idx, np.where(~miss)[0], x[~miss])
burst = (idx >= 400) & (idx < 420)
e_rec = (np.sqrt(np.mean((rec[idx][~burst] - clean[idx][~burst]) ** 2)), np.sqrt(np.mean((rec[idx][burst] - clean[idx][burst]) ** 2)))
e_lin = (np.sqrt(np.mean((lin[idx][~burst] - clean[idx][~burst]) ** 2)), np.sqrt(np.mean((lin[idx][burst] - clean[idx][burst]) ** 2)))
ok = abs(fhat - 440) < 1 and e_rec[0] < e_lin[0] and e_rec[1] < 0.1 * e_lin[1]
check('W4 audio: frequency recovered %.2f Hz from the received samples; RMS error on single dropouts %.4f (linear interpolation %.4f), on the 20-sample burst %.4f (interpolation %.4f)' % (fhat, e_rec[0], e_lin[0], e_rec[1], e_lin[1]), ok,
      'level: 2 cos(2 pi 440/8000) is not in Q(sqrt 5): outside; the instrument still completes it')
# W5
code = [9, 7, 8, 0, 3, 0, 6, 4, 0, 6, 1, 5, 7]
w = [1, 3] * 6 + [1]
valid = lambda d: sum(a * b for a, b in zip(w, d)) % 10 == 0
ok = valid(code)
# one erasure: hypotheses = 10 values at the erased place; observation = validity
uniq1 = all(sum(valid(code[:i] + [v] + code[i + 1:]) for v in range(10)) == 1 for i in range(13))
two = [sum(valid(code[:i] + [u] + code[i + 1:j] + [v] + code[j + 1:]) for u in range(10) for v in range(10)) for i, j in itertools.combinations(range(13), 2)]
sub_hyp = []
for i in range(13):
    for v in range(10):
        if v == code[i]: continue
        e = code[:i] + [v] + code[i + 1:]
        cands = [(p, u) for p in range(13) for u in range(10) if u != e[p] and valid(e[:p] + [u] + e[p + 1:])]
        sub_hyp.append(len(cands))
trans = [(i, valid(code[:i] + [code[i + 1], code[i]] + code[i + 2:])) for i in range(12) if code[i] != code[i + 1]]
undet = [i for i, v in trans if v]
ok &= uniq1 and set(two) == {10} and set(sub_hyp) == {13}
check('W5 ISBN 978-0-306-40615-7: one erasure completed uniquely at all 13 places; two erasures leave 10 of 100 (resolution 1 digit of 2); one substitution detected, then %s single-repair hypotheses (one per position: detected, not located); undetected transpositions at %s' % (sorted(set(sub_hyp)), undet), ok,
      'undetected transpositions are those of digits differing by 5: %s' % [(code[i], code[i + 1]) for i in undet])
# W6
rr = random.Random(11)
sites = sorted(rr.sample(range(1, 400), 10)); sites = [0] + sites + [400]
D = [abs(a - b) for a, b in itertools.combinations(sites, 2)]
sol = turnpike(D)
hA = [0, 1, 4, 10, 12, 17]; hB = [0, 1, 8, 11, 13, 17]
solh = turnpike([abs(a - b) for a, b in itertools.combinations(hA, 2)])
ok = len(sol) == 1 and (list(sol[0]) == sites or list(sol[0]) == sorted(400 - s for s in sites)) and len(solh) == 2
check('W6 partial digest: 12 sites from 66 unlabeled fragment lengths reconstructed uniquely (up to reflection); the homometric pair gives 2 maps', ok, str(solh))
# R1-R5
hept = np.array([(math.cos(2 * math.pi * j / 7), math.sin(2 * math.pi * j / 7)) for j in range(7)])
ok = symmetry(hept)[0] == 7 and all(symmetry(np.array([(math.cos(2 * math.pi * j / k), math.sin(2 * math.pi * j / k)) for j in range(k)]))[0] == k for k in range(3, 17))
st = [least_recurrence(s)[0] for s in ([0, 0, 1, 1, 2, 3, 5, 8], [1, 1, 2], [0, 0, 0, 0, 0, 0, 0, 0], [1, 2, 4, 8, 16, 33, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384])]
ok &= identify([0, 0, 1, 1, 2, 3, 5, 8, 13, 21])['level'].startswith('derived with transient') and st == ['unique', 'insufficient', 'underdetermined', 'inconsistent']
ok &= identify([11 ** i for i in range(12)])['level'].startswith('outside') and identify([(i + 1) * [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233][i] for i in range(14)])['level'].startswith('outside (Jordan')
m = 3; P1 = [(0, 1), (1, 0), (1, 1), (1, 2)]
def nm(x): return next(((s * x[0]) % m, (s * x[1]) % m) for s in (1, 2) if ((s * x[0]) % m, (s * x[1]) % m) in P1)
pairs = [(p, q) for p in P1 for q in P1 if p != q]; seen = set(); orbs = 0
for pq in pairs:
    if pq in seen: continue
    cur = pq; o = set()
    for _ in range(8): o.add(cur); cur = (nm((cur[0][1], (cur[0][0] + cur[0][1]) % m)), nm((cur[1][1], (cur[1][0] + cur[1][1]) % m)))
    seen |= o; orbs += 1
gl = [(a, b, c_, d) for a, b, c_, d in itertools.product(range(3), repeat=4) if (a * d - b * c_) % 3]
glorb = {(nm(((a * 0 + b * 1) % 3, (c_ * 0 + d * 1) % 3)), nm(((a * 1 + b * 0) % 3, (c_ * 1 + d * 0) % 3))) for a, b, c_, d in gl}
ok &= orbs == 3 and len(glorb) == 12 and 'not complete under <A>' in REGISTRY['native-proj']['note']
ok &= all(len({canonical(list(wd)) for wd in itertools.product((0, 1), repeat=k)}) == burnside(k) and len({canonical(list(wd), True) for wd in itertools.product((0, 1), repeat=k)}) == burnside(k, dihedral=True) for k in range(1, 11))
ok &= witness_distance_multiset(hA, hB) == (True, False)
check('R1-R5 ChatGPT review: heptagon and n-gons n = 3..16 exact; recurrence statuses unique / insufficient / underdetermined / inconsistent; transient; 11^n outside; Jordan block; <A> pair orbits 3 with one invariant value, GL2 one orbit of 12; Burnside n = 1..10; homometric witness', ok, 'statuses %s' % st)
print('ALL PASS' if all(res) else 'SOME FAIL')
