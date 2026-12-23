#!/usr/bin/env python3
"""CB-781: sparsity of orbit-local representations of native invariants on (Z/27)^2 (Originator, 23 December 2026).

EXTENDS CB-148 (atlas: orbit, phase, norm), CB-754 (N^2 is an orbit invariant; N changes sign each step) and CB-778
(orbit-routed local models). Along each of the 14 orbits of T(a, b) = (b, a + b) on (Z/27)^2 a function becomes a
sequence g(t), t = 0..L-1. Three bases are compared by the number of nonzero coefficients:
  NEWTON     g(t) = sum C(t, i) c_i,  c_i = D^i g(0) mod 27          (the basis of CB-777, CB-778)
  CHARACTER  the discrete Fourier transform of g along the cyclic orbit, values taken as centred residues -13..13
  NATIVE     g(t) = l(A^t x0) for a linear form l: two parameters per orbit, when g is linear in the state
Functions: N = a^2 + ab - b^2, the invariant N^2, the coordinate a, and a random control. Standard library only.
Run: python3 claude_cb781_orbit_sparsity.py"""
import sys, cmath, random
res = []
def check(name, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ((' :: ' + str(d)) if d else ''))
n = 27
def T(p): return (p[1], (p[0] + p[1]) % n)
orbits, seen = [], set()
for p in [(a, b) for a in range(n) for b in range(n)]:
    if p in seen: continue
    o = [p]; q = T(p)
    while q != p: o.append(q); q = T(q)
    seen.update(o); orbits.append(o)
def newton_nnz(g):
    t = list(g)
    for s in range(1, len(t)):
        for i in range(len(t) - 1, s - 1, -1): t[i] = (t[i] - t[i - 1]) % n
    return sum(1 for c in t if c)
def centred(v): v %= n; return v - n if v > n // 2 else v
def char_nnz(g):
    L = len(g); z = [centred(v) for v in g]
    return sum(1 for k in range(L) if abs(sum(z[t] * cmath.exp(-2j * cmath.pi * k * t / L) for t in range(L))) > 1e-6)
N = lambda p: (p[0] * p[0] + p[0] * p[1] - p[1] * p[1]) % n
rnd = random.Random(781); R = {p: rnd.randrange(n) for o in orbits for p in o}
F = {'N': N, 'N^2': lambda p: N(p) ** 2 % n, 'a': lambda p: p[0], 'random': lambda p: R[p]}
table = {}
for name, f in F.items():
    nn = [newton_nnz([f(p) for p in o]) for o in orbits]; cc = [char_nnz([f(p) for p in o]) for o in orbits]
    table[name] = (sum(nn), sum(cc))
L = sum(len(o) for o in orbits)
print('   coefficients over the 14 orbits (729 values in all): NEWTON nonzero, CHARACTER nonzero')
for k, v in table.items(): print('   %-7s %4d %4d' % (k, v[0], v[1]))
check('N^2 (an orbit invariant, CB-754) is one coefficient per orbit in both bases: 14 and 14 (or fewer where N^2 = 0)',
      table['N^2'][0] <= 14 and table['N^2'][1] <= 14)
check('N changes sign each step (CB-754): in the character basis it is one coefficient per orbit of even length with N != 0, '
      'in the Newton basis it is dense', table['N'][1] <= 14 and table['N'][0] > 5 * table['N'][1], table['N'])
check('the coordinate a is dense in both the Newton and the character basis', table['a'][0] > 300 and table['a'][1] > 300, table['a'])
def apply_A(x, t):
    for _ in range(t): x = T(x)
    return x
native2 = all(o[t][0] == apply_A(o[0], t)[0] for o in orbits for t in range(len(o)))
check('in the NATIVE basis the coordinate a is two parameters per orbit (the start state x0, with l = first coordinate): 28 numbers for all 729 values',
      native2 and len(orbits) * 2 == 28)
check('control: a random function is dense in both bases', table['random'][0] > 600 and table['random'][1] > 600, table['random'])
def AmI(x): return ((x[1] - x[0]) % n, (x[0] + x[1] - x[1]) % n)     # (A - I)(a, b) = (b - a, a)
vec_ok = True; zero_coord = 0
for o in orbits:
    if o[0] == (0, 0): continue
    v = o[0]
    for i in range(len(o)):
        vec_ok &= v != (0, 0); zero_coord += v[0] == 0; v = AmI(v)
check('CORRECTED WORDING: the vector D^i x0 = (A - I)^i x0 is never zero ((A - I) has determinant -1, a unit mod 27), but its first coordinate is zero '
      '%d times in the 728 nonzero-orbit steps: the Newton coefficients of a are 702 nonzero of 729, dense yet not all nonzero' % zero_coord,
      vec_ok and zero_coord > 0)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
