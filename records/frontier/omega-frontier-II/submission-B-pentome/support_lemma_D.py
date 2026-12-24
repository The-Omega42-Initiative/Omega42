"""support_lemma_D.py -- closes T_D. After the 7-adic normal form, H_N = N^6 - id has only resonant monomials:
comp 1: z1^i z2^j with i - j = 1 mod 6, comp 2: i - j = 5 mod 6, degree >= 3, integral coefficients; the four monomials
z1^2 z2, z2^5 (comp 1), z1 z2^2, z1^5 (comp 2) have unit coefficients (normal_form_D.py).
Claim, for every depth k <= KMAX and threshold thr in {k, k+1} and valuations (a, b) in [1..k]^2 (k standing for 'at least k'):
 (in)  model condition holds  => every monomial of both components has valuation >= k  (so H_N = 0 mod 7^k);
 (out) model condition fails  => some component has a unit-coefficient monomial of valuation < k that is the strict
       minimum over that component's whole support (so H_N != 0 mod 7^k).
Hence the solution count per neighborhood equals the model count, which is T_D."""
import sys
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30
def support(comp, k):
    r = 1 if comp == 0 else 5
    return [(i, j) for i in range(k + 1) for j in range(k + 1) if 3 <= i + j <= 2 * k and (i - j) % 6 == r]
UNIT = {0: [(2, 1), (0, 5)], 1: [(1, 2), (5, 0)]}
bad = 0
for k, thr in [(k, k + e) for k in range(1, KMAX + 1) for e in (0, 1)]:
    sup = [support(0, thr), support(1, thr)]
    for a in range(1, k + 1):
        for b in range(1, k + 1):
            def val(m):  # exact if no capped coordinate is used, else a lower bound >= k
                exact = not ((a == k and m[0]) or (b == k and m[1]))
                return m[0] * a + m[1] * b, exact
            model = min(2*a + b, 5*b) >= thr and min(a + 2*b, 5*a) >= thr
            if model:
                ok = all(val(m)[0] >= thr for c in (0, 1) for m in sup[c])
            else:
                ok = False
                for c in (0, 1):
                    for u in UNIT[c]:
                        vu, ex = val(u)
                        if ex and vu < thr and all(val(m)[0] > vu for m in sup[c] if m != u):
                            ok = True
            if not ok:
                bad += 1; print('FAIL k=%d thr=%d a=%d b=%d model=%s' % (k, thr, a, b, model))
print('support lemma checked for all k <= %d, thresholds k and k+1 (the leave count), all valuation pairs: %s' % (KMAX, 'PASS' if not bad else '%d failures' % bad))
