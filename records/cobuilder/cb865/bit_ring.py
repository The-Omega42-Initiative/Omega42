#!/usr/bin/env python3
"""CB-865: ChatGPT's reversible one-bit control (ΩAGENCY IV D3) with a finite, reused supply of bits: a ring of E bits, all blank at the
start; each step XORs the eligibility E(x) into the front bit, applies the quartic step if the bit is 1 and the native step if 0, then rotates
the ring. Two nodes at m = 3, all 80 starts with a primitive node.
D1 the whole map is a bijection, so every orbit returns to its start: activation is undone within one period for every start that begins
   inactive (n = 2: 8 + 8 starts with exactly one primitive node).
D2 recorded: the longest time a start stays fully activated before its first deactivation, and the return times, for E = 1, 2, 3, 4, 6."""
import itertools, sys
from math import gcd
bad = []
def check(t, ok, v=''):
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', t, v)); (bad.append(t) if not ok else None)
m = 3
prim = lambda x: x[0] % 3 != 0 or x[1] % 3 != 0
def elig(X, Y):
    px, py = prim(X), prim(Y)
    if px == py: return 0
    return int((X if px else Y)[1] % 3 != 0)
def G(X, Y, bit):
    if bit:
        h = (X[1] - Y[1]) ** 4; return (X[1], (X[0] + X[1] + h) % m), (Y[1], (Y[0] + Y[1] - h) % m)
    return (X[1], (X[0] + X[1]) % m), (Y[1], (Y[0] + Y[1]) % m)
def step(s):
    X, Y, bits = s; b = bits[0] ^ elig(X, Y); X2, Y2 = G(X, Y, b); return (X2, Y2, bits[1:] + (b,))
W = list(itertools.product(range(3), repeat=2))
res = {}; okbij = True
for E in (1, 2, 3, 4, 6):
    space = [(X, Y, bits) for X in W for Y in W for bits in itertools.product((0, 1), repeat=E)]
    okbij &= len({step(s) for s in space}) == len(space)
    longest = 0; undone = True; periods = []
    for X in W:
        for Y in W:
            if prim(X) == prim(Y): continue
            s0 = (X, Y, (0,) * E); s = s0; t = 0; active_run = 0; was_active = False; deact = False
            while True:
                s = step(s); t += 1
                act = prim(s[0]) and prim(s[1])
                if act: active_run += 1; was_active = True
                elif was_active: deact = True; longest = max(longest, active_run); active_run = 0
                if s == s0: break
            undone &= deact or not was_active
            periods.append(t)
    res[E] = (longest, max(periods))
    print('   E = %d: longest fully active stretch before deactivation %d steps; longest return time %d' % (E, longest, max(periods)))
check('D1 the bit-ring map is a bijection, and every start with one primitive node that activates is later deactivated (E = 1, 2, 3, 4, 6)', okbij and undone)
check('D2 recorded: activation durations and return times by ring size', True, res)
print('ALL PASS' if not bad else 'FAILED %s' % bad); sys.exit(1 if bad else 0)
