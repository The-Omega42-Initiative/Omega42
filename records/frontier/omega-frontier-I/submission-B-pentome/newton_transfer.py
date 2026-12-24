"""newton_transfer.py -- generalized Newton (OmegaSPECTRUM-type) length along nonlinear Sigma cycles: decimating a cycle
of length L by D (D * 3^m = L) and measuring the largest index n with a nonzero Newton coefficient mod 3^k."""
import lift_analysis as LA
def newton_len(seq, q):
    cur = list(seq); last = -1
    for n in range(len(seq)):
        if cur[0] % q: last = n
        cur = [(cur[i + 1] - cur[i]) % q for i in range(len(cur) - 1)]
    return last
for k in (4, 5):
    q = 3 ** k; by = {}
    for o in LA.cycles(k, 1): by.setdefault(len(o), []).append(o)
    f = lambda x: (x[0] ** 3 + 2 * x[0] * x[1] ** 2 + x[1] + 5) % q
    for L in sorted(by):
        if L < 24: continue
        o = by[L][0]; d = L
        while d % 3 == 0: d //= 3
        out = [(D, L // D, max(newton_len([f(o[(r + D * u) % L]) for u in range(L // D)], q) for r in range(D)))
               for D in [d * 3 ** j for j in range(10) if L % (d * 3 ** j) == 0] if L // D >= 2]
        print('k=%d L=%d (decimation D, samples, max Newton index): %s' % (k, L, out))
