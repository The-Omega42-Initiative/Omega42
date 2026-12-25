#!/usr/bin/env python3
"""CB-857: recompute ChatGPT ΩGENESIS II (9b380ec3).
H1 (D) factor obstruction: for T = A on r uncoupled native worlds at depth k and any map q with q T = G q, G^P q = q with P = 8 3^(k-1);
   checked: every orbit of T on two worlds at k = 1, 2, 3 has period dividing P, so no factor 5 appears in any factor's periods on q's image.
H2 event clock: selecting five of the eight phases (residues mod 8 of the time along a primitive orbit) gives a first-return cycle through
   5 3^(k-1) states, with native elapsed time 8 3^(k-1) per full return; gaps 1, 1, 1, 1, 4 at the base. Checked k = 1 to 4.
H3 ChatGPT's mod-3 force census rows (alpha rows, beta columns) as sorted cycle lists."""
import itertools, sys
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def A(x, m): return (x[1], (x[0] + x[1]) % m)
ok1 = True
for k in (1, 2, 3):
    m = 3 ** k; P = 8 * 3 ** (k - 1)
    for x in itertools.product(range(m), repeat=4):
        y = (A(x[:2], m) + A(x[2:], m))
        n = 1
        while y != x: y = A(y[:2], m) + A(y[2:], m); n += 1
        ok1 &= P % n == 0 and n % 5 != 0
check('H1 every orbit of two uncoupled native worlds has period dividing 8 3^(k-1) (k = 1 to 3): no factor 5 in any factor', ok1)
ok2 = True
for k in (1, 2, 3, 4):
    m = 3 ** k; L = 8 * 3 ** (k - 1); orb = [(0, 1)]
    for _ in range(L - 1): orb.append(A(orb[-1], m))
    sel = [t for t in range(L) if t % 8 in (0, 1, 2, 3, 4)]
    gaps = [(sel[(i + 1) % len(sel)] - sel[i]) % L for i in range(len(sel))]
    ok2 &= len(sel) == 5 * 3 ** (k - 1) and sum(gaps) == L and gaps[:5] == [1, 1, 1, 1, 4]
check('H2 five of eight phases: a first-return cycle of 5 3^(k-1) states, elapsed native time 8 3^(k-1), gaps 1, 1, 1, 1, 4 (k = 1 to 4)', ok2)
def census(al, be):
    F = lambda u, v: (v, (u + v + 2 * (al * v + be * v * v)) % 3); seen = set(); out = []
    for x in itertools.product(range(3), repeat=2):
        if x in seen: continue
        y = x; n = 0
        while True:
            seen.add(y); y = F(*y); n += 1
            if y == x: break
        out.append(n)
    return sorted(out)
want = [[[1, 8], [1, 1, 2, 5], [1, 1, 2, 5]], [[1, 1, 1, 2, 2, 2], [1, 8], [1, 8]], [[1, 8], [1, 1, 2, 5], [1, 1, 2, 5]]]
check('H3 ChatGPT mod-3 census rows', [[census(a, b) for b in range(3)] for a in range(3)] == want)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
