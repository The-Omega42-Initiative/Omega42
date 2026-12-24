"""pentome_gate_test.py -- PenTOME 0.4's S2 census gate and S3 selection applied to Sigma_c (c = 1, 3, 6, 9), with
EXHAUSTIVE verification of every released reconstruction."""
import json, os, random, sys
ROOT = os.environ.get('OMEGA42_ROOT', '/home/claude/omega42')
sys.path.insert(0, os.path.join(ROOT, 'records', 'instrument_library'))
import pentome_candidate_v04 as V
led = {x['id']: x for x in json.load(open(os.path.join(ROOT, 'records', 'cobuilder', 'ledger.json'), encoding='utf-8'))['items']}
rng = random.Random(5)
for c in (1, 3, 6, 9):
    for k in (3, 4, 5):
        q = 3 ** k; law = lambda x, qq, c=c: (x[1], (x[0] + x[1] + c * x[1] * x[1]) % qq)
        res = []
        for trial in range(4):
            P = [[rng.randrange(6), rng.randrange(6), rng.randrange(q)] for _ in range(4)]
            p = {'depth': k, 'mode': 'EXPLOIT', 'declared_class': 'polynomial', 'access': 'TRAJECTORY', 'start': (1, rng.randrange(q)),
                 'observable': {'poly': P}, 'verification': {'mode': 'EXHAUSTIVE'}}
            tr = V.investigate(p, ledger=led, law=law)
            s2 = [x for x in tr['stages'] if x['stage'].startswith('S2')][0]['census']
            exact = tr['outcome'] == 'RELEASED' and all(tr['table'][x] == V.poly_eval(P, x, q) for x in tr['table'])
            res.append((tr['outcome'], exact))
        print('c=%d k=%d census %-42s %s' % (c, k, s2[:42], res))
