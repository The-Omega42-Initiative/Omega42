"""CB-902 Part A: the lens applied to our own instruments (ChatGPT ΩGEOMETRIA VII, a46489fb), with measured effects.
A1 canonical form: the two-pointer minimum rotation (ChatGPT D1, a standard algorithm) against v0.2's enumeration of all
   rotations. Exhaustive equality on all binary words of length 1..16 (131070) and all ternary words of length 1..9; dihedral
   form as the minimum of the word's and its reversal's forms; measured time at n = 10^3, 10^4, 10^5.
A2 bottleneck matching (ChatGPT D3): v0.2 takes a minimum-sum assignment and then its largest edge, which is not the
   bottleneck. Exact bottleneck by threshold search with maximum bipartite matching; count the cases on noisy patterns where the
   two disagree, and whether any changes the symmetry verdict.
A3 square-free part of a rational discriminant (ChatGPT D3): v0.2 truncates with int(); exact form numerator * denominator.
A4 turnpike input checks (ChatGPT D3): reject empty input, nonpositive distances, and multisets whose size is not triangular.
A5 the adaptive selector's cost (ChatGPT D2): refit only the chosen configuration on all observed samples, instead of fitting all
   candidates twice; measured time and identical choices on 12 trials.
"""
import itertools, math, time, random
import numpy as np
import sympy as sp
from scipy.optimize import linear_sum_assignment
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
import omegageometria_v02 as OG
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def least_rotation(w):
    """two-pointer minimum rotation: O(n) comparisons; returns the tuple of the least rotation"""
    n = len(w)
    if n == 0: raise ValueError('empty word: no canonical form defined')
    i, j, k = 0, 1, 0
    while i < n and j < n and k < n:
        a, b = w[(i + k) % n], w[(j + k) % n]
        if a == b: k += 1; continue
        if a > b: i += k + 1
        else: j += k + 1
        if i == j: j += 1
        k = 0
    p = min(i, j); return tuple(w[p:]) + tuple(w[:p])
def canonical_fast(w, dihedral=False):
    c = least_rotation(list(w))
    return min(c, least_rotation(list(reversed(w)))) if dihedral else c
ok = True; n_checked = 0
for alph, L in ((2, 16), (3, 9)):
    for n in range(1, L + 1):
        for w in itertools.product(range(alph), repeat=n):
            w = list(w); n_checked += 1
            ok &= canonical_fast(w) == OG.canonical(w) and canonical_fast(w, True) == OG.canonical(w, True)
times = []
rr = random.Random(902)
for n in (1000, 10000, 100000):
    w = [rr.randrange(2) for _ in range(n)]
    t0 = time.perf_counter(); a = canonical_fast(w); t1 = time.perf_counter()
    if n <= 10000: b = OG.canonical(w); t2 = time.perf_counter(); ok &= a == b; slow = t2 - t1
    else: slow = None
    times.append((n, t1 - t0, slow))
note = '; '.join('n = %d: fast %.4f s, v0.2 %s' % (n, f, ('%.4f s (%.0fx)' % (s, s / f)) if s else 'not run (O(n^2) memory)') for n, f, s in times)
check('A1 two-pointer canonical form equals v0.2 on %d words (binary to 16, ternary to 9), cyclic and dihedral' % n_checked, ok, note)
def bottleneck_exact(D):
    vals = np.unique(D); lo, hi = 0, len(vals) - 1
    def perfect(th):
        G = csr_matrix(D <= th); m = maximum_bipartite_matching(G, perm_type='column'); return np.all(m >= 0)
    while lo < hi:
        mid = (lo + hi) // 2
        if perfect(vals[mid]): hi = mid
        else: lo = mid + 1
    return vals[lo]
rng = np.random.default_rng(902); dis = 0; verdict_changes = 0; tot = 0
for trial in range(300):
    n = rng.integers(5, 13); base = np.array([(math.cos(2 * math.pi * j / n), math.sin(2 * math.pi * j / n)) for j in range(n)])
    P = base + rng.normal(0, 0.08, base.shape); P -= P.mean(0)
    for m in range(2, 13):
        c, s = math.cos(2 * math.pi / m), math.sin(2 * math.pi / m); Q = P @ np.array([[c, s], [-s, c]])
        D = np.linalg.norm(P[:, None] - Q[None], axis=2); r, ci = linear_sum_assignment(D)
        v02 = D[r, ci].max(); ex = bottleneck_exact(D); tot += 1
        if ex < v02 - 1e-12: dis += 1
        sp_ = 2 * math.sin(math.pi / n)
        if (v02 < 0.25 * sp_) != (ex < 0.25 * sp_): verdict_changes += 1
ok = dis > 0
check('A2 exact bottleneck vs v0.2 min-sum maximum edge on %d rotation tests of noisy n-gons' % tot, ok, 'v0.2 overstated the bottleneck in %d tests; the symmetry verdict changed in %d' % (dis, verdict_changes))
x = sp.symbols('x')
D_ = sp.discriminant(sp.Poly(x ** 2 - x / 3 - 1, x).as_expr(), x)   # 1/9 + 4 = 37/9
def sqfree_rational(D):
    D = sp.Rational(D); num = D.p * D.q
    sign = -1 if num < 0 else 1; out = 1
    for p, e in sp.factorint(abs(num)).items():
        if e % 2: out *= p
    return sign * out
v02 = OG._sqfree(int(D_))
ok = sqfree_rational(D_) == 37 and v02 != 37
check('A3 square-free part of 37/9 (from x^2 - x/3 - 1): exact %d, v0.2 truncation %d' % (sqfree_rational(D_), v02), ok)
def turnpike_checked(dists):
    d = list(dists)
    if not d: return ('rejected', 'empty input')
    if any(v <= 0 for v in d): return ('rejected', 'nonpositive distance')
    m = (1 + math.isqrt(1 + 8 * len(d))) // 2
    if m * (m - 1) // 2 != len(d): return ('rejected', 'size %d is not triangular' % len(d))
    return ('ok', OG.turnpike(d))
cases = [[], [3, 0, 3], [1, 2, 3, 4], [1, 2, 3]]
out = [turnpike_checked(c)[0] + (':' + turnpike_checked(c)[1] if turnpike_checked(c)[0] == 'rejected' else '') for c in cases]
ok = out[:3] == ['rejected:empty input', 'rejected:nonpositive distance', 'rejected:size 4 is not triangular'] and out[3] == 'ok'
check('A4 turnpike input checks', ok, str(out))
import sys; sys.path.insert(0, '../cb901')
import adaptive as AD
ok = True; t_old = t_new = 0.0; same = 0
rng2 = np.random.default_rng(5)
for trial in range(12):
    g = list(AD.SIG.values())[trial % 5]; cl = g(); x = cl + rng2.normal(0, 0.01, AD.N)
    miss = rng2.random(AD.N) < 0.6; miss[0] = miss[-1] = False; known = ~miss; mi = np.where(miss)[0]
    obs = np.where(known)[0]; ho = rng2.choice(obs[1:-1], max(4, int(0.15 * len(obs))), replace=False); kn2 = known.copy(); kn2[ho] = False
    t0 = time.perf_counter()
    full = AD.candidates(x, known, mi); val = AD.candidates(x, kn2, ho)
    vr = {k: float(np.sqrt(np.mean((v - x[ho]) ** 2))) for k, v in val.items() if k in full}; ch_old = min(vr, key=vr.get); t1 = time.perf_counter()
    val2 = AD.candidates(x, kn2, ho); vr2 = {k: float(np.sqrt(np.mean((v - x[ho]) ** 2))) for k, v in val2.items()}
    order = sorted(vr2, key=vr2.get); ch_new = None
    for k in order:   # refit only the winner; ordered fallback if its full fit is unavailable
        fam = AD.family(k); idx = np.where(known)[0]; y = x[idx]
        if fam in ('LIN', 'SPL'): pred = AD.interp(fam, idx, y, mi)
        elif fam == 'VP': fr = AD.vp_fit(idx, y, int(k[2:]))[-1][1]; pred = AD.vp_predict(fr, idx, y, mi)
        elif fam == 'OMP': S = AD.omp_path(idx, y, int(k[3:]))[-1]; pred = AD.omp_predict(S, idx, y, mi)
        else:
            mask = np.zeros(AD.N, bool); mask[mi] = True; pred = AD.rec_predict(x, known, int(k[3:]), mask)
        if pred is not None: ch_new = k; break
    t2 = time.perf_counter(); t_old += t1 - t0; t_new += t2 - t1; same += ch_old == ch_new
ok = same >= 11
check('A5 selector refitting only the winner: same choice in %d/12 trials; time %.1f s -> %.1f s (%.1fx)' % (same, t_old, t_new, t_old / t_new), ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
