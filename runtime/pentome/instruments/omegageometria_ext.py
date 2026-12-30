"""ΩGEOMETRIA v0.4 extension (CB-926): the cyclic turnpike. Standard library only.

ΩGEOMETRIA v0.3 (omegageometria.py) reconstructs point sets on a line from their distances. On a cycle Z/n the
question is which sets share a cyclic difference multiset (they are homometric): the overlap function of a set
determines exactly this multiset. Proposed in CB-924 (SRH_CROSSWALK.md); the first result is that the native
navigation set S = {0, 5, 8, 12, 18} in Z/24 is the only 5-set with its overlap profile, up to rotation and
reflection (ChatGPT's independent count, b43615da: 48 sets, two rotation classes, S and its mirror image).
"""
from itertools import combinations
from collections import Counter


def cyclic_differences(P, n):
    """The multiset of differences a - b mod n over ordered pairs of distinct elements of P."""
    return Counter((a - b) % n for a in P for b in P if a != b)


def overlap_profile(P, n):
    """overlap(t) = |P & (P + t)| for t = 0..n-1 (CB-746). It determines the cyclic difference multiset and conversely."""
    s = set(P)
    return [len(s & {(x + t) % n for x in s}) for t in range(n)]


def canonical(P, n, reflect=True):
    """The least rotation (and, if reflect, reflection) of P, as a sorted tuple."""
    forms = []
    for sgn in ((1, -1) if reflect else (1,)):
        Q = [(sgn * x) % n for x in P]
        forms += [tuple(sorted((x + r) % n for x in Q)) for r in range(n)]
    return min(forms)


def cyclic_turnpike(P, n):
    """All sets of |P| points of Z/n with the same cyclic difference multiset as P: their number, their classes up to
    rotation, and their classes up to rotation and reflection. Exhaustive (C(n, |P|) sets)."""
    target = cyclic_differences(P, n)
    same = [Q for Q in combinations(range(n), len(P)) if cyclic_differences(Q, n) == target]
    return {"sets": len(same),
            "classes_up_to_rotation": sorted({canonical(Q, n, reflect=False) for Q in same}),
            "classes_up_to_rotation_and_reflection": sorted({canonical(Q, n) for Q in same})}
