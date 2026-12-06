#!/usr/bin/env python3
"""OmegaQI: the inquiry calculus as executable operations (PROPOSED, CB-115; not canonical).

Staged by Claude on 5 December 2026 at the Originator's (ESC) approval of the
CB-110 to CB-121 recommendations. Standard library only; exact rationals for
probabilities; entropies in bits as floats rounded only for display.

A readout Q is any function from the state space to hashable responses.
The dynamics is T(a, b) = (b, a + b) mod m unless another step is given.

    QI.READ        read(Q, x)                       -> response
    QI.FIBRE       fibre(Q, x, W)                   -> states giving the same response
    QI.HISTORY     history(Q, x, n, step)           -> the n responses along the orbit
                   history_profile(Q, W, step)      -> class counts per length, stabilization depth, final count
    QI.REFINE      refines(P1, P2)                  -> True if partition P1 refines P2
    QI.OBSERVABLE  observable(Q, W, step, target)   -> True if the stabilized history separates the target classes
    QI.GAIN        gain(Q, W, prior)                -> expected information gain I(X; Q(X)) in bits

Run with --selftest.
"""
from collections import defaultdict
from fractions import Fraction
from math import log2
import sys


def fib_step(m):
    return lambda x: (x[1] % m, (x[0] + x[1]) % m)


def space(m):
    return [(a, b) for a in range(m) for b in range(m)]


# QI.READ
def read(Q, x):
    return Q(x)


# QI.FIBRE
def fibre(Q, x, W):
    r = Q(x)
    return [y for y in W if Q(y) == r]


# QI.HISTORY
def history(Q, x, n, step):
    out = []
    for _ in range(n):
        out.append(Q(x))
        x = step(x)
    return tuple(out)


def partition(Q, W, n, step):
    classes = defaultdict(list)
    for x in W:
        classes[history(Q, x, n, step)].append(x)
    return [frozenset(c) for c in classes.values()]


def history_profile(Q, W, step, cap=None):
    """Class counts for n = 1, 2, ... until the partition stops refining.

    Returns (counts, depth, final): depth is the last n that refined, and
    final the class count there. Once one more sample fails to refine, no
    later sample can refine either: x ~(n+2) y iff Q(x) = Q(y) and
    Tx ~(n+1) Ty, so P(n+1) = P(n) gives P(n+2) = P(n+1). This holds for
    any step map, so the loop stops at the first non-refining sample.
    """
    cap = cap or len(W) + 1
    counts = [len(partition(Q, W, 1, step))]
    for n in range(2, cap + 1):
        c = len(partition(Q, W, n, step))
        if c == counts[-1]:
            return counts, n - 1, counts[-1]
        counts.append(c)
    return counts, cap, counts[-1]


# QI.REFINE
def refines(P1, P2):
    """True when every class of P1 lies inside a class of P2."""
    return all(any(c <= d for d in P2) for c in P1)


# QI.OBSERVABLE
def observable(Q, W, step, target=None):
    """Does the stabilized history separate the target partition (default: every state)?"""
    _, depth, _ = history_profile(Q, W, step)
    P = partition(Q, W, depth, step)
    if target is None:
        return all(len(c) == 1 for c in P)
    return refines(P, target)


# QI.GAIN
def entropy(probs):
    return -sum(float(p) * log2(p) for p in probs if p)


def gain(Q, W, prior=None):
    """Expected information gain I(X; Q(X)) = H(Q(X)) for a deterministic readout."""
    prior = prior or {x: Fraction(1, len(W)) for x in W}
    mass = defaultdict(Fraction)
    for x in W:
        mass[Q(x)] += prior[x]
    return entropy(mass.values())


def selftest():
    ok = []
    m, W, T = 9, space(9), fib_step(9)
    first = lambda x: x[0]
    ok.append(("read", read(first, (2, 5)) == 2))
    ok.append(("fibre", len(fibre(first, (2, 5), W)) == 9))
    ok.append(("history", history(first, (2, 5), 4, T) == (2, 5, 7, 3)))
    ok.append(("profile first coordinate", history_profile(first, W, T) == ([9, 81], 2, 81)))
    ok.append(("profile constant", history_profile(lambda x: 0, W, T) == ([1], 1, 1)))
    ok.append(("observable first coordinate", observable(first, W, T)))
    ok.append(("not observable constant", not observable(lambda x: 0, W, T)))
    P1, P2 = partition(first, W, 2, T), partition(first, W, 1, T)
    ok.append(("refine", refines(P1, P2) and not refines(P2, P1)))
    ok.append(("gain first coordinate = log2 9", abs(gain(first, W) - log2(9)) < 1e-12))
    ok.append(("gain constant = 0", gain(lambda x: 0, W) == 0))
    skew = {x: Fraction(1, 2) if x == (0, 0) else Fraction(1, 160) for x in W}
    ok.append(("gain under skewed prior below log2 9", 0 < gain(first, W, skew) < log2(9)))
    for name, good in ok:
        print(("PASS " if good else "FAIL ") + name)
    print(f"{sum(g for _, g in ok)}/{len(ok)} PASS")
    return all(g for _, g in ok)


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(0 if selftest() else 1)
    print(__doc__)
