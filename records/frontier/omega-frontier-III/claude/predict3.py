"""predict3.py -- criterion C with the split-prime defect of predict2.py fixed (registered before testing).
Split prime (D a nonzero square mod p): lam, mu are p-adic integers (Hensel roots of x^2 - beta x - 1); valuations are
computed in Z_p. Inert prime: Z_p[lam] is the unramified quadratic ring, a domain, and predict2's arithmetic is correct.
C: census(F_{beta,p^j}) != census(F_{beta,0})  <=>  j (d - 1) < w, first at depth j (d - 1) + 1."""
import json, predict2
M = 10
def vint(p, x):
    x %= p ** M
    return next((t for t in range(M) if x % p ** (t + 1)), M) if x else M
def criterion3(p, beta, maxdeg=40):
    D = (beta * beta + 4) % p
    if pow(D, (p - 1) // 2, p) != 1: return predict2.criterion(p, beta, maxdeg)       # inert: domain, correct
    q = p ** M; r = next(t for t in range(p) if (t * t - D) % p == 0)
    Dq = beta * beta + 4
    for _ in range(80): r = (r - (r * r - Dq) * pow(2 * r, -1, q)) % q
    inv2 = pow(2, -1, q); lam = (beta + r) * inv2 % q; mu = (beta - r) * inv2 % q
    assert (lam * mu + 1) % q == 0
    for n in range(2, maxdeg + 1):
        for a in range(n + 1):
            b = n - a; m = pow(lam, a, q) * pow(mu, b, q) % q
            for i, li in enumerate((lam, mu)):
                exact = (a == b + 1 and b % 2 == 0) if i == 0 else (b == a + 1 and a % 2 == 0)
                if exact: continue
                w = vint(p, m - li)
                if w >= 1: return n, w
    return None
if __name__ == '__main__':
    # retrodiction check on all earlier cases first (printed, not used to select)
    for p, b in ((7, 12), (13, 45), (3, 5), (3, 22), (7, 306), (11, 19), (7, 37), (13, 124), (3, 4), (7, 20), (5, 7)):
        print('known case p=%d beta=%d: (d, w) = %s' % (p, b, criterion3(p, b)))
    pred = []
    plan = {19: (2, 3), 11: (4, 4), 31: (2, 2), 17: (3, 3)}    # p: (target d, depth limit)
    for p, (dwant, depth) in plan.items():
        chosen = {}
        for beta in range(1, p ** 3):
            if beta % p == 0 or (beta * beta + 4) % p == 0: continue
            c = criterion3(p, beta)
            if not c or c[0] != dwant: continue
            d, w = c
            if len(chosen.get(w, [])) < 2: chosen.setdefault(w, []).append(beta)
        for w, bs in sorted(chosen.items()):
            for beta in bs:
                for j in (1, 2):
                    differs = j * (dwant - 1) < w
                    if j * (dwant - 1) + 1 > depth and differs: continue
                    if j >= depth: continue
                    pred.append(dict(p=p, beta=beta, d=dwant, w=w, j=j, predict='DIFFERS' if differs else 'EQUAL',
                                     first_depth=j * (dwant - 1) + 1 if differs else None, depth_limit=depth))
    json.dump(pred, open('predictions3.json', 'w'), indent=0)
    for x in pred: print(x)
    print(len(pred), 'predictions registered;', sum(x['predict'] == 'DIFFERS' for x in pred), 'DIFFERS')
