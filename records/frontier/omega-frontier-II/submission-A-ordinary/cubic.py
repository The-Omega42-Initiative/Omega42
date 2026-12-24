"""cubic.py -- Challenge 7: transfer to G(a,b) = (b, a + beta b + c b^2 + d b^3).
For each test system: the generic certified propagator WITHOUT resonance families, against exhaustive censuses.
Agreement with a bounded explicit set means the quadratic-family instrument transfers unchanged; growth of the
explicit set (or disagreement) flags a resonance that needs its own family law."""
import subprocess, sys, gcp
def census(p, k, beta, c, d):
    out = subprocess.run(['./census', str(p), str(k), str(beta), str(c), str(d)], capture_output=True, text=True).stdout.split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in out[1:] if l.strip())}
tests = [(3, 0, 1, 1, 7), (3, 1, 1, 1, 7), (3, 2, 1, 1, 7), (3, 1, 0, 1, 7), (3, 2, 0, 1, 7), (3, 1, 1, 2, 7),
         (5, 1, 1, 1, 5), (5, 2, 1, 1, 5), (5, 1, 0, 1, 5), (5, 3, 2, 1, 5), (7, 1, 1, 1, 4), (7, 2, 1, 1, 4), (7, 3, 0, 1, 4)]
for p, beta, c, d, K in tests:
    S = gcp.System(p, beta, c, d)
    h = gcp.propagate(S, 2, K, [])
    row = []
    for k in range(2, K + 1):
        pred = {L: n for L, n in h[k][0].items() if n}
        ex = census(p, k, beta, c, d)
        row.append('%s%d' % ('=' if pred == ex else 'x', h[k][1]))
    print('p=%d beta=%d c=%d d=%d  depth 2..%d  (agree = or differ x, then explicit-set size): %s' % (p, beta, c, d, K, ' '.join(row)))
print('Depth 30 by the propagator without family laws (exact at every depth: Lemma A on explicit cycles, Lemmas G/E on aggregates);')
print('it is feasible exactly when the explicit set stays bounded. Cap: 20000 explicit cycles.')
import time
for p, beta, c, d, K in tests:
    S = gcp.System(p, beta, c, d); t0 = time.time()
    hist = []
    try:
        h = gcp.propagate(S, 2, 30, [], cap=20000)
    except gcp.CapExceeded as e:
        print('  p=%d beta=%d c=%d d=%d: explicit set passed the cap at depth %d (resonance; family law needed; UNRESOLVED at depth 30)' % (p, beta, c, d, e.args[0])); continue
    dist = {L: n for L, n in h[30][0].items() if n}
    assert sum(L * n for L, n in dist.items()) == p ** 60
    sizes = [h[k][1] for k in (10, 20, 30)]
    print('  p=%d beta=%d c=%d d=%d: depth-30 orbits %d; explicit set at depths 10/20/30: %s; %.1fs' % (p, beta, c, d, sum(dist.values()), sizes, time.time() - t0))
