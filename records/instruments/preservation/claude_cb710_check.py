"""CB-710: Claude's independent derivation and enumeration for ChatGPT's CB-709 verification request
(the all-depth extension of CB-597). Written without the author's code; pure Python, standard library.

R_k = (Z/3^k)[phi], phi^2 = phi + 1, elements a + b*phi stored as pairs (a, b). A = multiplication by phi
(the native law T(a, b) = (b, a + b) in these coordinates), S = multiplication by 2 (2I).
Statements checked for k = 1..5 (k = 5: 59049 elements):
 1. ord A = 8*3^(k-1);  2. ord S = 2*3^(k-1);  3. A^4 = -I + 3A^2;
 4. the first e > 0 with A^e scalar is 4*3^(k-1), and A^e = -I there;  5. <A> meets <S> in {I, -I};
 6. |<A, S>| = 8*9^(k-1) = number of units of R_k, so <A, S> is the whole unit group;
 7. <A, S> acts transitively on every nonzero valuation stratum 3^j * units (j < k);
 8. structure: the unit group is C8 x C(3^(k-1)) x C(3^(k-1)) (element-order census against that group);
 9. a linear observation h has h(Sx) = 2 h(x) for every x: the S-shifted reading adds nothing.
Run: python3 claude_cb710_check.py  (no assert statements; identical under -O)
"""
from math import gcd
from itertools import product

results = []
def check(label, ok):
    results.append(ok)
    print('%-4s %s' % ('PASS' if ok else 'FAIL', label))

def mul(x, y, m):
    a, b = x; c, d = y                      # (a + b phi)(c + d phi), phi^2 = phi + 1
    return ((a * c + b * d) % m, (a * d + b * c + b * d) % m)

def order(x, m):
    e, y = 1, x
    while y != (1, 0):
        y = mul(y, x, m); e += 1
    return e

def lcm(a, b): return a * b // gcd(a, b)

def census_abelian(k):
    """element-order census of C8 x C(3^(k-1)) x C(3^(k-1))"""
    q = 3 ** (k - 1); cnt = {}
    for a in range(8):
        oa = 8 // gcd(a, 8)
        for b in range(q):
            ob = q // gcd(b, q)
            for c in range(q):
                o = lcm(lcm(oa, ob), q // gcd(c, q))
                cnt[o] = cnt.get(o, 0) + 1
    return cnt

for k in range(1, 6):
    m = 3 ** k
    phi, two, one, minus = (0, 1), (2 % m, 0), (1, 0), (m - 1, 0)
    oA, oS = order(phi, m), order(two, m)
    check('k=%d ord A = %d = 8*3^(k-1)' % (k, oA), oA == 8 * 3 ** (k - 1))
    check('k=%d ord S = %d = 2*3^(k-1)' % (k, oS), oS == 2 * 3 ** (k - 1))
    p2 = mul(phi, phi, m); p4 = mul(p2, p2, m)
    check('k=%d A^4 = -I + 3A^2' % k, p4 == ((-1 + 3 * p2[0]) % m, (3 * p2[1]) % m))
    powA = [one]
    for _ in range(oA - 1): powA.append(mul(powA[-1], phi, m))
    scal = [e for e in range(1, oA) if powA[e][1] == 0]
    check('k=%d first scalar power of A at e = %d = 4*3^(k-1), value -I' % (k, scal[0] if scal else -1),
          bool(scal) and scal[0] == 4 * 3 ** (k - 1) and powA[scal[0]] == minus and scal == [scal[0]])
    powS = {one}; y = one
    for _ in range(oS): y = mul(y, two, m); powS.add(y)
    check('k=%d <A> meets <S> in {I, -I}' % k, set(powA) & powS == {one, minus})
    G = {mul(a, s, m) for a in powA for s in powS}
    units = {(a, b) for a in range(m) for b in range(m) if (a % 3, b % 3) != (0, 0)}
    check('k=%d |<A,S>| = %d = 8*9^(k-1) = number of units' % (k, len(G)), len(G) == 8 * 9 ** (k - 1) and G == units)
    ok = True
    for j in range(k):
        stratum = {(a, b) for a in range(m) for b in range(m) if (a, b) != (0, 0)
                   and min(v for v in (k, *[i for i in range(k) if (a % 3 ** (i + 1), b % 3 ** (i + 1)) != (0, 0)][:1])) == j}
        orbit = {mul(g, (3 ** j % m, 0), m) for g in G}
        ok &= orbit == stratum
    check('k=%d transitive on each of the %d nonzero valuation strata' % (k, k), ok)
    cnt = {}
    for g in G:
        o = order(g, m); cnt[o] = cnt.get(o, 0) + 1
    check('k=%d unit group = C8 x C%d x C%d (order census)' % (k, 3 ** (k - 1), 3 ** (k - 1)), cnt == census_abelian(k))
    if k <= 3:
        okh = all(((u * 2 * x[0] + v * 2 * x[1]) - 2 * (u * x[0] + v * x[1])) % m == 0
                  for u, v in product(range(m), repeat=2) for x in product(range(m), repeat=2))
        check('k=%d every linear h: h(Sx) = 2h(x) (redundant reading)' % k, okh)

print('%d of %d checks pass' % (sum(results), len(results)))
