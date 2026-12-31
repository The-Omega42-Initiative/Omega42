"""ΩCOMPLETION v0.3 extensions (CB-926): linear frames and experiment planning. Standard library only.

Extends omegacompletion.py (v0.2, CB-893); nothing there is replaced. It was proposed in CB-924 (SRH_CROSSWALK.md) and
CB-925 (R163), and approved by the Originator on 30 December 2026 (directive item 6). It works with ΩNECESSITY
(ChatGPT, 27 December: model necessity, optimal inquiry) and ChatGPT's Geometrical Intelligence V, VI and VIII, whose
designs it reproduces.

linear frame   hypotheses are coefficient vectors c in (Z/m)^n; an observation is a linear form w . c. The fibre of a
               set of observations is the kernel of its matrix; its size comes from the Smith normal form, without
               enumerating the hypotheses.
experiment plan  for a declared model (a basis of functions) and declared candidate observation points: the minimum
               information needed, the smallest designs that identify the model with t errors corrected, and the
               wrong-acceptance risk against declared alternative models.

Every function answers only under its declared model. It says nothing about models that were not declared: that is
the lesson of the SRH bounded decoder (CB-924) and of Geometrical Intelligence VIII.
"""
import math
from itertools import combinations, product
from math import gcd


def smith_invariants(A):
    """Invariant factors of an integer matrix (list of rows), by row and column reduction. Exact."""
    A = [list(r) for r in A]
    m, n = len(A), (len(A[0]) if A else 0)
    d, t = [], 0
    while t < min(m, n):
        nz = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n) if A[i][j]]
        if not nz:
            break
        _, i, j = min(nz)
        A[t], A[i] = A[i], A[t]
        for r in A:
            r[t], r[j] = r[j], r[t]
        while True:
            for i in range(t + 1, m):
                q = A[i][t] // A[t][t]
                if q:
                    A[i] = [a - q * b for a, b in zip(A[i], A[t])]
            for j in range(t + 1, n):
                q = A[t][j] // A[t][t]
                if q:
                    for r in A:
                        r[j] -= q * r[t]
            rest = [(abs(A[i][t]), i, 'r') for i in range(t + 1, m) if A[i][t]] + \
                   [(abs(A[t][j]), j, 'c') for j in range(t + 1, n) if A[t][j]]
            if not rest:
                bad = [(i, j) for i in range(t + 1, m) for j in range(t + 1, n) if A[i][j] % A[t][t]]
                if not bad:
                    break
                A[t] = [a + b for a, b in zip(A[t], A[bad[0][0]])]
                continue
            _, k, kind = min(rest)
            if kind == 'r':
                A[t], A[k] = A[k], A[t]
            else:
                for r in A:
                    r[t], r[k] = r[k], r[t]
        d.append(abs(A[t][t]))
        t += 1
    return d


def linear_fibre_size(W, m):
    """Number of hypotheses c in (Z/m)^n with W c = 0 mod m: the fibre of every attainable observation outcome."""
    n = len(W[0])
    d = smith_invariants(W)
    size = m ** (n - len(d))
    for x in d:
        size *= gcd(x, m)
    return size


def linear_frame_resolution(W, m):
    """Information resolution of a linear frame, in units of log base p of m^n (trits when m is a power of 3):
    resolved, unresolved and complete (whether the observations identify every hypothesis)."""
    n = len(W[0])
    fib = linear_fibre_size(W, m)
    total = m ** n
    return {"hypotheses": total, "fibre": fib, "complete": fib == 1,
            "resolved_trits": math.log(total / fib, 3), "unresolved_trits": math.log(fib, 3)}


def design_matrix(basis, points, m):
    """Rows: one observation per point; columns: the basis functions evaluated there, mod m."""
    return [[f(x) % m for f in basis] for x in points]


def design_distance(basis, points, m):
    """Minimum Hamming distance between the observation vectors of two different hypotheses (exhaustive over the
    nonzero coefficient differences). A design corrects t errors when the distance is at least 2t + 1."""
    best = len(points)
    for c in product(range(m), repeat=len(basis)):
        if any(c):
            w = sum(1 for x in points if sum(ci * f(x) for ci, f in zip(c, basis)) % m)
            best = min(best, w)
            if best == 0:
                break
    return best


def plan(basis, candidates, m, errors=0, max_size=None):
    """The smallest designs that identify the declared model and correct `errors` arbitrary errors.
    Returns the minimum size, the optimal designs, and the information needed (the number of coefficients)."""
    if type(errors) is not int or errors < 0:
        raise ValueError("errors must be a nonnegative integer")
    if max_size is not None and (type(max_size) is not int or max_size < 0):
        raise ValueError("max_size must be a nonnegative integer or None")
    need = 2 * errors + 1
    for size in range(len(basis), (len(candidates) if max_size is None else min(max_size, len(candidates))) + 1):
        best = [S for S in combinations(candidates, size) if design_distance(basis, S, m) >= need]
        if best:
            return {"model_coefficients": len(basis), "errors_corrected": errors, "minimum_observations": size,
                    "optimal_designs": best}
    return {"model_coefficients": len(basis), "errors_corrected": errors, "minimum_observations": None, "optimal_designs": []}


def wrong_acceptance(basis, design, m, alternative, radius=1):
    """Risk of a wrong model: for every declared law and every alternative perturbation s * alternative(x), count the
    received words (clean and with up to `radius` errors, any radius >= 0) that a bounded-distance decoder for the
    declared model accepts. Returns accepted, rejected, and accepted clean words. Exhaustive over (Z/m)^len(basis) and
    s in 1..m-1. (0.5.6: the full Hamming ball of the given radius; 0.5.5 and earlier treated every radius >= 1 as 1.)"""
    if type(radius) is not int or radius < 0:
        raise ValueError("radius must be a nonnegative integer")
    table = set()
    def words(y):
        out = [y]
        for r in range(1, min(radius, len(y)) + 1):
            for pos in combinations(range(len(y)), r):
                for shifts in product(range(1, m), repeat=r):
                    w = list(y)
                    for i, t in zip(pos, shifts):
                        w[i] = (w[i] + t) % m
                    out.append(tuple(w))
        return out
    for c in product(range(m), repeat=len(basis)):
        y = tuple(sum(ci * f(x) for ci, f in zip(c, basis)) % m for x in design)
        table.update(words(y))
    acc = rej = clean = 0
    for s in range(1, m):
        for c in product(range(m), repeat=len(basis)):
            y = tuple((sum(ci * f(x) for ci, f in zip(c, basis)) + s * alternative(x)) % m for x in design)
            for j, w in enumerate(words(y)):
                if w in table:
                    acc += 1
                    clean += (j == 0)
                else:
                    rej += 1
    return {"accepted": acc, "rejected": rej, "accepted_clean": clean, "rate": acc / (acc + rej)}
