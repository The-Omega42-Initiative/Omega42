#!/usr/bin/env python3
"""CB-859: recompute ChatGPT ΩRELATION II (75e2d8b4) and answer its question on consecutive records.
Q1 record h = eps v^4 mod 3^k, v uniform: distinct records 2, 4, 10, 28, 83, 247, 739; zero fibre 3^(k - r), r = ceil(k/4); nonzero fibres
   of size 2 3^(3j) (valuation 4j < k); count of nonzero records with valuation 4j: 3^(k - 4j - 1); H(h) and H(v | h) formulas (k = 1 to 7).
Q2 the increment 2 B_S^-1 e1 is primitive for primitive S, so the relational increment determines h exactly (m = 3, 9, 27).
Q3 (answer) the record sequence h_0, h_1, ... of the relative world F(u, v) = (v, u + v + 2 v^4) separates every relative state outside the
   permanently silent set D = 0 mod 3^r (in particular D from -D), while the silent set, of size 3^(2(k - r)), gives only zero records.
   Checked k = 1 to 4 over records of length 60."""
import itertools, math, sys
from collections import Counter, defaultdict
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
L3 = math.log2(3)
want_cnt = [2, 4, 10, 28, 83, 247, 739]; want_zero = [1, 3, 9, 27, 27, 81, 243]
want_H = [0.918295834, 1.974937501, 3.031579168, 4.088220835, 5.450961114, 6.859816670, 8.268672226]
ok1 = True
for k in range(1, 8):
    m = 3 ** k; r = math.ceil(k / 4); c = Counter(pow(v, 4, m) for v in range(m))
    H = -sum(x / m * math.log2(x / m) for x in c.values())
    Hvh = 3 ** -r * (k - r) * L3 + sum(2 / 3 ** (j + 1) * (1 + 3 * j * L3) for j in range(r))
    sizes_ok = True
    for h, n in c.items():
        if h == 0: sizes_ok &= n == 3 ** (k - r)
        else:
            vh = next(i for i in range(k) if h % 3 ** (i + 1)); sizes_ok &= vh % 4 == 0 and n == 2 * 3 ** (3 * (vh // 4))
    counts_ok = all(sum(1 for h in c if h and next(i for i in range(k) if h % 3 ** (i + 1)) == 4 * j) == 3 ** (k - 4 * j - 1) for j in range(r))
    ok1 &= len(c) == want_cnt[k - 1] == 1 + sum(3 ** (k - 4 * j - 1) for j in range(r)) and c[0] == want_zero[k - 1] and abs(H - want_H[k - 1]) < 1e-9
    ok1 &= sizes_ok and counts_ok and abs(Hvh - (k * L3 - H)) < 1e-9
check('Q1 record counts, fibre sizes 3^(k - r) and 2 3^(3j), counts 3^(k - 4j - 1), H(h) and H(v | h) (k = 1 to 7)', ok1)
ok2 = True
for k in (1, 2, 3):
    m = 3 ** k
    for a, b in itertools.product(range(m), repeat=2):
        if a % 3 or b % 3: ok2 &= ((a + b) % 3, (-b) % 3) != (0, 0)
check('Q2 the increment direction (a + b, -b)/N(S) is primitive for primitive S', ok2)
ok3 = True
for k in (1, 2, 3, 4):
    m = 3 ** k; r = math.ceil(k / 4); e = 3 ** r; cls = defaultdict(list)
    for D in itertools.product(range(m), repeat=2):
        u, v = D; rec = []
        for t in range(60): rec.append(pow(v, 4, m)); u, v = v, (u + v + 2 * v ** 4) % m
        cls[tuple(rec)].append(D)
    silent = [D for D in itertools.product(range(m), repeat=2) if D[0] % e == 0 and D[1] % e == 0]
    zero = cls[tuple([0] * 60)]
    others = [c for key, c in cls.items() if any(key)]
    ok3 &= sorted(zero) == sorted(silent) and len(silent) == 3 ** (2 * (k - r)) and all(len(c) == 1 for c in others)
    print('   k = %d: %d record classes; silent class of size %d; every other class a single state: %s' % (k, len(cls), len(zero), all(len(c) == 1 for c in others)))
check('Q3 consecutive records separate every relative state outside the permanently silent set (k = 1 to 4, 60 records)', ok3)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
