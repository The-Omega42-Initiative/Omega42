"""CB-900 C1: two-tone dropout repair (ChatGPT R136 pilot, 4ecb5724, extended). Same setup as ChatGPT: N = 800, fs = 8000,
tones 440 and 730 Hz, amplitudes 1 and 0.6, phases 0.3 and 1.2, noise SD 0.01, Bernoulli dropouts, endpoints kept, 30 trials,
numpy default_rng(135). Methods:
  REC   ΩCOMPLETION recurrence: reciprocal order-4 law x_i + x_(i-4) = a(x_(i-1) + x_(i-3)) + b x_(i-2), fitted on intact
        windows (abstain below 8 rows), gaps filled by least squares on the law (ChatGPT's method).
  VP    ΩCOMPLETION with the law fitted directly on the irregular samples: variable projection over a frequency grid
        (two frequencies, 2 Hz then 0.1 Hz refinement), linear amplitudes; no intact windows needed.
  LIN   linear interpolation; SPL cubic spline (conventional baselines).
Reported: median RMS error on the missing samples over trials where the method returns an answer, and how many trials.
"""
import math, numpy as np
from scipy.interpolate import CubicSpline
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import lsqr
rng = np.random.default_rng(135)
N, fs = 800, 8000; t = np.arange(N)
def clean_sig(): return np.sin(2 * math.pi * 440 * t / fs + 0.3) + 0.6 * np.sin(2 * math.pi * 730 * t / fs + 1.2)
def rec(x, miss):
    rows = [i for i in range(4, N) if not miss[i - 4:i + 1].any()]
    if len(rows) < 8: return None
    X = np.array([[x[i - 1] + x[i - 3], x[i - 2]] for i in rows]); y = np.array([x[i] + x[i - 4] for i in rows])
    a, b = np.linalg.lstsq(X, y, rcond=None)[0]
    idx = np.where(miss)[0]; pos = {j: k for k, j in enumerate(idx)}
    eqs = [i for i in range(4, N) if miss[i - 4:i + 1].any()]
    M = lil_matrix((len(eqs), len(idx))); r = np.zeros(len(eqs))
    for e, i in enumerate(eqs):
        for j, w in ((i, 1.0), (i - 4, 1.0), (i - 1, -a), (i - 3, -a), (i - 2, -b)):
            if miss[j]: M[e, pos[j]] += w
            else: r[e] -= w * x[j]
    sol = lsqr(M.tocsr(), r, atol=1e-10, btol=1e-10, iter_lim=5000)[0]
    out = x.copy(); out[idx] = sol; return out
def vp(x, miss):
    ob = np.where(~miss)[0]; y = x[ob]
    def basis(fr):
        cols = []
        for f in fr: cols += [np.sin(2 * math.pi * f * ob / fs), np.cos(2 * math.pi * f * ob / fs)]
        return np.array(cols).T
    def resid(fr):
        B = basis(fr); c = np.linalg.lstsq(B, y, rcond=None)[0]; return np.sum((B @ c - y) ** 2)
    grid = np.arange(50, 2000, 4.0)
    r1 = np.array([resid([f]) for f in grid]); f1 = grid[np.argmin(r1)]
    r2 = np.array([resid([f1, f]) if abs(f - f1) > 8 else np.inf for f in grid]); f2 = grid[np.argmin(r2)]
    fr = [f1, f2]
    for step in (1.0, 0.1, 0.01):
        for k in range(2):
            cand = [fr[k] + d * step for d in range(-6, 7)]
            best = min(cand, key=lambda f: resid([f if j == k else fr[j] for j in range(2)])); fr[k] = best
    B = basis(fr); c = np.linalg.lstsq(B, y, rcond=None)[0]
    full = []
    for f in fr: full += [np.sin(2 * math.pi * f * t / fs), np.cos(2 * math.pi * f * t / fs)]
    out = x.copy(); out[miss] = (np.array(full).T @ c)[miss]; return out, sorted(fr)
def lin(x, miss):
    out = x.copy(); out[miss] = np.interp(np.where(miss)[0], np.where(~miss)[0], x[~miss]); return out
def spl(x, miss):
    ob = np.where(~miss)[0]; out = x.copy(); out[miss] = CubicSpline(ob, x[ob])(np.where(miss)[0]); return out
if __name__ == '__main__':
    results = {}
    for p in (0.05, 0.2, 0.4, 0.6, 0.8, 0.9):
        errs = {k: [] for k in ('REC', 'VP', 'LIN', 'SPL')}; freqs = []
        for _ in range(30):
            cl = clean_sig(); x = cl + rng.normal(0, 0.01, N)
            miss = rng.random(N) < p; miss[0] = miss[-1] = False
            if not miss.any(): continue
            e = lambda z: float(np.sqrt(np.mean((z[miss] - cl[miss]) ** 2)))
            r = rec(x, miss)
            if r is not None: errs['REC'].append(e(r))
            v, fr = vp(x, miss); errs['VP'].append(e(v)); freqs.append(fr)
            errs['LIN'].append(e(lin(x, miss))); errs['SPL'].append(e(spl(x, miss)))
        results[p] = {k: (len(v), float(np.median(v)) if v else None) for k, v in errs.items()}
        fe = max(max(abs(fr[0] - 440), abs(fr[1] - 730)) for fr in freqs)
        print('p = %.2f  ' % p + '  '.join('%s %2d/30 %s' % (k, n, ('%.5f' % m) if m is not None else '   -   ') for k, (n, m) in results[p].items()) + '  VP worst freq error %.3f Hz' % fe, flush=True)
    ok = results[0.05]['REC'][0] == 30 and results[0.8]['REC'][0] == 0 and all(results[p]['VP'][1] < results[p]['LIN'][1] for p in results) and results[0.9]['VP'][1] < 0.05
    print('PASS' if ok else 'FAIL', 'C1: recurrence abstains from p = 0.8; variable projection completes at every rate and beats interpolation throughout')
