"""CB-900 C1c: can the completion flag its own model failure? Residual RMS of the variable-projection fit on the OBSERVED samples,
matched signal (C1) against mismatched signal (C1b), p = 0.2 and 0.6, 30 trials each. Flag when the residual exceeds 2x the
noise SD (0.01)."""
import math, numpy as np
from c1_audio import vp, N, fs, t, clean_sig
from c1b_mismatch import sig
rng = np.random.default_rng(137)
for p in (0.2, 0.6):
    for name, g in (('matched', clean_sig), ('mismatched', sig)):
        rs = []; flags = 0
        for _ in range(30):
            cl = g(); x = cl + rng.normal(0, 0.01, N); miss = rng.random(N) < p; miss[0] = miss[-1] = False
            out, fr = vp(x, miss)
            ob = ~miss
            full = []
            for f in fr: full += [np.sin(2 * math.pi * f * t / fs), np.cos(2 * math.pi * f * t / fs)]
            B = np.array(full).T; c = np.linalg.lstsq(B[ob], x[ob], rcond=None)[0]
            r = float(np.sqrt(np.mean((B[ob] @ c - x[ob]) ** 2))); rs.append(r); flags += r > 0.02
        print('p = %.1f %-10s median observed-sample residual %.4f; flagged %d/30' % (p, name, float(np.median(rs)), flags), flush=True)
