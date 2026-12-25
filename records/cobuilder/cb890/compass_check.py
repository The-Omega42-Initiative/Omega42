"""CB-890: recompute the mathematical content of ChatGPT's ΩCOMPASS proposal (82df7c9b) and test its viability.
K1 (D) completion: 2, 5, 7, 3, ?, 4, 5 mod 9 has the unique completion 1, forward (7 + 3) and backward (4 - 3);
   the displayed candidate 6 fails 3 of the 5 recurrence constraints.
K2 (D) fault signature: changing interior entry j by e changes the residuals r_t = x_(t+2) - x_(t+1) - x_t at
   t = j-2, j-1, j by (e, -e, -e); the example gives residuals (0, 3, 6, 6, 0, 0, 0). Every single error at any
   position and size is located and corrected by its syndrome (n = 9, exhaustive): it is syndrome decoding of a
   linear code.
K3 (D, X) that code: Fibonacci words of length n mod 9 form a free Z/9-module of rank 2 (81 words); its minimum Hamming
   distance d(n) is about 3n/4 (the multiples of 3 vanish every fourth step) and its rate is 2/n; compare the existing OmegaSL block code (a, b, a + b, a + 2b), n = 4,
   rate 1/2, distance 3.
K4 (D) no faithful five-cycle: the only maps M from a 5-cycle into W_1 with M F = A M are constant zero (all 9^5
   maps); at every depth the image orbit length divides gcd(5, 8 3^(k-1)) = 1.
K5 (X) most finite systems map trivially: for a random permutation F of n states, the states whose cycle length is
   not divisible by 8 must map to 0 under any M with M F = A M; their fraction is about 7/8 (n = 2000, 200 samples).
K6 (D) the exact maps from one 8-cycle into W_k are the choices of M(x0) in Fix(A^8): 9 at every depth, the states
   divisible by 3^(k-1) (v_3 of A^8 - I is exactly 1). So a target 8-cycle can only land on the coarsest shell, and a
   target with c independent 8-cycles has 9^c exact maps: the residual depends on which one is chosen.
K7 (D) hidden digits cannot steer shallow ones: for the pair force relative world, reduction mod 9 commutes with the
   map mod 27 (all 729 states); deep digits never change the shallow future (ChatGPT's dark-matter obstruction).
K8 (D) the linear completion criterion over Z/9: x = x0 + ker H is right, but ker H = 0 is not detected by the rank
   over a field: H = (3) has a nonzero kernel {0, 3, 6} mod 9 and Hx = 1 has no solution, so the Smith normal form
   is required, as ChatGPT states.
"""
import itertools, random
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
m = 9
def resid(x): return [(x[t + 2] - x[t + 1] - x[t]) % m for t in range(len(x) - 2)]
seq = [2, 5, 7, 3, None, 4, 5]
sols = [c for c in range(m) if all(r == 0 for r in resid([c if v is None else v for v in seq]))]
bad6 = sum(1 for r in resid([6 if v is None else v for v in seq]) if r != 0)
check('K1 unique completion 1; candidate 6 violates 3 of 5 constraints', sols == [1] and (7 + 3) % m == 1 and (4 - 3) % m == 1 and bad6 == 3, 'completions %s' % sols)
orig = [2, 5, 7, 3, 1, 4, 5, 0, 5]; dist = list(orig); dist[3] = (dist[3] + 3) % m
ok = all(r == 0 for r in resid(orig)) and resid(dist) == [0, 3, 6, 6, 0, 0, 0]
n = 9; syn = {}
base = orig
for j in range(n):
    for e in range(1, m):
        y = list(base); y[j] = (y[j] + e) % m; s = tuple(resid(y))
        syn.setdefault(s, []).append((j, e))
ok &= all(len(v) == 1 for v in syn.values()) and len(syn) == n * (m - 1)
check('K2 signature (e, -e, -e); example residuals (0, 3, 6, 6, 0, 0, 0); all 72 single errors have distinct syndromes', ok)
table = []
for n in (4, 6, 9, 12, 16, 24):
    words = []
    for a, b in itertools.product(range(m), repeat=2):
        w = [a, b]
        while len(w) < n: w.append((w[-1] + w[-2]) % m)
        words.append(tuple(w[:n]))
    d = min(sum(1 for v in w if v) for w in words if any(w))
    table.append((n, len(set(words)), d))
osl = [(a, b, (a + b) % m, (a + 2 * b) % m) for a, b in itertools.product(range(m), repeat=2)]
d_osl = min(sum(1 for v in w if v) for w in osl if any(w))
check('K3 Fibonacci code mod 9: 81 words, minimum distance d(n) as listed; OmegaSL block code n = 4 has d = 3', all(t[1] == 81 for t in table) and d_osl == 3,
      'n, words, d: %s; rate 2/n' % table)
def Amod(x, mm): return (x[1], (x[0] + x[1]) % mm)
W1 = list(itertools.product(range(3), repeat=2)); ok = True; good = 0
for M in itertools.product(W1, repeat=5):
    if all(M[(i + 1) % 5] == Amod(M[i], 3) for i in range(5)):
        good += 1; ok &= all(v == (0, 0) for v in M)
check('K4 maps from a 5-cycle into W_1 commuting with A: only the zero map (9^5 maps tested)', ok and good == 1)
R = random.Random(890); fr = []
for _ in range(200):
    n = 2000; p = list(range(n)); R.shuffle(p); seen = [False] * n; forced = 0
    for i in range(n):
        if seen[i]: continue
        L = 0; j = i
        while not seen[j]: seen[j] = True; j = p[j]; L += 1
        if L % 8: forced += L
    fr.append(forced / n)
avg = sum(fr) / len(fr)
check('K5 random permutations: fraction of states forced to the zero orbit', abs(avg - 7 / 8) < 0.03, 'mean %.3f (7/8 = 0.875)' % avg)
cnt = []
for k in (1, 2, 3):
    mm = 3 ** k; c = 0
    for x in itertools.product(range(mm), repeat=2):
        y = x
        for _ in range(8): y = Amod(y, mm)
        c += y == x
    cnt.append(c)
check('K6 exact equivariant maps from one 8-cycle into W_k: |Fix(A^8)| = 9 at every depth', cnt == [9, 9, 9], str(cnt))
ok = True
def Fpair(x, mm): return (x[1], (x[0] + x[1] + 2 * pow(x[1], 4, mm)) % mm)
for x in itertools.product(range(27), repeat=2):
    ok &= tuple(v % 9 for v in Fpair(x, 27)) == Fpair(tuple(v % 9 for v in x), 9)
check('K7 reduction mod 9 commutes with the pair-force map mod 27 (all 729 states)', ok)
ker = [x for x in range(9) if (3 * x) % 9 == 0]; solv = [x for x in range(9) if (3 * x) % 9 == 1]
check('K8 over Z/9: H = (3) has kernel {0, 3, 6} and Hx = 1 has no solution (Smith form needed)', ker == [0, 3, 6] and solv == [])
print('ALL PASS' if all(res) else 'SOME FAIL')
