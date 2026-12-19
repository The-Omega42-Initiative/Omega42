#!/usr/bin/env python3
"""claude_cb745_orientation_prototype.py -- a prototype of the GEOMETRIC ORIENTATION companion reading (CB-744, CB-745).

PROPOSED, not a Core instrument. Given a domain, it takes the anchor and arms from scripts/canonical_reference.py, never
alters them, and prints, for the anchor and each arm, where it stands in each of Omega42's geometries:
  phase     the position's parity: even phases are reached from the anchor's phase class by Penrose substitution
            (P = J T^2 J, two native steps); odd phases only by the native single step
  rotation  the order of the arm's offset in Z/24 (Antipode 2, 4D 3, Yin 4, Yang 24)
  proj      the projective class: the anchor and its Antipode share one (x ~ -x)
  N-sign    + or - for the sign of N = a^2+ab-b^2 at the position, relative to the anchor's
  mod 3     whether the position stays distinct from the anchor when the world is reduced mod 3

  python3 claude_cb745_orientation_prototype.py "What is time?"
Run from the repository root (it imports scripts/canonical_reference.py). Standard library only.
"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), 'scripts'))
import canonical_reference as cr

def cyc(m):
    T = lambda x: (x[1], (x[0] + x[1]) % m)
    c = [(2 % m, 5 % m)]
    while True:
        y = T(c[-1])
        if y == c[0]: return c
        c.append(y)
C9, C3 = cyc(9), cyc(3)
N = lambda x: (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % 9
proj = lambda x: min(x, ((-x[0]) % 9, (-x[1]) % 9))

def orientation(domain):
    r = cr.navigate(domain); p = r['anchor']
    yang, yin, fourd, anti = cr.derive_arms(p)
    rows = [('ANCHOR', p, 0), ('YANG', yang, 5), ('YIN', yin, 18), ('4D', fourd, 8), ('ANTIPODE', anti, 12)]
    out = ['======= GEOMETRIC ORIENTATION (PROPOSED, CB-744) -- none alters the anchor or the arms =======',
           'DOMAIN VERBATIM: %s' % domain, 'ANCHOR: P%d (%s); arms from canonical_reference.py' % (p, cr.POSITION_NAMES[p])]
    a_cls = proj(C9[p])
    for name, q, off in rows:
        x = C9[q]
        order = 24 // __import__('math').gcd(off, 24) if off else 1
        phase = 'even (Penrose-reachable)' if off % 2 == 0 else 'odd (native step only)'
        same_proj = 'shares the anchor\'s class' if proj(x) == a_cls and name != 'ANCHOR' else ('own class' if name != 'ANCHOR' else 'class of the anchor')
        nsign = 'same as anchor' if N(x) == N(C9[p]) else 'opposite'
        m3 = 'merges with the anchor' if name != 'ANCHOR' and C3[q % 8] == C3[p % 8] else ('distinct' if name != 'ANCHOR' else '-')
        out.append('%-8s P%-2d %-11s value %d | phase %-24s | rotation order %-2d | projective: %-25s | N-sign: %-14s | mod 3: %s'
                   % (name, q, cr.POSITION_NAMES[q], cr.ORBIT[q], phase if name != 'ANCHOR' else 'reference', order, same_proj, nsign if name != 'ANCHOR' else 'reference', m3))
    out.append('READING OF THE TABLE: only the native cycle keeps all five positions apart; Penrose sees the even arms, the projective view merges the Antipode with the anchor, the norm sees Yang\'s parity, and mod 3 merges 4D with the anchor.')
    out.append('======= END GEOMETRIC ORIENTATION =======')
    return '\n'.join(out)

if __name__ == '__main__':
    print(orientation(sys.argv[1] if len(sys.argv) > 1 else 'What is time?'))
