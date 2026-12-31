"""r166_r170_replay.py -- CB-930. Python 3, standard library.

R170: independent replay of ChatGPT's native Adinkra II projection compatibility (2026-12-30_native_adinkra_part_ii.md):
  phase origins chosen so that each orbit's origin reduces to a phase-0 state of the lower depth when that reduction is
  nonzero; four signed XOR generators d = (1,3,5,7), s = (4,7,2,0) on phases; Clifford checks and projection checks
  at m = 3, 9, 27, 81, 243. ChatGPT's counts: Clifford 80, 800, 7280, 65600, 590480; projection 0, 288, 2880, 26208, 236160.
R166: the centralizer of E in the automorphism group of the complex Tits cubic. An automorphism commuting with E
  preserves each character line (all 27 characters have multiplicity one), so it is diagonal: v_chi -> mu_chi v_chi.
  It preserves the cubic iff mu_a mu_b mu_c = 1 on every nonzero polarized coefficient, and it fixes the unit (mu_0 = 1).
  The group of such mu is computed exactly from the Smith form of the exponent equations; Parts X to XII use C(E) = E,
  which predicts a group of order 27 (the characters of E evaluated at its elements).
"""
import sys
from collections import Counter
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/cb926')
par = lambda x: bin(x).count("1") & 1
d4, s4 = [1, 3, 5, 7], [4, 7, 2, 0]

def depth(m, prev):
    phase, orbit, states = {}, {}, []
    for a in range(m):
        for b in range(m):
            if (a, b) == (0, 0) or (a, b) in phase: continue
            x, y = a, b
            if prev:
                pm = prev["m"]
                if (x % pm, y % pm) != (0, 0):
                    while prev["phase"][(x % pm, y % pm)] != 0: x, y = y, (x + y) % m
            o = len(states); seq = []; sx, sy = x, y
            while True:
                phase[(x, y)] = len(seq); orbit[(x, y)] = o; seq.append((x, y)); x, y = y, (x + y) % m
                if (x, y) == (sx, sy): break
            assert len(seq) % 8 == 0
            states.append(seq)
    def q(st, i):
        o, p = orbit[st], phase[st]
        return states[o][p ^ d4[i]], (-1 if par(p & s4[i]) else 1)
    return {"m": m, "phase": phase, "q": q, "orbits": len(states)}

prev, res = None, []
for m in (3, 9, 27, 81, 243):
    D = depth(m, prev); cl = pr = 0
    for st in D["phase"]:
        for i in range(4):
            u, a = D["q"](st, i); v, b = D["q"](u, i)
            assert v == st and a * b == 1; cl += 1
            for j in range(i):
                w, c = D["q"](st, j); t1, e1 = D["q"](w, i); t2, f2 = D["q"](u, j)
                assert t1 == t2 and c * e1 == -a * f2; cl += 1
            if prev:
                pm = prev["m"]; low = (st[0] % pm, st[1] % pm)
                if low != (0, 0):
                    vv, bb = prev["q"](low, i)
                    assert (u[0] % pm, u[1] % pm) == vv and a == bb; pr += 1
    res.append((m, cl, pr, D["orbits"])); prev = D
print("R170 (m, Clifford checks, projection checks, orbits):", res)

import exceptional_phase_replay as E
sys.path.insert(0, __file__.rsplit('/', 4)[0] + '/runtime/pentome/instruments')
import omegacompletion_ext as X
# exponent equations: one row per nonzero coefficient triple (a <= b <= c), columns chi = 1..26 (mu_0 = 1 fixed)
rows = []
for (a, b, c) in E.T:
    r = [0] * 27
    for i in (a, b, c): r[i] += 1
    rows.append(r[1:])
inv = X.smith_invariants(rows)
order = 1
for x in inv: order *= x
print("R166: equations", len(rows), "| rank", len(inv), "of 26 unknowns | invariant factors not 1:", [x for x in inv if x != 1], "| order of the diagonal stabilizer:", order if len(inv) == 26 else "infinite (rank deficient)")
