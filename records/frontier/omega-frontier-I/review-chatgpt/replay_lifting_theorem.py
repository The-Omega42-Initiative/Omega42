"""replay_lifting_theorem.py -- independent check of the lifting theorem stated in ChatGPT's OmegaFRONTIER I submission
(its sigma_frontier.py was not found in the repository, so the statement is re-implemented from its text):

  for a parent orbit of length L at depth k represented by x, R_x(u) = b_x + J_L(x) u mod 3 with
  b_x = (F^L(x) - x) / 3^k mod 3; descendant lengths are L * (cycle lengths of R_x).

Checks: (1) the theorem for every orbit, c = 0, 1, 2, 3, 9, depths 1-4 (the 20 comparisons ChatGPT reports) and for c = 1
at depths 1-5; (2) the theorem's census against exhaustive enumeration through depth 6 for c = 1; (3) the theorem for a
second prime (p = 5) and a cubic map, which the 'compatible polynomial permutations over prime-power rings' extension
covers; (4) |AGL(2, 3)| = 432; (5) negative control: dropping b_x (the translation) breaks the prediction."""
import itertools
from collections import Counter

def make(c, p, deg=2):
    return lambda x, q: (x[1], (x[0] + x[1] + c * pow(x[1], deg, q)) % q)

def cycles(F, p, k):
    q = p ** k; seen = set(); out = []
    for a in range(q):
        for b in range(q):
            if (a, b) in seen: continue
            o, x = [], (a, b)
            while x not in seen: seen.add(x); o.append(x); x = F(x, q)
            out.append(o)
    return out

def jac(F, x, L, p, q1):
    """J_L(x) mod p by finite differences of F^L at precision q1 = p^(k+1)... computed exactly from integer lifts"""
    def it(y):
        for _ in range(L): y = F(y, q1 * p)
        return y
    base = it(x)
    cols = []
    for e in ((p, 0), (0, p)):                         # F^L(x + p e) - F^L(x) = p J e mod p^2
        y = it(((x[0] + e[0]) % (q1 * p), (x[1] + e[1]) % (q1 * p)))
        cols.append((((y[0] - base[0]) // p) % p, ((y[1] - base[1]) // p) % p))
    return ((cols[0][0], cols[1][0]), (cols[0][1], cols[1][1]))

def predict(F, p, k, drop_b=False):
    q, q1 = p ** k, p ** (k + 1)
    out = Counter()
    for o in cycles(F, p, k):
        L, x = len(o), o[0]; y = x
        for _ in range(L): y = F(y, q1)
        b = (0, 0) if drop_b else ((((y[0] - x[0]) % q1) // q) % p, (((y[1] - x[1]) % q1) // q) % p)
        J = jac(F, x, L, p, q1)
        R = lambda u: ((b[0] + J[0][0] * u[0] + J[0][1] * u[1]) % p, (b[1] + J[1][0] * u[0] + J[1][1] * u[1]) % p)
        seen = set()
        for u in itertools.product(range(p), repeat=2):
            if u in seen: continue
            n, z = 0, u
            while z not in seen: seen.add(z); z = R(z); n += 1
            out[L * n] += 1
    return out

def actual(F, p, k):
    return Counter(len(o) for o in cycles(F, p, k))

ok = True
n = 0
for c in (0, 1, 2, 3, 9):
    for k in (1, 2, 3, 4):
        good = predict(make(c, 3), 3, k) == actual(make(c, 3), 3, k + 1); n += 1; ok &= good
print('1. lifting theorem, c in {0,1,2,3,9}, depths 1-4 -> 2-5: %d of %d comparisons agree' % (n if ok else 0, n))
good = predict(make(1, 3), 3, 5) == actual(make(1, 3), 3, 6)
print('   c = 1, depth 5 -> 6:', good); ok &= good
cen = [sum(actual(make(1, 3), 3, k).values()) for k in range(1, 7)]
print('2. orbit counts of Sigma, depths 1-6:', cen, cen == [4, 9, 40, 169, 736, 2923]); ok &= cen == [4, 9, 40, 169, 736, 2923]
g5 = all(predict(make(1, 5), 5, k) == actual(make(1, 5), 5, k + 1) for k in (1, 2))
g3 = all(predict(make(1, 3, deg=3), 3, k) == actual(make(1, 3, deg=3), 3, k + 1) for k in (1, 2, 3))
print('3. extension: p = 5 (depths 1-2) %s; cubic map (b, a + b + b^3) mod 3^k (depths 1-3) %s' % (g5, g3)); ok &= g5 and g3
gl = sum(1 for M in itertools.product(range(3), repeat=4) if (M[0] * M[3] - M[1] * M[2]) % 3)
print('4. |GL(2,3)| = %d, |AGL(2,3)| = %d' % (gl, gl * 9)); ok &= gl * 9 == 432
bad = predict(make(1, 3), 3, 3, drop_b=True) != actual(make(1, 3), 3, 4)
print('5. negative control: dropping the translation b_x breaks the prediction at depth 3 -> 4:', bad); ok &= bad
print('REPLAY OF THE LIFTING THEOREM:', 'PASS' if ok else 'FAIL')
