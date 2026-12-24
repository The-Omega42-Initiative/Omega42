"""depth30.py -- Challenge 4: exact orbit counts and length distributions at depth 30 for systems A-D,
by the certified propagator (gcp.py) plus resonance closed forms (resonance.py). Checks sum L*n = p^60 at each depth."""
import sys, time, json, gcp, resonance as R
cases = {'A': (gcp.System(3, 2, 1), [R.famA()]), 'B': (gcp.System(3, 3, 1), []),
         'C': (gcp.System(5, 1, 1), [R.famC()]), 'D': (gcp.System(7, 1, 1), [R.famD()])}
K = int(sys.argv[1]) if len(sys.argv) > 1 else 30
out = {}
for tag in (sys.argv[2:] or 'ABCD'):
    S, res = cases[tag]; t0 = time.time()
    h = gcp.propagate(S, 2, K, res)
    rows = {}
    for k in range(2, K + 1):
        c, nexp = h[k]; c = {L: n for L, n in c.items() if n}
        tot = sum(L * n for L, n in c.items())
        assert tot == S.p ** (2 * k), (tag, k, tot)
        rows[k] = {'orbits': sum(c.values()), 'explicit': nexp, 'dist': {str(L): n for L, n in sorted(c.items())}}
    out[tag] = rows
    c30 = rows[K]
    print('%s (p=%d beta=%d): depth %d orbits = %d   distinct lengths %d   explicit set %d   sum L*n = p^%d OK   %.1fs'
          % (tag, S.p, S.beta, K, c30['orbits'], len(c30['dist']), c30['explicit'], 2 * K, time.time() - t0))
json.dump(out, open('depth%d.json' % K, 'w'), indent=1)
