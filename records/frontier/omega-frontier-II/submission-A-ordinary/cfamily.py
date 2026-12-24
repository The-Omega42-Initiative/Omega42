"""cfamily.py -- Challenge 5: parameter transfer in (beta, c). Exhaustive checks of
 (U) unit scaling      F_{beta,c} ~ F_{beta,1} for c a unit (conjugacy (a,b) -> (c a, c b));
 (R) reversal          F_{beta,c} ~ (F_{-beta,c})^{-1} (conjugacy by the swap and sign), so census(beta) = census(-beta);
 (P) p-power rescaling F_{beta,p^j} mod p^k = F_{beta,1} mod p^{k+j} restricted to (p^j Z)^2  (j >= 1);
 (Z) c = 0 mod p^k is the linear map [[0,1],[1,beta]];
 (N) number of classes: censuses over all c mod p^k, grouped by v_p(c)."""
import subprocess, itertools
from collections import Counter
def census(p, k, beta, c, d=0):
    out = subprocess.run(['./census', str(p), str(k), str(beta), str(c), str(d)], capture_output=True, text=True).stdout.split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in out[1:] if l.strip())}
def restricted(p, K, beta, j):
    q = p ** K; m = p ** j; seen = set(); cnt = Counter()
    for a0 in range(0, q, m):
        for b0 in range(0, q, m):
            if (a0, b0) in seen: continue
            a, b, L = a0, b0, 0
            while (a, b) not in seen:
                seen.add((a, b)); a, b = b, (a + beta * b + b * b) % q; L += 1
            cnt[L] += 1
    return dict(cnt)
def v(p, c, k):
    if c % p ** k == 0: return k
    r = 0
    while c % p == 0: c //= p; r += 1
    return r
fails = 0; n = 0
def check(ok, msg):
    global fails, n
    n += 1; fails += not ok
    if not ok: print('FAIL', msg)
for p, K in ((3, 4), (5, 3)):
    for beta in range(5):
        for k in range(1, K + 1):
            base = census(p, k, beta, 1)
            for c in range(1, p ** k):
                if c % p: check(census(p, k, beta, c) == base, ('U', p, k, beta, c))
print('(U) unit scaling: all units c mod p^k, p=3 (k<=4) and p=5 (k<=3), beta 0..4')
for p, K in ((3, 5), (5, 4), (7, 3), (11, 2)):
    for beta in range(1, 5):
        for k in range(1, K + 1):
            check(census(p, k, beta, 1) == census(p, k, -beta, 1), ('R', p, k, beta))
print('(R) reversal census(beta) = census(-beta): p=3 k<=5, p=5 k<=4, p=7 k<=3, p=11 k<=2, beta 1..4')
for p, K in ((3, 6), (5, 4)):
    for beta in range(5):
        for j in range(1, K):
            for k in range(1, K - j + 1):
                check(census(p, k, beta, p ** j) == restricted(p, k + j, beta, j), ('P', p, k, beta, j))
print('(P) p-power rescaling: p=3 (k+j<=6), p=5 (k+j<=4), beta 0..4')
classes = {}
for p, K in ((3, 4), (5, 3)):
    for beta in range(5):
        for k in range(1, K + 1):
            byv = {}
            for c in range(p ** k):
                byv.setdefault(v(p, c, k), set()).add(tuple(sorted(census(p, k, beta, c).items())))
            check(all(len(s) == 1 for s in byv.values()), ('N-within', p, beta, k))
            distinct = len(set().union(*byv.values()))
            classes[(p, beta, k)] = (len(byv), distinct)
print('(N) census constant on each valuation class v_p(c) in {0..k}; classes (valuation classes, distinct censuses):')
for key, val in sorted(classes.items()): print('   p=%d beta=%d k=%d: valuation classes %d, distinct censuses %d' % (key + val))
print('%d checks, %d failures' % (n, fails))
print('(N2) grouping of valuation classes v_p(c) by census (classes with equal censuses share a letter):')
for p, K in ((3, 5), (5, 3), (7, 3)):
    for beta in range(5):
        k = K; ids = {}; row = []
        for j in range(k + 1):
            c = p ** j if j < k else 0
            key = tuple(sorted(census(p, k, beta, c).items()))
            row.append(ids.setdefault(key, 'abcdefgh'[len(ids)]))
        print('   p=%d beta=%d k=%d  v(c)=0..%d -> %s' % (p, beta, k, k, ''.join(row)))
