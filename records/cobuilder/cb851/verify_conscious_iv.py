#!/usr/bin/env python3
"""CB-851: recompute ChatGPT ΩCONSCIOUS IV (1ab2f6d2), P0108 v1.22 §10.9. Causal-access score J = I(Y_t ; X_(t+1) | X_t) = H(h(b, d) | b)
with b, d independent uniform on Z/3^k. J1 values at m = 3, 9, 27 (and m = 81 as a prediction test). J2 closed forms: unit
J/log2 3 = k - (1 - 3^-k)/2, weak the same with k - 1. J3 the identity J = H(h | b) against the direct conditional mutual information
on the full uniform joint state (m = 3, 9). J4 the reverse score I(X_t ; Y_(t+1) | Y_t) equals J for the symmetric setup."""
import math, sys, itertools
from collections import Counter
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
def H(c): n = sum(c.values()); return -sum(v / n * math.log2(v / n) for v in c.values())
hs = {'none': lambda b, d, m: 0, 'weak': lambda b, d, m: 3 * b * d % m, 'unit': lambda b, d, m: b * d % m, 'pair': lambda b, d, m: (b - d) ** 4 % m}
def J(kind, m): return sum(H(Counter(hs[kind](b, d, m) for d in range(m))) for b in range(m)) / m
R = {(k, m): J(k, m) for k in hs for m in (3, 9, 27, 81)}
for k in hs: print('   %-4s J (bits) m = 3, 9, 27, 81: %s' % (k, ', '.join('%.9f' % R[(k, m)] for m in (3, 9, 27, 81))))
want = {'none': (0, 0, 0), 'weak': (0, 1.056641667, 2.465497223), 'unit': (1.056641667, 2.465497223, 3.991757409), 'pair': (0.918295834, 1.974937501, 3.031579168)}
check('J1 ChatGPT values at m = 3, 9, 27', all(abs(R[(k, m)] - w) < 1e-8 for k, ws in want.items() for m, w in zip((3, 9, 27), ws)))
L3 = math.log2(3); f = lambda k: k - (1 - 3 ** -k) / 2
check('J2 closed forms hold at k = 1 to 4: unit k - (1 - 3^-k)/2 trits, weak the same with k - 1',
      all(abs(R[('unit', 3 ** k)] / L3 - f(k)) < 1e-9 and abs(R[('weak', 3 ** k)] / L3 - f(k - 1)) < 1e-9 for k in range(1, 5)))
def T(x, kind, m):
    a, b, c, d = x; h1 = h2 = {'weak': 3 * b * d, 'unit': b * d}.get(kind, 0)
    if kind == 'pair': h1 = (b - d) ** 4; h2 = -h1
    return (b, (a + b + h1) % m, d, (c + d + h2) % m)
def cmi(kind, m, rev=False):
    S = list(itertools.product(range(m), repeat=4)); N = len(S)
    if not rev: rows = [(x[:2], x[2:], T(x, kind, m)[:2]) for x in S]
    else: rows = [(x[2:], x[:2], T(x, kind, m)[2:]) for x in S]
    C = lambda f: H(Counter(f(r) for r in rows))
    return C(lambda r: (r[0], r[1])) + C(lambda r: (r[0], r[2])) - C(lambda r: r[0]) - C(lambda r: r) 
ok3 = all(abs(cmi(k, m) - R[(k, m)]) < 1e-9 for k in hs for m in (3, 9))
check('J3 J equals the conditional mutual information I(Y_t ; X_(t+1) | X_t) on the full uniform joint state (m = 3, 9)', ok3)
check('J4 the reverse score equals J (m = 3, 9)', all(abs(cmi(k, m, True) - R[(k, m)]) < 1e-9 for k in hs for m in (3, 9)))
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
