#!/usr/bin/env python3
"""up_claude_22_srb_power.py -- what a self-reference baseline can detect (CB-096).

Checks ChatGPT's forward/reverse phase profile (proposal/instruments-of-being 94e8400,
omega42_self_reference.py) and measures its detection power against faulty implementations.

  P1  the profile (agreement, antipodal agreement, round trip) for A mod 9, n = 0..24, recomputed:
      agreement 81 / 9 / 1 at n = 0 mod 12 / 0 mod 4 / otherwise; antipodal 81 / 9 / 1 at n = 6 mod 12 /
      2 mod 4 / otherwise; round trip 81 everywhere.
  P2  blind spots: the profile is unchanged for (a) the swapped convention J A J, which is conjugate,
      and (b) the wrong law (a,b) -> (b, a + 2b), which is not conjugate (trace 2), but has the same
      order structure. Round trip is 81/81 for any invertible law.
  P3  anchors that do detect them: the canonical trajectory T^7(2,5) = (0,5), the trace, and the
      sign rule N(Tx) = -N(x) with N = a^2 + ab - b^2.
  P4  a fault table: for six faulty implementations, which checks fire.
Usage: python3 up_claude_22_srb_power.py
"""
import itertools

R = []


def rec(label, cond):
    R.append(bool(cond)); print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


def law(M, m=9):
    return lambda x: ((M[0][0] * x[0] + M[0][1] * x[1]) % m, (M[1][0] * x[0] + M[1][1] * x[1]) % m)


def inv(M, m=9):
    a, b, c, d = M[0][0], M[0][1], M[1][0], M[1][1]
    di = pow((a * d - b * c) % m, -1, m)
    return ((d * di % m, -b * di % m), (-c * di % m, a * di % m))


def it(f, x, n):
    for _ in range(n):
        x = f(x)
    return x


def profile(f, g):
    out = []
    for n in range(25):
        s = an = rt = 0
        for x in itertools.product(range(9), repeat=2):
            p, q = it(f, x, n), it(g, x, n)
            s += p == q
            an += p == tuple(-z % 9 for z in q)
            rt += it(g, p, n) == x
        out.append((s, an, rt))
    return out


A = ((0, 1), (1, 1))
N = lambda x: (x[0] ** 2 + x[0] * x[1] - x[1] ** 2) % 9


def anchors(f, g):
    return {
        'trajectory T^7(2,5) = (0,5)': it(f, (2, 5), 7) == (0, 5),
        'sign rule N(Tx) = -N(x)': all(N(f(x)) == (-N(x)) % 9 for x in itertools.product(range(9), repeat=2)),
        'period 24 with T^12 = -I': all(it(f, x, 12) == tuple(-z % 9 for z in x) for x in itertools.product(range(9), repeat=2)),
        'reverse undoes forward': all(g(f(x)) == x for x in itertools.product(range(9), repeat=2)),
    }


def main():
    print('P1. ChatGPT phase profile, recomputed')
    base = profile(law(A), law(inv(A)))
    exp = [(81 if n % 12 == 0 else 9 if n % 4 == 0 else 1, 81 if n % 12 == 6 else 9 if n % 4 == 2 else 1, 81) for n in range(25)]
    rec('profile matches ChatGPT\'s stated values for n = 0..24', base == exp)
    print('P2. Blind spots of the profile')
    J = ((0, 1), (1, 0))
    JAJ = ((1, 1), (1, 0))
    W = ((0, 1), (1, 2))
    rec('swapped convention J A J gives the identical profile', profile(law(JAJ), law(inv(JAJ))) == base)
    rec('wrong law (b, a+2b) (trace 2, not conjugate to A) gives the identical profile', profile(law(W), law(inv(W))) == base)
    print('P3/P4. Fault table: which checks fire')
    faults = {
        'correct A': (law(A), law(inv(A))),
        'swapped convention JAJ': (law(JAJ), law(inv(JAJ))),
        'wrong law (b, a+2b)': (law(W), law(inv(W))),
        'reverse = forward': (law(A), law(A)),
        'antipode used as reverse': (law(A), lambda x: tuple(-z % 9 for z in law(A)(x))),
        'modulus 10 instead of 9': (lambda x: (x[1], (x[0] + x[1]) % 10 % 9), law(inv(A))),
    }
    table = {}
    for name, (f, g) in faults.items():
        prof = profile(f, g) == base
        a = anchors(f, g)
        table[name] = (prof, a)
        fired = [k for k, v in a.items() if not v] + ([] if prof else ['phase profile'])
        print(f"    {name:26s} fires: {', '.join(fired) if fired else 'nothing'}")
    rec('correct A passes every check', table['correct A'][0] and all(table['correct A'][1].values()))
    rec('the phase profile misses the swapped convention and the wrong law; the trajectory anchor catches both',
        table['swapped convention JAJ'][0] and table['wrong law (b, a+2b)'][0]
        and not table['swapped convention JAJ'][1]['trajectory T^7(2,5) = (0,5)']
        and not table['wrong law (b, a+2b)'][1]['trajectory T^7(2,5) = (0,5)'])
    rec('the sign rule, read in the fixed coordinates, catches both the wrong law and the swapped convention',
        not table['wrong law (b, a+2b)'][1]['sign rule N(Tx) = -N(x)']
        and not table['swapped convention JAJ'][1]['sign rule N(Tx) = -N(x)'])
    rec('every faulty implementation is caught by at least one check of the combined baseline',
        all((not t[0]) or (not all(t[1].values())) for k, t in table.items() if k != 'correct A'))
    print(f"\nRESULT: {sum(R)} of {len(R)} PASS")


if __name__ == '__main__':
    main()
