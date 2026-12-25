"""CB-901: ΩCOMPLETION with adaptive method selection (ChatGPT's proposal in ΩGEOMETRIA III, 4ecb5724), against the
conventional spectral method for heavy loss (compressed sensing by orthogonal matching pursuit, OMP).
Signals, N = 800 samples at 8 kHz, noise SD 0.01:
  S1 two tones 440, 730 Hz            S2 three tones 330, 523, 880 Hz (count not supplied)
  S3 two damped tones (time constants 300 and 500 samples)
  S4 two tones with +-3 Hz vibrato at 5 Hz            S5 a smooth non-oscillatory signal (sum of three slow Gaussians)
Loss rates 20 %, 60 %, 90 %; 15 trials per cell; numpy default_rng(901).
Candidates (each a geometry in the ΩGEOMETRIA sense, each fitted only on observed samples):
  LIN, SPL           linear and cubic-spline interpolation
  VP                 stationary sinusoids, frequencies added greedily (grid 4 Hz, refined to 0.01 Hz), count k = 1..4
  REC                general (not reciprocal) linear recurrence of order 2, 4 or 6 on intact windows (handles damping)
  OMP                conventional compressed sensing: sine and cosine atoms every 2 Hz to 4 kHz, up to 12 atoms
Selector (ADAPT): hold out 15 % of the observed samples; fit every candidate configuration on the rest; choose the
configuration with the smallest held-out RMS; refit on all observed samples; abstain configurations drop out. Reported:
median RMS on the missing samples, the selector's regret against the per-trial best candidate, and what it chose.
Also checked: ChatGPT's expected number of intact windows W = (N - d)(1 - p)^(d + 1).
"""
import math, time, numpy as np
from collections import Counter
from scipy.interpolate import CubicSpline
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import lsqr
N, fs = 800, 8000; t = np.arange(N)
rng = np.random.default_rng(901)
def tones(fr, amp, ph, decay=None, vib=0.0):
    x = np.zeros(N)
    for k, (f, a, p) in enumerate(zip(fr, amp, ph)):
        phase = 2 * math.pi * np.cumsum(f + vib * np.sin(2 * math.pi * 5 * t / fs)) / fs if vib else 2 * math.pi * f * t / fs
        env = np.exp(-t / decay[k]) if decay else 1.0
        x += a * env * np.sin(phase + p)
    return x
SIG = {
    'S1 two tones': lambda: tones([440, 730], [1, .6], [.3, 1.2]),
    'S2 three tones': lambda: tones([330, 523, 880], [1, .7, .5], [.1, .9, 2.0]),
    'S3 damped tones': lambda: tones([440, 730], [1, .6], [.3, 1.2], decay=[300, 500]),
    'S4 vibrato': lambda: tones([440, 730], [1, .6], [.3, 1.2], vib=3.0),
    'S5 smooth': lambda: sum(a * np.exp(-((t - c) / w) ** 2) for a, c, w in ((1, 200, 60), (-.7, 450, 90), (.5, 650, 50))),
}
def basis(freqs, idx):
    cols = []
    for f in freqs: cols += [np.sin(2 * math.pi * f * idx / fs), np.cos(2 * math.pi * f * idx / fs)]
    return np.array(cols).T
def ls_res(B, y):
    c = np.linalg.lstsq(B, y, rcond=None)[0]; return np.sum((B @ c - y) ** 2), c
GRID = np.arange(20, 3990, 4.0)
def vp_fit(idx, y, kmax=4):
    """greedy stationary sinusoids; returns list of (k, freqs)"""
    out = []; fr = []
    for k in range(1, kmax + 1):
        best = min(GRID, key=lambda f: ls_res(basis(fr + [f], idx), y)[0] if all(abs(f - g) > 6 for g in fr) else np.inf)
        fr = fr + [best]
        for step in (1.0, 0.1, 0.01):
            for j in range(len(fr)):
                cand = [fr[j] + d * step for d in range(-6, 7)]
                fr[j] = min(cand, key=lambda f: ls_res(basis([f if i == j else fr[i] for i in range(len(fr))], idx), y)[0])
        out.append((k, list(fr)))
    return out
def vp_predict(freqs, idx, y, target):
    _, c = ls_res(basis(freqs, idx), y); return basis(freqs, target) @ c
OMP_F = np.arange(2, 4000, 2.0)
def omp_path(idx, y, kmax=12):
    D = basis(OMP_F, idx); nrm = np.linalg.norm(D, axis=0); nrm[nrm == 0] = 1; Dn = D / nrm
    r = y.copy(); S = []; path = []
    for k in range(kmax):
        j = int(np.argmax(np.abs(Dn.T @ r)));
        if j in S: break
        S.append(j); c = np.linalg.lstsq(D[:, S], y, rcond=None)[0]; r = y - D[:, S] @ c; path.append(list(S))
    return path
def omp_predict(S, idx, y, target):
    D = basis(OMP_F, idx)[:, S]; c = np.linalg.lstsq(D, y, rcond=None)[0]; return basis(OMP_F, target)[:, S] @ c
def rec_predict(x, known, d, target_mask):
    """fit general order-d recurrence on intact windows of known samples; fill all unknown samples by least squares"""
    rows = [i for i in range(d, N) if known[i - d:i + 1].all()]
    if len(rows) < 2 * d: return None
    X = np.array([[x[i - j] for j in range(1, d + 1)] for i in rows]); yv = np.array([x[i] for i in rows])
    a = np.linalg.lstsq(X, yv, rcond=None)[0]
    unk = np.where(~known)[0]; pos = {j: k for k, j in enumerate(unk)}
    eqs = [i for i in range(d, N) if (~known[i - d:i + 1]).any()]
    M = lil_matrix((len(eqs), len(unk))); r = np.zeros(len(eqs))
    for e, i in enumerate(eqs):
        for j, w in [(i, 1.0)] + [(i - m, -a[m - 1]) for m in range(1, d + 1)]:
            if not known[j]: M[e, pos[j]] += w
            else: r[e] -= w * x[j]
    sol = lsqr(M.tocsr(), r, atol=1e-10, btol=1e-10, iter_lim=5000)[0]
    full = x.copy(); full[unk] = sol
    if not np.all(np.isfinite(full)) or np.max(np.abs(full)) > 50: return None
    return full[target_mask]
def interp(kind, idx, y, target):
    if kind == 'LIN': return np.interp(target, idx, y)
    return CubicSpline(idx, y)(target)
def candidates(x, known, target_idx):
    """all candidate configurations, fitted on known samples, predicting target_idx; returns dict name -> prediction"""
    idx = np.where(known)[0]; y = x[idx]; out = {}
    out['LIN'] = interp('LIN', idx, y, target_idx); out['SPL'] = interp('SPL', idx, y, target_idx)
    for k, fr in vp_fit(idx, y): out['VP%d' % k] = vp_predict(fr, idx, y, target_idx)
    for S in omp_path(idx, y): out['OMP%d' % len(S)] = omp_predict(S, idx, y, target_idx)
    mask = np.zeros(N, bool); mask[target_idx] = True
    for d in (2, 4, 6):
        p_ = rec_predict(x, known, d, mask)
        if p_ is not None: out['REC%d' % d] = p_
    return out
family = lambda name: ''.join(ch for ch in name if not ch.isdigit())
if __name__ == '__main__':
    # ChatGPT's window formula
    sims = []
    for _ in range(400):
        m = rng.random(N) < 0.6; m[0] = m[-1] = False
        sims.append(sum(1 for i in range(4, N) if not m[i - 4:i + 1].any()))
    print('W check: p = 0.6, d = 4: formula %.2f, simulated mean %.2f' % ((N - 4) * 0.4 ** 5, np.mean(sims)), flush=True)
    T0 = time.time(); summary = {}
    for sname, g in SIG.items():
        for p in (0.2, 0.6, 0.9):
            err = {f: [] for f in ('LIN', 'SPL', 'VP', 'REC', 'OMP', 'ADAPT', 'ORACLE')}; picks = Counter(); regret = []
            for _ in range(15):
                cl = g(); x = cl + rng.normal(0, 0.01, N)
                miss = rng.random(N) < p; miss[0] = miss[-1] = False; known = ~miss; mi = np.where(miss)[0]
                full = candidates(x, known, mi)
                e = {k: float(np.sqrt(np.mean((v - cl[mi]) ** 2))) for k, v in full.items()}
                # best configuration within each family (by its own validation, to be fair: use held-out selection inside the family)
                obs = np.where(known)[0]; ho = rng.choice(obs[1:-1], max(4, int(0.15 * len(obs))), replace=False)
                kn2 = known.copy(); kn2[ho] = False
                val = candidates(x, kn2, ho)
                vrms = {k: float(np.sqrt(np.mean((v - x[ho]) ** 2))) for k, v in val.items() if k in e}
                for fam in ('LIN', 'SPL', 'VP', 'REC', 'OMP'):
                    ks = [k for k in vrms if family(k) == fam]
                    if ks: err[fam].append(e[min(ks, key=lambda k: vrms[k])])
                choice = min(vrms, key=vrms.get); picks[choice] += 1
                err['ADAPT'].append(e[choice]); err['ORACLE'].append(min(e.values())); regret.append(e[choice] / min(e.values()))
            med = {k: (len(v), float(np.median(v)) if v else None) for k, v in err.items()}
            summary[(sname, p)] = (med, picks, float(np.median(regret)))
            print('%-16s p = %.1f  ' % (sname, p) + '  '.join('%s %s' % (k, ('%.4f' % m) if m is not None else '  -   ') + ('' if n == 15 else '(%d)' % n) for k, (n, m) in med.items())
                  + '  | picks %s | median regret %.2f' % (dict(picks.most_common(3)), float(np.median(regret))), flush=True)
    print('time %.0f s' % (time.time() - T0))
    ok = abs((N - 4) * 0.4 ** 5 - np.mean(sims)) < 1.5
    print('PASS' if ok else 'FAIL', 'adaptive benchmark computed; window formula within 1.5 of simulation')
