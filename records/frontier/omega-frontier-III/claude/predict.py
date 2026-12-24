"""predict.py -- registers predictions of the revised rule BEFORE any census is run on these cases:
   R: census(F_{beta,p^j}) = census(F_{beta,0}) at every depth  <=>  j >= max(v_p(beta) + 1, -v_p(a(beta)))
a(beta) = first Birkhoff twist coefficient (twist.py). Cases: p = 11, 13 (all beta < p^2 with v(a) <= -2, plus
controls), v_p(beta) >= 1 at p = 3, 5, 7, and the two open cells of table.py (p = 3 beta = 22 j = 3; p = 7 beta = 306 j = 4)."""
import json, math, twist
def vint(p, n):
    if n == 0: return 99
    r = 0
    while n % p == 0: n //= p; r += 1
    return r
def va(p, b):
    f, lam, mu = twist.normal_form(b); a = f[0].get((3, 2), twist.K(0)) / lam
    return twist.vK(a, p, b)
pred = []
for p in (11, 13):
    neg, ctrl = [], []
    for b in range(1, p * p):
        if b % p == 0: continue
        v = va(p, b)
        (neg if v <= -2 else ctrl).append((b, v))
    for b, v in neg + ctrl[:4]:
        for j in (1, 2):
            pred.append(dict(p=p, beta=b, j=j, va=str(v), s=0, predict='DIFFERS' if j < -v else 'EQUAL', depth_limit=3))
for p, bs in ((3, (3, 6, 12, 15, 9, 18)), (5, (5, 10, 15, 25)), (7, (7, 14, 21))):
    for b in bs:
        v = va(p, b); s = vint(p, b)
        for j in range(1, s + 3):
            if j <= s: continue
            pred.append(dict(p=p, beta=b, j=j, va=str(v), s=s, predict='DIFFERS' if j < max(s + 1, -v) else 'EQUAL', depth_limit={3: 7, 5: 5, 7: 4}[p]))
pred.append(dict(p=3, beta=22, j=3, va='-4', s=0, predict='DIFFERS', depth_limit=9))
pred.append(dict(p=7, beta=306, j=4, va='-4', s=0, predict='EQUAL', depth_limit=5))
json.dump(pred, open('predictions.json', 'w'), indent=0)
print(len(pred), 'predictions;', sum(x['predict'] == 'DIFFERS' for x in pred), 'predict DIFFERS')
for x in pred:
    if x['predict'] == 'DIFFERS' or x['s'] > 0: print(x)
