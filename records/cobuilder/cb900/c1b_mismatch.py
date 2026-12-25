"""CB-900 C1b: the same methods when the signal is not two stationary tones (model mismatch): amplitude decay exp(-t/400) and
vibrato of +-3 Hz at 5 Hz on both tones; p = 0.2 and 0.6; 30 trials; rng 136."""
import math, numpy as np
from c1_audio import rec, vp, lin, spl, N, fs, t
rng = np.random.default_rng(136)
def sig():
    env = np.exp(-t / 400.0)
    vib = lambda f: 2 * math.pi * np.cumsum(f + 3 * np.sin(2 * math.pi * 5 * t / fs)) / fs
    return env * (np.sin(vib(440) + 0.3) + 0.6 * np.sin(vib(730) + 1.2))
if __name__ == '__main__':
    out = {}
    for p in (0.2, 0.6):
        errs = {k: [] for k in ('REC', 'VP', 'LIN', 'SPL')}
        for _ in range(30):
            cl = sig(); x = cl + rng.normal(0, 0.01, N); miss = rng.random(N) < p; miss[0] = miss[-1] = False
            e = lambda z: float(np.sqrt(np.mean((z[miss] - cl[miss]) ** 2)))
            r = rec(x, miss)
            if r is not None: errs['REC'].append(e(r))
            errs['VP'].append(e(vp(x, miss)[0])); errs['LIN'].append(e(lin(x, miss))); errs['SPL'].append(e(spl(x, miss)))
        out[p] = {k: (len(v), float(np.median(v)) if v else None) for k, v in errs.items()}
        print('mismatch p = %.1f  ' % p + '  '.join('%s %2d/30 %s' % (k, n, ('%.5f' % m) if m is not None else '   -   ') for k, (n, m) in out[p].items()), flush=True)
    print('PASS C1b computed (no expected ordering asserted)')
