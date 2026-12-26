"""CB-905: independent replay of the computations in ChatGPT's website records of 26 December 2026
(44777764 website source audit, ebcc5d23 Fibonacci lineage, bd939748 discovery gallery).
W1 orbit census of T(a, b) = (b, a + b) mod 3^k, k = 1..5: orbit lengths and counts; total orbits (3^k + 1)/2; 66,429 states in all
W2 period P_k = 8 * 3^(k-1); the canonical seed (2, 5), Lucas (2, 1) and (0, 1) each on a 24-cycle mod 9; (0, 3) on the 8-cycle
W3 norm N(a, b) = a^2 + ab - b^2 changes sign under T (so N^2 is conserved), over the integers and mod 9
W4 phi (a + b phi) = b + (a + b) phi, and A^2 with the coordinates exchanged is [[2, 1], [1, 1]]
W5 the 24-symbol first-coordinate code mod 9: weight distribution 1 + 8 z^18 + 72 z^22, minimum distance 18, corrects 8
W6 binary apertures: for each of the 255 nonempty subsets S of Z/9 (ChatGPT counts one per complementary pair), the observation
   [first coordinate in S] along the orbit; rules identifying all 81 states, the least number of observations, and how many reach it
W8 in each 24-cycle mod 9 the first coordinate is divisible by 3 exactly every fourth step: 6 of 24 phases (24 = 18 + 6)
W7 two first-coordinate readings at t = 0 and t = 1 reconstruct the pair (2, 5)
"""
import itertools
res = []
def check(name, ok, note=''):
    res.append(bool(ok)); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def orbits(m):
    seen = set(); lens = {}
    for a in range(m):
        for b in range(m):
            if (a, b) in seen: continue
            x = (a, b); L = 0
            while True:
                seen.add(x); x = (x[1], (x[0] + x[1]) % m); L += 1
                if x == (a, b): break
            lens[L] = lens.get(L, 0) + 1
    return lens
ref = {3: {1: 1, 8: 1}, 9: {1: 1, 8: 1, 24: 3}, 27: {1: 1, 8: 1, 24: 3, 72: 9}, 81: {1: 1, 8: 1, 24: 3, 72: 9, 216: 27}, 243: {1: 1, 8: 1, 24: 3, 72: 9, 216: 27, 648: 81}}
got = {m: orbits(m) for m in ref}
tot = sum(m * m for m in ref)
check('W1 orbit census mod 3, 9, 27, 81, 243 equals the record; total orbits %s = (3^k + 1)/2; %d states' % ([sum(v.values()) for v in got.values()], tot),
      got == ref and [sum(v.values()) for v in got.values()] == [(3 ** k + 1) // 2 for k in range(1, 6)] and tot == 66429)
def period(x, m):
    y = (x[1], (x[0] + x[1]) % m); n = 1
    while y != x: y = (y[1], (y[0] + y[1]) % m); n += 1
    return n
check('W2 maximal period 8*3^(k-1) and the named seeds mod 9: (0,1), (2,1), (2,5) on 24-cycles, (0,3) on the 8-cycle', [max(got[3 ** k]) for k in range(1, 6)] == [8 * 3 ** (k - 1) for k in range(1, 6)] and [period(s, 9) for s in ((0, 1), (2, 1), (2, 5), (0, 3))] == [24, 24, 24, 8])
cyc = lambda s: frozenset(itertools.islice((lambda: (yield from iter(lambda: None, 1)))(), 0)) if False else None
def orbit_set(s, m):
    x = s; out = set()
    while x not in out: out.add(x); x = (x[1], (x[0] + x[1]) % m)
    return out
check('W2b the three 24-cycles mod 9 are distinct: (0,1), (2,1), (2,5) lie on different orbits', len({frozenset(orbit_set(s, 9)) for s in ((0, 1), (2, 1), (2, 5))}) == 3)
N = lambda a, b: a * a + a * b - b * b
check('W3 N(T(a, b)) = -N(a, b) for |a|, |b| <= 30 and for all 81 states mod 9', all(N(b, a + b) == -N(a, b) for a in range(-30, 31) for b in range(-30, 31)) and all((N(b, (a + b) % 9) + N(a, b)) % 9 == 0 for a in range(9) for b in range(9)))
import sympy as sp
p, a_, b_ = sp.symbols('phi a b')
lhs = sp.expand(p * (a_ + b_ * p)).subs(p ** 2, p + 1)
A2 = sp.Matrix([[0, 1], [1, 1]]) ** 2; Pm = sp.Matrix([[0, 1], [1, 0]])
check('W4 phi(a + b phi) = b + (a + b) phi; A^2 = [[1,1],[1,2]] and with both coordinates exchanged [[2,1],[1,1]]', sp.expand(lhs - (b_ + (a_ + b_) * p)) == 0 and A2 == sp.Matrix([[1, 1], [1, 2]]) and Pm * A2 * Pm == sp.Matrix([[2, 1], [1, 1]]))
def word(a, b, m=9, n=24):
    w = []; x = (a, b)
    for _ in range(n): w.append(x[0]); x = (x[1], (x[0] + x[1]) % m)
    return tuple(w)
W = {(a, b): word(a, b) for a in range(9) for b in range(9)}
wt = {}
for w in W.values(): k = sum(1 for c in w if c); wt[k] = wt.get(k, 0) + 1
# the code is linear (T is linear), so the minimum distance is the minimum nonzero weight; check pairwise too
dmin = min(sum(1 for u, v in zip(x, y) if u != v) for x, y in itertools.combinations(W.values(), 2))
check('W5 the 24-symbol code: weights %s (1 + 8 z^18 + 72 z^22), pairwise minimum distance %d, corrects %d' % (dict(sorted(wt.items())), dmin, (dmin - 1) // 2), wt == {0: 1, 18: 8, 22: 72} and dmin == 18 and (dmin - 1) // 2 == 8)
ok_rules = 0; best = None; nbest = 0; total = 0
for mask in range(1, 512):
    S = {d for d in range(9) if mask >> d & 1}
    if len(S) == 9: continue
    if mask > (511 ^ mask): continue      # one representative of each complementary pair
    total += 1
    words = {s: tuple(int(c in S) for c in W[s]) for s in W}
    if len(set(words.values())) < 81: continue
    ok_rules += 1
    k = next(k for k in range(1, 25) if len({w[:k] for w in words.values()}) == 81)
    if best is None or k < best: best, nbest = k, 1
    elif k == best: nbest += 1
check('W6 binary apertures: %d rules up to complement, %d identify all 81 states, least observations %d, reached by %d rules' % (total, ok_rules, best, nbest), (total, ok_rules, best, nbest) == (255, 120, 9, 24))
w0, w1 = 2, 5
check('W7 readings x0 = 2 and x1 = 5 (first coordinate at t = 0 and t = 1) reconstruct (2, 5): the state is (x0, x1)', word(2, 5)[:2] == (2, 5))
ok8 = True
for sd in ((0, 1), (2, 1), (2, 5)):
    w = word(*sd); idx = [i for i, c in enumerate(w) if c % 3 == 0]
    ok8 &= len(idx) == 6 and all((j - i) == 4 for i, j in zip(idx, idx[1:])) and (idx[0] + 24 - idx[-1]) == 4
check('W8 every great cycle: the first coordinate is divisible by 3 on 6 of 24 phases, exactly every fourth step', ok8)
print('ALL PASS' if all(res) else 'SOME FAIL')
