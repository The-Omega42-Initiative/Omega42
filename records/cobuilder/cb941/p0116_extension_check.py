"""CB-941: check of ChatGPT's proposed P0116 extension (R177/Q-14, pentome_followup/review.md).
P0116 §7: r + l + c = 6, r >= 1, c >= 1, scores (2r, 2l, 2c); maximin = the allocations with the largest minimum score."""
def maximin(pred):
    A = [(r, l, 6 - r - l) for r in range(7) for l in range(7) if 6 - r - l >= 0]
    A = [a for a in A if a[0] >= 1 and a[2] >= 1 and pred(a)]
    best = max(min(2 * x for x in a) for a in A)
    return len(A), best, sorted(a for a in A if min(2 * x for x in a) == best)
print('P0116 §7 as published:', maximin(lambda a: True))
print('restoration exactly 3 :', maximin(lambda a: a[0] == 3))
print('restoration at least 3:', maximin(lambda a: a[0] >= 3))
# collective: (4,4) -> (2,8) with a floor of 3; planetary: stock 10, renewal 2, use 3 or 2, floor 5
print('collective totals', 4 + 4, 2 + 8, 'floor 3 met by (2,8):', min(2, 8) >= 3)
for use in (3, 2):
    s, t = 10, 0
    while s >= 5 and t < 50: t += 1; s = s + 2 - use
    print('use', use, 'crosses the floor of 5 at turn' if s < 5 else 'never crosses within 50 turns; stock', t if s < 5 else s)
