"""run_tests.py -- census tests on UNLISTED parameters only (all calls go through guarded_census.census).
Depths k <= j are skipped (c = 0 mod p^k: identical maps); depths refused by the guard are skipped and reported."""
import json, sys
from guarded_census import census, guarded
from invariants import inv
T = json.load(open('predictions_unlisted3.json'))['tests']
sel = sys.argv[1:]
for name, p, beta, j, K, pred in T:
    if sel and name not in sel: continue
    first = None; skipped = []; cmp_depths = []
    for k in range(max(2, j + 1), K + 1):
        if guarded(p, beta, k): skipped.append(k); continue
        Nn, L = census(p, beta, p**j, k), census(p, beta, 0, k)
        cmp_depths.append(k)
        if Nn != L:
            first = k
            dn = {l: Nn.get(l, 0) - L.get(l, 0) for l in sorted(set(Nn) | set(L)) if Nn.get(l, 0) != L.get(l, 0)}
            break
    d = inv(p, beta)
    out = 'EQUAL' if first is None else first
    if pred == 'PARA': pred = 2
    hit = '?' if pred == '?' else ('HIT' if pred == out else 'MISS')
    print(name, 'p=%d beta=%d j=%d K=%d' % (p, beta, j, K), d['type'], 'N=%d w=%s vb1=%s vbm2=%s vbp2=%s v2b1=%s' % (
        d['N'], d['w'], d['vb1'], d['vbm2'], d['vbp2'], d['v2b1']), '| result:', out, '| pred:', pred, hit,
        '| depths', cmp_depths, ('skipped %s' % skipped) if skipped else '', ('diff(len:N-L) %s' % dn) if first else '', flush=True)
