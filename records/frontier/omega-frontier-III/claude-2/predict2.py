"""predict2.py -- criterion C, registered before testing on fresh (p, beta):
For beta a unit with D = beta^2 + 4 a unit, let lam, mu = -1/lam be the eigenvalues of L in Z_p[lam]; d = least degree >= 2 of a
monomial z1^a z2^b with lam^a mu^b = lam_i mod p that is NOT an exact resonance of F (exact: a = b+1, b even, for lam;
b = a+1, a even, for mu); w = v_p(lam^a mu^b - lam_i) for that monomial. Prediction:
   census(F_{beta,p^j}) != census(F_{beta,0})  <=>  j (d - 1) < w,   first at depth j (d - 1) + 1."""
import json
M = 8
def ev_arith(p, beta):
    q = p ** M
    def mul(x, y):   # elements a + b lam, lam^2 = beta lam + 1
        a, b = x; c, d = y
        return ((a * c + b * d) % q, (a * d + b * c + b * d * beta) % q)
    return q, mul
def pw(x, e, mul):
    r = (1, 0)
    for _ in range(e): r = mul(r, x)
    return r
def v(p, x):
    return min(next((t for t in range(M) if c % p ** (t + 1)), M) if c else M for c in x)
def criterion(p, beta, maxdeg=40):
    q, mul = ev_arith(p, beta)
    lam = (0, 1); mu = ((beta) % q, q - 1)          # mu = beta - lam
    best = None
    for n in range(2, maxdeg + 1):
        for a in range(n + 1):
            b = n - a; m = mul(pw(lam, a, mul), pw(mu, b, mul))
            for i, li in enumerate((lam, mu)):
                exact = (a == b + 1 and b % 2 == 0) if i == 0 else (b == a + 1 and a % 2 == 0)
                if exact: continue
                diff = ((m[0] - li[0]) % q, (m[1] - li[1]) % q)
                if v(p, diff) >= 1:
                    w = v(p, diff)
                    if best is None or w > best[1]: best = (n, w) if best is None else best
                    return n, w
    return None
def ordL(p, beta):
    q, mul = ev_arith(p, beta); lam = (0, 1); x = lam
    for n in range(1, 2 * p * p + 2):
        if x == (1, 0) or (x[0] % p == 1 and x[1] % p == 0): return n
        x = mul(x, lam)
if __name__ == '__main__':
    pred = []
    plan = {19: (6, [1, 2, 3], 3), 17: (8, [1, 2, 3], 3), 11: (10, [3, 4, 5], 4)}
    for p, (Nwant, wants, depth) in plan.items():
        chosen = {}
        for beta in range(1, p ** 3):
            if beta % p == 0 or (beta * beta + 4) % p == 0: continue
            c = criterion(p, beta)
            if c is None: continue
            d, w = c
            if 2 * d + 2 != Nwant and d != Nwant // 2 - 1: continue
            if w in wants and len(chosen.get(w, [])) < 2: chosen.setdefault(w, []).append((beta, d, w))
        for w, lst in sorted(chosen.items()):
            for beta, d, w in lst:
                for j in (1, 2):
                    if j * (d - 1) + 1 > depth and j * (d - 1) < w: continue          # not observable within depth
                    differs = j * (d - 1) < w
                    pred.append(dict(p=p, beta=beta, d=d, w=w, j=j, predict='DIFFERS' if differs else 'EQUAL',
                                     first_depth=j * (d - 1) + 1 if differs else None, depth_limit=depth))
    json.dump(pred, open('predictions2.json', 'w'), indent=0)
    for x in pred: print(x)
    print(len(pred), 'predictions registered')
