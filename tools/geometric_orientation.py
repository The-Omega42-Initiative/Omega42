#!/usr/bin/env python3
"""geometric_orientation.py -- M385 Geometric Orientation (Core M385; CB-744 to CB-746).

A companion reading, printed in the COMPANION READINGS block before the seal. It takes the anchor and the four arms from
scripts/canonical_reference.py and never alters them. For the anchor and each arm it gives, on the canonical cycle (the
orbit of the seed (2,5) under T(a,b) = (b, a+b) mod 9):
  phase        even offsets are reached from the anchor by the Penrose substitution P = J T^2 J (two native steps);
               Yang's odd offset only by the native step T
  rotation     the order of the arm's offset in Z/24: Antipode 2, 4D 3, Yin 4, Yang 24
  projective   the class of the state under x ~ -x; the Antipode shares the anchor's, since x_{p+12} = -x_p
  N-sign       the sign of N = a^2 + ab - b^2 relative to the anchor; N changes sign at every step
  mod 3        whether the position merges with the anchor when the world is reduced mod 3 (4D does)
Only the native cycle keeps the anchor and the four arms apart; each geometry is a coarser view of it.

    python3 tools/geometric_orientation.py "DOMAIN"
    python3 tools/geometric_orientation.py --selftest
Standard library only. The values are CDT-A; reading them is FRAME-INTERPRETIVE (Core M385).
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
import canonical_reference as cr

OFFSETS = (('ANCHOR', 0), ('YANG', 5), ('YIN', 18), ('4D', 8), ('ANTIPODE', 12))

def cycle(m):
    T = lambda x: (x[1], (x[0] + x[1]) % m)
    c = [(2 % m, 5 % m)]
    while True:
        y = T(c[-1])
        if y == c[0]:
            return c
        c.append(y)

C9, C3 = cycle(9), cycle(3)
N = lambda x: (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % 9
NEG = lambda x: ((-x[0]) % 9, (-x[1]) % 9)
PROJ = lambda x: min(x, NEG(x))

def rows(anchor):
    """The orientation of the anchor and the four arms, for an anchor position 0..23."""
    arms = (anchor,) + tuple(cr.derive_arms(anchor))
    out = []
    for (name, off), q in zip(OFFSETS, arms):
        x = C9[q]
        out.append(dict(name=name, position=q, offset=off, phase='reference' if off == 0 else ('even' if off % 2 == 0 else 'odd'),
                        rotation=24 // math.gcd(off, 24) if off else 1,
                        projective_with_anchor=PROJ(x) == PROJ(C9[anchor]),
                        n_sign_with_anchor=N(x) == N(C9[anchor]),
                        mod3_with_anchor=C3[q % 8] == C3[anchor % 8]))
    return out

def block(domain):
    r = cr.navigate(domain)
    p = r['anchor']
    lines = ['======= M385 GEOMETRIC ORIENTATION -- a companion reading; none alters the anchor or the arms =======',
             'ANCHOR: P%d (%s), from canonical_reference.py' % (p, cr.POSITION_NAMES[p])]
    for w in rows(p):
        if w['name'] == 'ANCHOR':
            continue
        lines.append('%-8s P%-2d %-12s | phase %-4s (%s) | rotation order %-2d | projective: %-22s | N-sign: %-8s | mod 3: %s'
                     % (w['name'], w['position'], cr.POSITION_NAMES[w['position']], w['phase'],
                        'Penrose-reachable' if w['phase'] == 'even' else 'native step only', w['rotation'],
                        "shares the anchor's class" if w['projective_with_anchor'] else 'own class',
                        'same' if w['n_sign_with_anchor'] else 'opposite',
                        'merges with the anchor' if w['mod3_with_anchor'] else 'distinct'))
    lines.append('STATUS: values CDT-A; reading FRAME-INTERPRETIVE (M385). Only the native cycle keeps the anchor and the four arms apart.')
    lines.append('======= END M385 GEOMETRIC ORIENTATION =======')
    return '\n'.join(lines)

def selftest():
    ok = True
    T = lambda x: (x[1], (x[0] + x[1]) % 9)
    J = lambda x: (x[1], x[0])
    P = lambda x: ((2 * x[0] + x[1]) % 9, (x[0] + x[1]) % 9)
    ok &= [x[0] or 9 for x in C9] == cr.ORBIT                                     # the cycle is the canonical orbit
    ok &= all(J(P(J(C9[i]))) == C9[(i + 2) % 24] for i in range(24))            # Penrose = two native steps
    for p in range(24):
        w = {r['name']: r for r in rows(p)}
        ok &= w['YANG']['phase'] == 'odd' and all(w[k]['phase'] == 'even' for k in ('YIN', '4D', 'ANTIPODE'))
        ok &= (w['ANTIPODE']['rotation'], w['4D']['rotation'], w['YIN']['rotation'], w['YANG']['rotation']) == (2, 3, 4, 24)
        ok &= w['ANTIPODE']['projective_with_anchor'] and not any(w[k]['projective_with_anchor'] for k in ('YANG', 'YIN', '4D'))
        ok &= not w['YANG']['n_sign_with_anchor'] or N(C9[p]) == 0
        ok &= all(w[k]['n_sign_with_anchor'] for k in ('YIN', '4D', 'ANTIPODE'))
        ok &= w['4D']['mod3_with_anchor'] and not any(w[k]['mod3_with_anchor'] for k in ('YANG', 'YIN', 'ANTIPODE'))
        ok &= len({C9[r['position']] for r in w.values()}) == 5
    print('M385 GEOMETRIC ORIENTATION SELFTEST: %s' % ('PASS' if ok else 'FAIL'))
    return ok

if __name__ == '__main__':
    if sys.argv[1:2] == ['--selftest']:
        sys.exit(0 if selftest() else 1)
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    print(block(sys.argv[1]))
