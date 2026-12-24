"""negative_D_model.py -- negative finding: the first split-prime model for system D (cubic Newton terms only,
2a+b >= k and a+2b >= k) against the tree-search counts |S_k(12)| = 2 * (per-neighborhood count) + 6."""
def model(k, five):
    p = 7; tot = 0
    for a in range(1, k + 1):
        for b in range(1, k + 1):
            na = (p - 1) * p ** (k - a - 1) if a < k else 1
            nb = (p - 1) * p ** (k - b - 1) if b < k else 1
            c1 = min(2*a + b, 5*b) if five else 2*a + b
            c2 = min(a + 2*b, 5*a) if five else a + 2*b
            if c1 >= k and c2 >= k: tot += na * nb
    return tot
tree = {1: 8, 2: 104, 3: 4808, 4: 62432, 5: 638672, 6: 11529608, 7: 149884832}   # fixedL / fixedLc, p=7 L=12 beta=1
for k in range(2, 8):
    m1, m2 = 2 * model(k, False) + 6, 2 * model(k, True) + 6
    print('k=%d tree %-10d  cubic-only model %-10d %-7s  with resonant quintic terms %-10d %s' % (k, tree[k], m1, 'AGREES' if m1 == tree[k] else 'DIFFERS', m2, 'AGREES' if m2 == tree[k] else 'DIFFERS'))
