#!/usr/bin/env python3
"""The lineage from Fibonacci to Omega42, step by step (fibonacci.html, "The lineage, and what each step adds").
Python 3, standard library only, a few seconds. Exits 1 if any statement fails. Proposed by ChatGPT (ebcc5d23, bd939748);
recomputed by Claude (CB-905)."""
import itertools, sys
from math import gcd
bad = []
def check(tid, text, ok, value=''):
    print('%s %s %s%s' % ('PASS' if ok else 'FAIL', tid, text, (': %s' % (value,)) if value != '' else ''))
    if not ok: bad.append(tid)
T = lambda x, m: (x[1], (x[0] + x[1]) % m)
def orbits(m):
    seen, lens = set(), {}
    for s in itertools.product(range(m), repeat=2):
        if s in seen: continue
        x, L = s, 0
        while True:
            seen.add(x); x = T(x, m); L += 1
            if x == s: break
        lens[L] = lens.get(L, 0) + 1
    return dict(sorted(lens.items()))
def word(s, m=9, n=24):
    w, x = [], s
    for _ in range(n): w.append(x[0]); x = T(x, m)
    return tuple(w)
check('L2', 'the pair step T(a, b) = (b, a + b) is reversed by (a, b) -> (b - a, a)', all((lambda y: (y[1] - y[0], y[0]))((b, a + b)) == (a, b) for a in range(-20, 21) for b in range(-20, 21)))
w48 = word((0, 1), 9, 100)
check('L3', 'modulo 9 the Fibonacci sequence repeats after 24 terms (the Pisano period of 9), and not sooner', min(k for k in range(1, 99) if w48[k:k + 2] == (0, 1)) == 24)
o9 = orbits(9)
check('L4', 'the 81 states mod 9 form five orbits, 81 = 24 + 24 + 24 + 8 + 1; (0, 1), (2, 1), (2, 5) lie on the three 24-cycles, (0, 3) on the 8-cycle', o9 == {1: 1, 8: 1, 24: 3}, o9)
idx = lambda s: [i for i, c in enumerate(word(s)) if c % 3 == 0]
check('L5', 'in every 24-cycle the first coordinate is divisible by 3 at 6 of the 24 steps, exactly every fourth step (24 = 18 + 6)', all(len(idx(s)) == 6 and all(j - i == 4 for i, j in zip(idx(s), idx(s)[1:])) for s in ((0, 1), (2, 1), (2, 5))))
# L6 phi (a + b phi) = b + (a + b) phi, using phi^2 = phi + 1: represent a + b phi as (a, b)
mul_phi = lambda a, b: (0 + b * 1, a + b * 1)   # phi * a = a phi; phi * b phi = b phi^2 = b + b phi
check('L6', 'multiplying a + b phi by phi gives b + (a + b) phi: the Fibonacci step is multiplication by the golden ratio', all(mul_phi(a, b) == (b, a + b) for a in range(-9, 10) for b in range(-9, 10)))
N = lambda a, b: a * a + a * b - b * b
check('L7', 'the norm N(a, b) = a^2 + ab - b^2 changes sign at every step, so N^2 is conserved', all(N(b, a + b) == -N(a, b) for a in range(-30, 31) for b in range(-30, 31)))
tower = {3 ** k: orbits(3 ** k) for k in range(1, 6)}
check('L8', 'modulo 3^k (k = 1..5, 66,429 states) the law has period 8*3^(k-1) and (3^k + 1)/2 orbits', all(max(v) == 8 * 3 ** (k - 1) and sum(v.values()) == (3 ** k + 1) // 2 for k, v in zip(range(1, 6), tower.values())) and sum(m * m for m in tower) == 66429, [sum(v.values()) for v in tower.values()])
A2 = [[1, 1], [1, 2]]; swapped = [[A2[1][1], A2[1][0]], [A2[0][1], A2[0][0]]]
check('L9', 'two steps give A^2 = [[1, 1], [1, 2]]; with both coordinates exchanged it is [[2, 1], [1, 1]], the population matrix of Penrose rhombus inflation', swapped == [[2, 1], [1, 1]])
pts = list(itertools.product(range(3), repeat=3))
dirs = [d for d in pts if any(d) and d[[i for i in range(3) if d[i]][0]] == 1]
lines = {frozenset(tuple((p[i] + t * d[i]) % 3 for i in range(3)) for t in range(3)) for p in pts for d in dirs}
pairs_covered = {frozenset(q) for L in lines for q in itertools.combinations(sorted(L), 2)}
check('L10', 'the 27 points of the affine space over F3 (the Construct\'s domains, an adopted architecture): 27 * 26 = 702 ordered links; 117 lines in 13 directions of 9 parallel triads; each of the 351 pairs on exactly one line', len(pts) * (len(pts) - 1) == 702 and len(lines) == 117 and len(dirs) == 13 and len(pairs_covered) == 351 and sum(3 for _ in lines) == 351)
fib = [0, 1]
while len(fib) < 60: fib.append(fib[-1] + fib[-2])
ok11 = True
for k in (1, 2, 3):
    m = 3 ** k
    for t in range(1, 25):
        fibre = {}
        for s in itertools.product(range(m), repeat=2):
            x = s
            for _ in range(t): x = T(x, m)
            fibre.setdefault((s[0], x[0]), []).append(s)
        sizes = {len(v) for v in fibre.values()}
        ok11 &= sizes == {gcd(fib[t], m)}
check('L11', 'reading the first coordinate at times 0 and t leaves fibres of gcd(F_t, 3^k) states (k = 1..3, t = 1..24): the state is recovered exactly when 4 does not divide t', ok11)
W = [word(s) for s in itertools.product(range(9), repeat=2)]
wt = {}
for w in W: wt[sum(1 for c in w if c)] = wt.get(sum(1 for c in w if c), 0) + 1
check('L12', 'the 24 first coordinates of a state mod 9 form a code with weights 1 + 8 z^18 + 72 z^22: minimum distance 18, so up to 8 symbol errors are corrected', dict(sorted(wt.items())) == {0: 1, 18: 8, 22: 72} and (18 - 1) // 2 == 8, dict(sorted(wt.items())))
f = lambda v: 3 * v * v + 1   # any function: the interaction law T_f(u, v) = (v, u + v + f(v)) is reversible
Tf = lambda u, v: (v, u + v + f(v)); Tf_inv = lambda u, v: (v - u - f(u), u)
check('L13', 'T_f(u, v) = (v, u + v + f(v)) is reversible for every f, with inverse (u, v) -> (v - u - f(u), u): the choice of f is the added structure', all(Tf_inv(*Tf(u, v)) == (u, v) for u in range(-10, 11) for v in range(-10, 11)))
ok14 = True; tot = good = best = nbest = 0
for mask in range(1, 511):
    if mask > (511 ^ mask): continue
    S = {d for d in range(9) if mask >> d & 1}; tot += 1
    ws = [tuple(int(c in S) for c in w) for w in W]
    if len(set(ws)) < 81: continue
    good += 1; k = next(k for k in range(1, 25) if len({w[:k] for w in ws}) == 81)
    if best == 0 or k < best: best, nbest = k, 1
    elif k == best: nbest += 1
odd = [tuple(int(c in (1, 3, 5, 7)) for c in w[:9]) for w in W]
check('L14', 'nine answers to one yes-or-no question about the first number identify any of the 81 states: of the 255 questions (up to complement) 120 identify every state, 24 in nine steps, the fewest; "is it odd?" (1, 3, 5, 7) is one of them', (tot, good, best, nbest) == (255, 120, 9, 24) and len(set(odd)) == 81, (tot, good, best, nbest))
print('FIBONACCI LINEAGE: %d of 13 | %s' % (13 - len(bad), 'PASS' if not bad else 'FAIL ' + ' '.join(bad)))
sys.exit(1 if bad else 0)
