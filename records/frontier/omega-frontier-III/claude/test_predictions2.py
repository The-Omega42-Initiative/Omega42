"""test_predictions2.py -- tests a registered prediction file (predictions2.json: defective predictor, kept as registered;
predictions3.json: corrected predictor) against exhaustive censuses; checks the predicted first depth too."""
import json, sys
from search import census
f = sys.argv[1]; pred = json.load(open(f)); hits = dhits = nd = 0
for x in pred:
    p, b, j = x['p'], x['beta'], x['j']
    fd = next((k for k in range(j + 1, x['depth_limit'] + 1) if census(p, k, b, p ** j) != census(p, k, b, 0)), None)
    obs = 'DIFFERS' if fd else 'EQUAL'; ok = obs == x['predict']; hits += ok
    dep = ''
    if x['predict'] == 'DIFFERS' and fd:
        nd += 1; dok = fd == x.get('first_depth', fd); dhits += dok; dep = ' depth predicted %s observed %d %s' % (x.get('first_depth'), fd, 'HIT' if dok else 'MISS')
    print('p=%-2d beta=%-5d d=%s w=%s j=%d predicted %-7s observed %-7s %s%s' % (p, b, x.get('d'), x.get('w'), j, x['predict'], obs, 'HIT' if ok else 'MISS', dep), flush=True)
print('%s: %d of %d outcome predictions hit; first-depth predictions %d of %d' % (f, hits, len(pred), dhits, nd))
