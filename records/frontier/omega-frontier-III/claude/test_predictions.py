"""test_predictions.py -- runs the registered predictions (predictions.json, SHA-256 8065fd6e...) against exhaustive
censuses: OBSERVED = DIFFERS if census(F_{beta,p^j}) != census(F_{beta,0}) at some depth k with j < k <= depth_limit."""
import json
from search import census
pred = json.load(open('predictions.json')); hits = 0
for x in pred:
    p, b, j = x['p'], x['beta'], x['j']
    fd = next((k for k in range(j + 1, x['depth_limit'] + 1) if census(p, k, b, p ** j) != census(p, k, b, 0)), None)
    obs = 'DIFFERS' if fd else 'EQUAL'; ok = obs == x['predict']; hits += ok
    print('p=%-2d beta=%-3d s=%d j=%d v(a)=%-3s predicted %-7s observed %-7s%s %s' % (p, b, x['s'], j, x['va'], x['predict'], obs,
          ' (first at depth %d)' % fd if fd else ' (to depth %d)' % x['depth_limit'], 'HIT' if ok else 'MISS'), flush=True)
print('%d of %d predictions hit' % (hits, len(pred)))
