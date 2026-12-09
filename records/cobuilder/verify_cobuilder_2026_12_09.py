"""Independent Python re-derivation (Claude) of CB-253 (native tally code) and CB-254 (OmegaCHI).
Exact integer and Fraction arithmetic; no shared code with ChatGPT's JavaScript instruments."""
from fractions import Fraction as F
from itertools import product
ok = 0
def ck(c, m):
    global ok
    if not c: raise SystemExit('FAIL ' + m)
    ok += 1
# CB-253: code(a,b)=(a,b,a+b,a+2b) mod 9
code = lambda a, b: (a, b, (a+b) % 9, (a+2*b) % 9)
W = [code(a, b) for a in range(9) for b in range(9)]
S = set(W); ck(len(S) == 81, '81 codewords')
d = lambda x, y: sum(u != v for u, v in zip(x, y))
ck(min(d(x, y) for i, x in enumerate(W) for y in W[i+1:]) == 3, 'minimum distance 3')
singles = doubles = 0
for c in W:
    for i in range(4):
        for e in range(1, 9):
            w = list(c); w[i] = (w[i]+e) % 9
            ck([x for x in W if d(x, w) <= 1] == [c], 'unique single repair'); singles += 1
            for j in range(i+1, 4):
                for f in range(1, 9):
                    v = list(w); v[j] = (v[j]+f) % 9
                    ck(tuple(v) not in S, 'double detected'); doubles += 1
ck((singles, doubles) == (2592, 31104), 'CB-253 counts')
def enc(a, b, c): return a+b+c, code(a % 9, b % 9), code(a//9, b//9)
def dec(t, w0, w1): a, b = w0[0]+9*w1[0], w0[1]+9*w1[1]; return a, b, t-a-b
T = [(a, b, 27-a-b) for a in range(28) for b in range(28-a)]
ck(len(T) == 406 and all(dec(*enc(*t)) == t for t in T), '406 exact tally round trips')
# cyclic symmetric profile: (9,9,9) is invariant under every permutation, so no neutral deterministic pick
ck(len({(9, 9, 9)[p] for p in range(3)}) == 1, 'symmetric profile')
# CB-254: concentration K=(m*sum p^2-1)/(m-1), m=3, N=27
K = lambda t: (3*sum(F(x, 27)**2 for x in t)-1)/2
ck(len({tuple(sorted(t)) for t in T}) == 75, '75 permutation classes')
ck([K(t) for t in [(9, 9, 9), (12, 9, 6), (18, 9, 0), (27, 0, 0)]] == [0, F(1, 27), F(1, 3), 1], 'K reference values')
ck(all(0 <= K(t) <= 1 for t in T), 'K in [0,1]')
for t in T:
    for lam in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
        r = [(1-lam)*F(x, 27)+lam/3 for x in t]
        ck(sum(r) == 1 and (3*sum(x*x for x in r)-1)/2 == (1-lam)**2*K(t), 'K_alloc=(1-lam)^2 K_vote')
# CB-233: S = cyclic shift of order 3; on mean-zero vectors (S - S^-1)^2 = -3I exactly, so J=(S-S^-1)/sqrt3 has J^2=-I
sh = lambda v: v[-1:] + v[:-1]
for v in product(range(-3, 4), repeat=3):
    if sum(v) == 0:
        u = [a - b for a, b in zip(sh(list(v)), sh(sh(list(v))))]
        w = [a - b for a, b in zip(sh(u), sh(sh(u)))]
        ck(w == [-3*x for x in v], 'J^2=-I on the mean-zero sector')
# CB-230: n equal-weight directions at angles 2*pi*j/n have vanishing harmonic sums exactly for 0<h<n,
# so equal-weight angular moments are isotropic through degree n-1 and first anisotropic at degree n
import cmath
for n in (4, 6, 10, 12):
    first = min(h for h in range(1, 40) if abs(sum(cmath.exp(2j*cmath.pi*h*j/n) for j in range(n))) > 1e-9)
    ck(first == n, 'first anisotropy at %d' % n)
print('VERIFY COBUILDER 2026-12-09: %d checks PASS' % ok)
