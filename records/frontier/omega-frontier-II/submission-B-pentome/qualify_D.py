"""qualify_D.py -- OmegaQUALIFY on representations of the split-prime twelve-family, without census data.
Representation R_cubic keeps only the cubic Newton vertices (2a+b, a+2b); its structural assumption is that no other
resonant monomial lies below the cubic Newton polygon. The normal form (normal_form_D.txt) shows z2^5 and z1^5 with
unit coefficients, so the assumption fails. The check also predicts WHERE the representation first fails: the first
depth at which the valuation regions differ (with the p-adic weights) -- computed here from geometry alone, then
compared with the tree search (negative_D_model.txt: R_cubic first differs at k = 6)."""
def region(k, five):
    return {(a, b) for a in range(1, k + 1) for b in range(1, k + 1)
            if (min(2*a + b, 5*b) if five else 2*a + b) >= k and (min(a + 2*b, 5*a) if five else a + 2*b) >= k}
first = next(k for k in range(1, 40) if region(k, True) != region(k, False))
print('first depth where R_cubic and the qualified representation differ (any p): k =', first)
print('valuation pairs in the difference at that depth:', sorted(region(first, False) - region(first, True)))
print('tree search (p = 7): R_cubic agrees at k = 2..5 and first differs at k = 6 -> prediction', 'CONFIRMED' if first == 6 else 'REFUTED')
print('p = 13 tree search reaches k <= 5 only: it cannot discriminate the two representations (both agree below k = 6)')
