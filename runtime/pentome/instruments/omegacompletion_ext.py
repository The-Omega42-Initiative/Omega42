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


def _limit(name, value):
    if value is not None and (type(value) is not int or value < 0):
        raise ValueError("%s must be a nonnegative integer or None" % name)


def search_cost(basis, m, n_points, radius=None, candidates=None, max_size=None):
    """What a search will visit, before it runs (0.5.7; ChatGPT, R186). With radius: the Hamming ball size
    sum_{r<=radius} C(n,r)(m-1)^r and the words wrong_acceptance visits, m^(b+1) times the ball (b = len(basis)).
    With candidates: the designs plan may test, sum over sizes b..max_size of C(candidates, size), each against m^b
    coefficient vectors. One mode at a time: until 0.5.8 a call with both returned the visits of the second only (ChatGPT, CB-951)."""
    if (radius is None) == (candidates is None):
        raise ValueError("give radius (a check of received words) or candidates (a choice of designs), one of the two")
    b = len(basis)
    out = {"hypotheses": m ** b}
    if radius is not None:
        ball = sum(math.comb(n_points, r) * (m - 1) ** r for r in range(0, min(radius, n_points) + 1))
        out.update(ball_size=ball, visits=m ** (b + 1) * ball)
    if candidates is not None:
        top = candidates if max_size is None else min(max_size, candidates)
        designs = sum(math.comb(candidates, k) for k in range(b, top + 1))
        out.update(designs=designs, visits=designs * m ** b)
    return out


def plan(basis, candidates, m, errors=0, max_size=None, max_visits=None):
    """The smallest designs that identify the declared model and correct `errors` arbitrary errors.
    Returns the minimum size, the optimal designs, and the information needed (the number of coefficients).
    max_visits (0.5.7): refuse, with the estimate, a search that may test more than this many design-hypothesis pairs."""
    if type(errors) is not int or errors < 0:
        raise ValueError("errors must be a nonnegative integer")
    _limit("max_size", max_size)
    _limit("max_visits", max_visits)
    cost = search_cost(basis, m, len(candidates), candidates=len(candidates), max_size=max_size)
    if max_visits is not None and cost["visits"] > max_visits:
        raise ValueError("search may visit %d design-hypothesis pairs, above max_visits %d" % (cost["visits"], max_visits))
    need = 2 * errors + 1
    for size in range(len(basis), (len(candidates) if max_size is None else min(max_size, len(candidates))) + 1):
        best = [S for S in combinations(candidates, size) if design_distance(basis, S, m) >= need]
        if best:
            return {"model_coefficients": len(basis), "errors_corrected": errors, "minimum_observations": size,
                    "optimal_designs": best}
    return {"model_coefficients": len(basis), "errors_corrected": errors, "minimum_observations": None, "optimal_designs": []}


def wrong_acceptance(basis, design, m, alternative, radius=1, max_visits=None):
    """Risk of a wrong model: for every declared law and every alternative perturbation s * alternative(x), count the
    received words (clean and with up to `radius` errors, any radius >= 0) that a bounded-distance decoder for the
    declared model accepts. Returns accepted, rejected, and accepted clean words. Exhaustive over (Z/m)^len(basis) and
    s in 1..m-1. (0.5.6: the full Hamming ball of the given radius; 0.5.5 and earlier treated every radius >= 1 as 1.)"""
    if type(radius) is not int or radius < 0:
        raise ValueError("radius must be a nonnegative integer")
    _limit("max_visits", max_visits)
    cost = search_cost(basis, m, len(design), radius=radius)
    if max_visits is not None and cost["visits"] > max_visits:
        raise ValueError("search visits %d words (ball size %d), above max_visits %d" % (cost["visits"], cost["ball_size"], max_visits))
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


def fibonacci_value(t):
    """F_t for t >= 0 (F_0 = 0, F_1 = 1)."""
    a, b = 0, 1
    for _ in range(t):
        a, b = b, a + b
    return a


def _check_int(name, v, lo=None, hi=None):
    if type(v) is not int or (lo is not None and v < lo) or (hi is not None and v > hi):
        raise ValueError("%s must be an integer%s" % (name, "" if lo is None else " in %s..%s" % (lo, "" if hi is None else hi)))


def fibonacci_pair(t1, t2, k, j=None, readings=None):
    """Two first-coordinate readings of T^t(a, b), T(a, b) = (b, a + b) mod m = 3^k, at times t1 < t2 (0.5.7; ChatGPT,
    9bb57b9f item 4, from the linear frames here and ΩCOMPLETION VII). T is invertible, so shift t1 to 0: the first reading
    fixes a and the second fixes F_d b mod m, d = t2 - t1. With g = gcd(F_d, m), consistent readings leave exactly g states
    and any other pair of readings none; the reduction mod 3^j is determined exactly when 3^j divides m / g.
    With readings = (v1, v2), the observed values (0.5.7; ChatGPT, 70c447ae): the pair is first checked for consistency,
    v2 - F_(d-1) v1 divisible by g, and an inconsistent pair reports 0 survivors.
    Noiseless first-coordinate pairs only; use linear_frame_resolution for other designs."""
    _check_int("t1", t1, 0); _check_int("t2", t2, 0); _check_int("k", k, 1)
    if not t1 < t2:
        raise ValueError("need t1 < t2")
    if j is not None:
        _check_int("j", j, 0, k)
    m = 3 ** k
    d = t2 - t1
    g = gcd(fibonacci_value(d), m)
    out = {"modulus": m, "lag": d, "survivors": g, "complete": g == 1}
    if readings is not None:
        if type(readings) not in (list, tuple) or len(readings) != 2:
            raise ValueError("readings must be two residues (v1, v2)")
        v1, v2 = readings
        _check_int("v1", v1, 0, m - 1); _check_int("v2", v2, 0, m - 1)
        out["consistent"] = (v2 - fibonacci_value(d - 1) * v1) % g == 0
        if not out["consistent"]:
            out["survivors"], out["complete"] = 0, False
    if j is not None:
        out["determines_mod_3^j"] = out["survivors"] > 0 and (m // g) % 3 ** j == 0
    return out


def next_reading(t0, candidates, k, j):
    """The first candidate time after t0 whose reading, with the reading at t0, determines the state mod 3^j.
    Returns {"time": t, ...} or {"time": None} when no candidate does. A property already fixed by the reading at t0
    alone (j = 0) needs no further reading: {"time": "none needed"}."""
    _check_int("t0", t0, 0); _check_int("k", k, 1); _check_int("j", j, 0, k)   # 0.5.7: validate before any early answer (ChatGPT, 70c447ae)
    if type(candidates) not in (list, tuple, set, frozenset):
        raise ValueError("candidates must be a collection of times")
    for c in candidates:
        _check_int("candidate time", c, 0)
    if j == 0:
        return {"time": "none needed", "reason": "the requested reduction is fixed without another reading"}
    for t in sorted(c for c in candidates if c > t0):
        r = fibonacci_pair(t0, t, k, j)
        if r["determines_mod_3^j"]:
            return dict(r, time=t)
    return {"time": None, "reason": "no candidate reading determines the state mod 3^%d" % j}



def observation_profile(times, k=2):
    """P0118/119. Exact pooled and common record sizes for a nonempty schedule.
    A central sender sees the pooled tuple. A missing direction gives an
    optimal public symbol R_s mod alphabet. None means no claim for that case.
    """
    _check_int("k", k, 1)
    if type(times) not in (list, tuple) or not times:
        raise ValueError("supply a nonempty list or tuple of times")
    for t in times:
        _check_int("time", t, 0)
    m = 3 ** k
    d = m
    t0 = min(times)
    for t in times:
        d = gcd(d, fibonacci_value(t - t0))
        if d == 1:
            break
    missing = next((s for s in range(4) if all((s-t) % 4 for t in times)), None)
    return dict(modulus=m, pooled=m*m//d, common=d, survivors=d,
                pooled_lower_bound=m//d, supplemental_time=missing if d < m else None,
                pooled_alphabet=m//d if missing is not None else None)


# P0119 finite covers. Entries are state IDs 9*a+b, first match wins.
_FIVE = [[6,16,65,35,36,58,21],[7,17,19,69,48,74,59],[8,43,49,23,28,78,54],[7,9,64,33,53,76,38],[0,10,68,29,39,61,24],[1,11,22,63,51,77,62],[2,37,52,26,31,72,57],[1,12,67,27,47,79,41],[3,13,71,32,42,55,18],[4,14,25,66,45,80,56],[5,40,46,20,34,75,60],[4,15,70,30,50,73,44]]
_EIGHT = [[0,68,35,20,46],[1,16,36,47,76],[2,13,71,72,23],[3,32,38,73,53],[4,10,25,56,45],[5,60,66,25,31],[6,17,52,58,37],[7,27,42,48,77],[8,28,43,54,74],[9,24,44,55,70],[12,64,33,18,62],[14,34,69,40,75],[18,39,29,50,79],[19,65,30,80,59],[26,28,49,38,78],[41,21,15,67,61],[51,11,57,22,63]]

def broadcast_plan(count):
    """Optimal central full-state messages for consecutive times 0..count-1 mod 9.
    decoder[t][private, message] returns (a,b). See broadcast.py for lower bounds.
    """
    _check_int("count", count, 1, 12)
    states = range(81)
    if count <= 3:
        labels = [(i//9 + 2*(i%9)) % 9 for i in states]
    elif count <= 8:
        cover = _FIVE if count <= 5 else _EIGHT
        labels = [next(j for j, group in enumerate(cover) if i in group) for i in states]
    elif count < 12:
        labels = [3*((i//9-i%9) % 9)+(i%9)//3 for i in states]
    else:
        labels = list(states)
    decoder = [{} for _ in range(count)]
    for i, label in enumerate(labels):
        a, b = initial = divmod(i, 9)
        for table in decoder:
            if (a, label) in table:
                raise ValueError("ambiguous certificate")
            table[a, label] = initial
            a, b = b, (a+b) % 9
    return dict(alphabet=len(set(labels)), labels=labels, decoder=decoder)


def generator_audit():
    """Match kernels at ticks 1..3 over Z/9 in fixed state coordinates."""
    from itertools import product
    counts = [0]*4
    survivors = []
    for a, b, c, d in product(range(9), repeat=4):
        if (a*d-b*c) % 3 == 0:
            continue
        counts[0] += 1
        x, y = 1, 0
        for t, (r, s) in enumerate(((0, 1), (1, 1), (1, 2)), 1):
            x, y = (x*a+y*c) % 9, (x*b+y*d) % 9
            if (x*s-y*r) % 9:
                break
            counts[t] += 1
        else:
            survivors.append((a, b, c, d))
    signed = [M for M in survivors if (M[0]*M[3]-M[1]*M[2]) % 9 == 8]
    return dict(counts=counts, projective=survivors, determinant_minus_one=signed,
                calibrated=[M for M in survivors if M[1] == 1])


def fourth_observer(m):
    """Odd moduli >=3. Exact test for losing the m-label optimum at observer 4.
    When 3 divides m a message class holds at most m-2 states: neither m nor m-1 states can satisfy the
    square-sum identity (y-x)^2 + (y+x)^2 = 2x^2 + 2y^2. So at least ceil(m^2/(m-2)) labels are needed
    (m+3 for m >= 9); attained for 3 and 9 (CB-953) and for every modulus in _TRANSLATION_SEEDS (15 to 57).
    """
    _check_int("modulus", m, 3)
    if m % 2 == 0:
        raise ValueError("requires an odd modulus")
    obstruction = (m*(m-1)*(2*m-1)//3) % m  # twice the sum of squares
    largest = m-2 if obstruction else m
    lower = -(-m*m//largest)
    return dict(three=m, four_lower_bound=lower, largest_class_at_most=largest,
                four_exact=lower if not obstruction or m in (3, 9) or m in _TRANSLATION_SEEDS else None, twice_sum_mod=obstruction,
                fourth_supplement=None if obstruction else (1, 3))


def same_or_different(u, k=2):
    """Among the laws uA, which have equal observation partitions at every time, one comparison finds A:
    from state (0,1) the readings at times 1 and 2 are u and u^2, equal only when u = 1. It needs a name
    kept for one tick, and no calibrated value of one (CB-953)."""
    _check_int("k", k, 1)
    _check_int("u", u, 1)
    m = 3 ** k
    if u % 3 == 0:
        raise ValueError("u must be a unit")
    return (u - u*u) % m == 0


# Ordered by intercept i from 2 through m-1. 15, 21, 27: ChatGPT, translation proof of 2 January 2027. 33 to 57: Claude, CB-954,
# found among the lists that are symmetric about the line halfway between the two reserved ones.
_TRANSLATION_SEEDS = {
 15:(0,10,8,3,5,11,1,6,12,14,9,7,2),
 21:(0,7,4,1,15,19,16,6,8,9,10,12,2,20,3,17,14,11,18),
 27:(0,21,17,1,5,3,20,7,13,2,8,9,4,19,23,10,14,11,6,25,22,12,18,16,26),
 33:(18,10,22,1,26,17,29,2,6,25,3,20,28,14,24,0,9,19,5,13,30,8,27,31,4,16,7,32,11,23,15),
 39:(25,37,19,23,29,1,33,5,8,18,36,24,11,4,17,26,27,30,0,9,12,13,22,35,28,15,3,21,31,34,6,38,10,16,20,2,14),
 45:(42,12,14,37,20,27,22,1,28,13,5,35,7,36,30,24,41,16,19,43,11,0,34,2,26,29,4,21,15,9,38,10,40,32,17,44,23,18,25,8,31,33,3),
 51:(27,14,28,49,36,21,7,16,4,45,10,31,26,38,29,40,46,50,32,34,48,8,12,18,0,33,39,43,3,17,19,1,5,11,22,13,25,20,41,6,47,35,44,30,15,2,23,37,24),
 57:(19,48,49,25,4,35,27,15,37,50,28,39,17,5,10,26,51,55,36,34,3,13,46,41,24,12,43,0,14,45,33,16,11,44,54,23,21,2,6,31,47,52,40,18,29,7,20,42,30,22,53,32,8,9,38)
}


def fourth_label(m, a, b):
    """Optimal public label for the four successive first-coordinate readers.
    Explicit translation certificates only. Do not assume m+3 for other moduli.
    """
    _check_int("m", m, 1)
    if m not in _TRANSLATION_SEEDS:
        raise ValueError("translation certificate available for %s only" % sorted(_TRANSLATION_SEEDS))
    _check_int("a", a, 0, m-1)
    _check_int("b", b, 0, m-1)
    i = (a-b) % m
    if i >= 2:
        return (b-_TRANSLATION_SEEDS[m][i-2]) % m
    return m + (((2*b % m)//(m//3)-i) % 3)
