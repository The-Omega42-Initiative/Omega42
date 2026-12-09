"""Independent Python re-derivation (Claude) of CB-260 and CB-261 (OmegaCHI-OmegaARD allocation balance).
Exact Fractions; no shared code with ChatGPT's instruments."""
from fractions import Fraction as F
import random
ok = 0
def ck(c, m):
    global ok
    if not c: raise SystemExit('FAIL ' + m)
    ok += 1
def step260(D, p):
    D = [d + x for d, x in zip(D, p)]
    i = max(range(len(D)), key=lambda j: (D[j], -j))   # first index among maxima
    D[i] -= 1; return D, i
# CB-260 census: all 406 triples (a,b,c)/27, 81 steps; bounds and closure at step 27
T = [(a, b, 27-a-b) for a in range(28) for b in range(28-a)]
lo, hi = 0, 0
for t in T:
    p = [F(x, 27) for x in t]; D = [F(0)]*3
    for s in range(1, 82):
        D, _ = step260(D, p)
        ck(sum(D) == 0 and all(F(-2, 3) <= d <= F(4, 3) for d in D), 'CB-260 bounds')
        lo, hi = min(lo, min(D)*27), max(hi, max(D)*27)
        if s % 27 == 0: ck(all(d == 0 for d in D), 'closure at multiples of N')
ck((lo, hi) == (-18, 22), 'scaled extrema -18/22')
# time-varying shares: every ordered pair of target triples over two assignments, from D=0
for t in T:
    for u in T:
        D, _ = step260([F(0)]*3, [F(x, 27) for x in t]); D, _ = step260(D, [F(x, 27) for x in u])
        ck(sum(D) == 0 and min(D) >= F(-2, 3) and max(D) <= F(4, 3), 'two-step varying shares')
# general bounds and closure for m=2..7 with random varying shares and random tie choices
rng = random.Random(42)
for m in range(2, 8):
    for trial in range(40):
        N = rng.randint(1, 30); a = [0]*m
        for _ in range(N): a[rng.randrange(m)] += 1
        D = [F(0)]*m
        for s in range(1, 2*N+1):
            D = [d + F(x, N) for d, x in zip(D, a)]
            top = [j for j in range(m) if D[j] == max(D)]; D[rng.choice(top)] -= 1
            ck(min(D) >= F(-(m-1), m) and max(D) <= F((m-1)**2, m), 'CB-260 bounds, any ties')
            if s % N == 0: ck(all(d == 0 for d in D), 'CB-260 closure, any ties')
        D = [F(0)]*m
        for s in range(60):   # arbitrary time-varying p
            w = [rng.randint(0, 5) for _ in range(m)]; w[rng.randrange(m)] += 1
            D = [d + F(x, sum(w)) for d, x in zip(D, w)]
            top = [j for j in range(m) if D[j] == max(D)]; D[rng.choice(top)] -= 1
            ck(sum(D) == 0 and min(D) >= F(-(m-1), m), 'CB-260 varying p')
# CB-261 weighted: select max BEFORE adding; D_i += c(p_i - x_i), cost c in (0, C]
for m in range(2, 7):
    for trial in range(40):
        C = F(rng.randint(1, 9)); D = [F(0)]*m
        for s in range(80):
            w = [rng.randint(0, 5) for _ in range(m)]; w[rng.randrange(m)] += 1
            p = [F(x, sum(w)) for x in w]
            top = [j for j in range(m) if D[j] == max(D)]; i = rng.choice(top)
            c = C * F(rng.randint(1, 10), 10)
            D = [d + c*(x - (j == i)) for j, (d, x) in enumerate(zip(D, p))]
            ck(sum(D) == 0 and min(D) >= -C and max(D) <= (m-1)*C, 'CB-261 weighted bounds')
# CB-261 blocked programme: equal shares, A unavailable for 81 unit assignments
p = [F(1, 3)]*3; D = [F(0)]*3
for s in range(81):
    i = max((1, 2), key=lambda j: (D[j], -j))
    D = [d + x - (j == i) for j, (d, x) in enumerate(zip(D, p))]
ck(D[0] == 27, 'blocked backlog L*p = 27')
n = 0
while any(d != 0 for d in D):
    i = max(range(3), key=lambda j: (D[j], -j))
    D = [d + x - (j == i) for j, (d, x) in enumerate(zip(D, p))]; n += 1
    ck(n < 1000, 'recovery terminates')
print('recovery after', n, 'assignments')
ck(n == 42, 'recovery in 42')
print('VERIFY COBUILDER 2026-12-09 D: %d checks PASS' % ok)
