#!/usr/bin/env python3
"""claude_cb744_geometry_arms.py -- how each of Omega42's geometries sees the anchor and the four arms (CB-744).

The canonical cycle is the orbit of the seed (2,5) under T(a,b) = (b, a+b) mod 9: positions 0..23, x_{i+1} = T x_i.
Classic Navigation reads an anchor p and the arms p+5 (Yang), p+18 (Yin), p+8 (4D), p+12 (Antipode), mod 24.
Each geometry below acts on the same 81-state world. The script computes, exhaustively over all 24 anchors, which arms
that geometry can reach from the anchor and which arms it identifies with each other or with the anchor.

  Penrose     the two-type population substitution P(t,s) = (2t+s, t+s) (CB-485), with J the coordinate swap
  projective  x ~ -x, the projective quotient (CB-634)
  norm        N(a,b) = a^2 + ab - b^2 (sign) and N^2 (value)
  doubling    the scalar 2 of M328

Standard library only. Exit code = number of failures.
"""
import itertools
FAIL = 0
def check(label, ok):
    global FAIL
    print(('OK   ' if ok else 'FAIL ') + label)
    FAIL += 0 if ok else 1
m = 9
T = lambda x: (x[1], (x[0] + x[1]) % m)
J = lambda x: (x[1], x[0])
P = lambda x: ((2 * x[0] + x[1]) % m, (x[0] + x[1]) % m)
neg = lambda x: ((-x[0]) % m, (-x[1]) % m)
N = lambda x: (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % m
cyc = [(2, 5)]
for _ in range(23):
    cyc.append(T(cyc[-1]))
pos = {x: i for i, x in enumerate(cyc)}
ARMS = {'Yang': 5, 'Yin': 18, '4D': 8, 'Antipode': 12}
S = list(itertools.product(range(m), repeat=2))

# Penrose = the square of the native law, seen through the swap
check('Penrose: P = J T^2 J on all 81 states (the established bridge, CB-029)', all(P(x) == J(T(T(J(x)))) for x in S))
Pk = lambda x, k: x if k == 0 else Pk(P(x), k - 1)
check('Penrose: P has order 12 mod 9 and P^6 = -I (T19.2)', all(Pk(x, 12) == x and Pk(x, 6) == neg(x) for x in S) and any(Pk(x, k) != x for x in S for k in (4, 6)))
check('Penrose: on the swapped cycle, one substitution advances every position by exactly 2',
      all(J(P(J(cyc[i]))) == cyc[(i + 2) % 24] for i in range(24)))
reach = {off for k in range(12) for off in [(2 * k) % 24]}
print('     offsets reachable from any anchor by Penrose substitution (forward or back):', sorted(reach))
check('Penrose (candidate finding): from every anchor, substitution reaches Yin (9 steps), 4D (4) and Antipode (6), never Yang (+5)',
      all((ARMS[a] in reach) == (a != 'Yang') for a in ARMS) and ARMS['Yin'] == (2 * 9) % 24 and ARMS['4D'] == 2 * 4 and ARMS['Antipode'] == 2 * 6)

# Projective quotient
check('projective: the Antipode is the negative of the anchor, x_{p+12} = -x_p, for all 24 anchors', all(cyc[(p + 12) % 24] == neg(cyc[p]) for p in range(24)))
proj = lambda x: min(x, neg(x))
classes = [{ 'anchor': proj(cyc[p]), **{a: proj(cyc[(p + o) % 24]) for a, o in ARMS.items()} } for p in range(24)]
check('projective (candidate finding): the Antipode merges with the anchor; Yin (+18) merges with the position +6; Yang and 4D stay distinct',
      all(c['Antipode'] == c['anchor'] for c in classes) and all(proj(cyc[(p + 18) % 24]) == proj(cyc[(p + 6) % 24]) for p in range(24))
      and all(len({c['anchor'], c['Yang'], c['4D'], c['Yin']}) == 4 for c in classes))

# Norm geometry
check('norm: N changes sign at every step, so N(x_{p+k}) = (-1)^k N(x_p)', all(N(cyc[(p + k) % 24]) == ((-1) ** k * N(cyc[p])) % m for p in range(24) for k in range(24)))
check('norm (candidate finding): the sign of N separates Yang (odd offset) from the anchor, Yin, 4D and Antipode (even); N^2 is one value on the whole cycle',
      all(N(cyc[(p + 5) % 24]) == (-N(cyc[p])) % m and all(N(cyc[(p + o) % 24]) == N(cyc[p]) for o in (18, 8, 12)) for p in range(24))
      and len({N(x) ** 2 % m for x in cyc}) == 1)

# Doubling (M328)
dbl = lambda x: ((2 * x[0]) % m, (2 * x[1]) % m)
check('doubling: 2 times a cycle state leaves the canonical cycle for every position (2 is not a power of T on it)',
      all(dbl(x) not in pos for x in cyc))

# Summary: how much of the arm structure each geometry keeps (distinct classes among anchor + 4 arms)
def kept(f):
    return min(len({f(cyc[(p + o) % 24]) for o in (0, 5, 18, 8, 12)}) for p in range(24))
native = kept(lambda x: x)
projk = kept(proj)
normsign = kept(N)
pen_orbit = kept(lambda x: min(Pk(J(x), k) for k in range(12)))
print('     distinct classes among anchor + four arms: native %d, projective %d, Penrose orbit %d, norm %d' % (native, projk, pen_orbit, normsign))
check('summary: only the native cycle keeps all five positions distinct', native == 5 and max(projk, pen_orbit, normsign) < 5)
print('failures:', FAIL)
raise SystemExit(FAIL)
