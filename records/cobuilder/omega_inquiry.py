#!/usr/bin/env python3
"""Omega inquiry: one contract for OmegaQI, OmegaIC, OmegaAT and OmegaAN (PROPOSED, CB-151; not canonical).

Written by Claude on 6 December 2026 at the Originator's (ESC) approval of the
contract proposed in records/cobuilder/2026-12-06_claude_calculi_review.md §3.
It builds on omega_qi.py (CB-133) and carries the results verified in
CB-139 and CB-143 to CB-147. Standard library only; probabilities are exact
rationals; entropies are bits (floats).

Formal results only: nothing here says anything about perception, attention or
consciousness in a person or a machine.

THE CONTRACT
Every call states its inputs explicitly:
    space    an InquirySpace: the states and the step map (default: T(a, b) = (b, a + b) mod 3^k)
    readout  a function from a state to a hashable response
    prior    a dict state -> Fraction (default: uniform)
    horizon  the number of readings considered (default: run to stabilization)
and the profile returns, together:
    counts            class counts for n = 1 .. depth
    depth             the last n that refined (later readings of the same channel never refine)
    final             the final class count
    fibre_profile     the sorted fibre sizes at the final depth
    H_Y               H(Y_n) for n = 1 .. depth
    H_residual        H(X | Y_n) for n = 1 .. depth
    linear            for a linear readout u a + v b on (Z/3^k)^2: r, 3^(k-r), 3^(2(k-r)), 3^(2r), 2 r log2 3

OPERATIONS
    QI.HISTORY   profile(space, readout, prior, horizon)       the contract above (absorbs IC.PROFILE and the depth report)
    IC.GAIN      gain(space, readout, prior, given)            H(Q(X) | given fibre): the expected gain of one more question
    IC.SPLIT     information_split(space, readout, n, prior)   H(Y_n), latent H(Y_depth) - H(Y_n), inaccessible H(X | Y_depth); sums to H(X)
    AT.SELECT    select(space, fibre, candidates, cost, mode)  rank candidate readouts on a fibre by gain, or gain per unit cost
    AN.PREDICT   predict(space, fibre)                         push a fibre forward one step (cardinality and entropy kept)
    AN.UPDATE    update(space, fibre, readout, response)       intersect with the states that give the response
    AN.HORIZON   horizon_count(k, n)                           with a0 known and b0 uniform mod 3^k: number of possible a_n

Each operation is exercised by --selftest, with negative controls (a constant
readout and an invariant readout) and the numbers verified on 5 and 6 December.
Input validation (priors, horizon, costs, mode, custom spaces, impossible fibres)
added on ChatGPT's source review of CB-151 (6 December 2026; CB-173).
"""
import os
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, log2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import omega_qi as qi  # noqa: E402

LINE = "formal result; it says nothing about perception or consciousness"


class InquirySpace:
    """The states and the step map. A custom space is checked on construction (ChatGPT's review of CB-151): the
    step must map the states into themselves (closure, else ValueError), and self.bijective records whether it
    permutes them, which predict() needs before it claims to keep cardinality. self.native is True only for the
    default law on the full space (Z/3^k)^2, the one case in which linear_depth() applies."""
    def __init__(self, k=2, step=None, states=None):
        if type(k) is not int or k < 1:
            raise ValueError("k must be a positive integer")
        self.k = k
        self.m = 3 ** k
        self.native = step is None and states is None
        self.states = list(states) if states is not None else qi.space(self.m)
        self.step = step or qi.fib_step(self.m)
        if not self.states:
            raise ValueError("empty state space")
        members = set(self.states)
        images = [self.step(x) for x in self.states]
        if any(y not in members for y in images):
            raise ValueError("step is not closed on the states")
        self.bijective = len(set(images)) == len(members)

    def uniform(self):
        return {x: Fraction(1, len(self.states)) for x in self.states}


def _prior(space, prior):
    """Default to uniform; otherwise require a probability distribution on the space: keys are states,
    masses are nonnegative and sum to 1 (exactly for Fractions, within 1e-12 for floats)."""
    if prior is None:
        return space.uniform()
    members = set(space.states)
    if any(x not in members for x in prior):
        raise ValueError("prior has mass outside the state space")
    if any(p < 0 for p in prior.values()):
        raise ValueError("negative prior mass")
    total = sum(prior.values())
    if not (total == 1 or abs(float(total) - 1) < 1e-12):
        raise ValueError("prior does not sum to 1")
    return {x: prior.get(x, 0) for x in space.states}


def _histories(space, readout, n, states):
    out = {}
    for x in states:
        out[x] = qi.history(readout, x, n, space.step)
    return out


def _entropy(masses):
    tot = sum(masses)
    if tot == 0:
        return 0.0
    return -sum(float(p / tot) * log2(p / tot) for p in masses if p)


def _H_split(space, readout, n, prior):
    groups = defaultdict(list)
    for x, h in _histories(space, readout, n, space.states).items():
        groups[h].append(prior[x])
    hy = _entropy([sum(g) for g in groups.values()])
    res = sum(float(sum(g)) * _entropy(g) for g in groups.values() if sum(g) > 0)   # zero-mass groups skipped
    return hy, res, sorted((len(g) for g in groups.values()), reverse=True)


def linear_depth(k, u, v):
    """CB-143: r = min(v3(u), v3(v), k) and the counts it fixes. Valid only for the native law on the full space
    (Z/3^k)^2 under the uniform prior; residual_bits is the uniform residual entropy."""
    m = 3 ** k

    def v3(n):
        if n % m == 0:
            return k
        r = 0
        while n % 3 ** (r + 1) == 0:
            r += 1
        return r
    r = min(v3(u), v3(v))
    return {"r": r, "first": 3 ** (k - r), "final": 3 ** (2 * (k - r)), "fibre": 3 ** (2 * r), "residual_bits": 2 * r * log2(3),
            "assumes": "native law, full space (Z/3^k)^2, uniform prior"}


# QI.HISTORY
def profile(space, readout, prior=None, horizon=None, linear=None):
    prior = _prior(space, prior)
    if horizon is not None and (type(horizon) is not int or horizon < 1):
        raise ValueError("horizon must be an integer >= 1")
    if linear is not None and not space.native:
        raise ValueError("the linear report applies only to the native law on the full space")
    counts, depth, final = qi.history_profile(readout, space.states, space.step)
    stabilized = depth          # the depth at which the partition stops refining
    truncated = horizon is not None and horizon < depth
    if horizon is not None:
        depth = min(depth, horizon)
        counts = counts[:depth]
        final = counts[-1]
    H_Y, H_res = [], []
    fibres = None
    for n in range(1, depth + 1):
        hy, res, fibres = _H_split(space, readout, n, prior)
        H_Y.append(hy)
        H_res.append(res)
    out = {"counts": counts, "depth": depth, "final": final, "fibre_profile": fibres,
           "H_Y": H_Y, "H_residual": H_res, "truncated": truncated, "stabilization_depth": stabilized,
           "statement": LINE}
    if linear is not None:
        out["linear"] = linear_depth(space.k, *linear)
    return out


# IC.GAIN
def gain(space, readout, prior=None, given=None):
    """Raises ValueError on an impossible fibre (no prior mass), rather than reporting 0 bits."""
    prior = _prior(space, prior)
    F = given if given is not None else space.states
    mass = Counter()
    for x in F:
        mass[readout(x)] += prior[x]
    if sum(mass.values()) == 0:
        raise ValueError("impossible fibre: no prior mass on the given states")
    return _entropy(list(mass.values()))


# IC.SPLIT
def information_split(space, readout, n, prior=None):
    prior = _prior(space, prior)
    if type(n) is not int or n < 1:
        raise ValueError("n must be an integer >= 1")
    _, depth, _ = qi.history_profile(readout, space.states, space.step)
    hy_n, _, _ = _H_split(space, readout, n, prior)
    hy_d, res_d, _ = _H_split(space, readout, max(depth, n), prior)
    HX = _entropy(list(prior.values()))
    return {"H_X": HX, "accessible_now": hy_n, "latent": hy_d - hy_n, "inaccessible": res_d}


# AT.SELECT
def select(space, fibre, candidates, prior=None, cost=None, mode="greedy"):
    """Rank candidates on a fibre. mode 'greedy' ranks by gain; 'per_cost' by gain / cost.
    A greedy choice is reported as greedy: it is not in general globally optimal (CIC-05, 26 November)."""
    if mode not in ("greedy", "per_cost"):
        raise ValueError("mode must be 'greedy' or 'per_cost'")
    if cost is not None and (set(cost) != set(candidates) or any(Fraction(c) <= 0 for c in cost.values())):
        raise ValueError("cost must give every candidate a positive cost")
    prior = _prior(space, prior)
    rows = []
    for name, q in candidates.items():
        g = gain(space, q, prior, fibre)
        c = Fraction(cost[name]) if cost else Fraction(1)
        rows.append((name, g, c, g / float(c)))
    key = (lambda r: (-r[1], r[0])) if mode == "greedy" else (lambda r: (-r[3], r[0]))
    rows.sort(key=key)
    return {"mode": mode, "ranking": [{"readout": n, "gain": g, "cost": c, "gain_per_cost": gpc} for n, g, c, gpc in rows],
            "note": "greedy, one step ahead; not a plan" if mode == "greedy" else "gain per unit cost, one step ahead; not a plan"}


# AN.PREDICT / AN.UPDATE / AN.HORIZON
def predict(space, fibre):
    """Push a fibre forward one step. Keeps cardinality only when space.bijective (always for the native law)."""
    return [space.step(x) for x in fibre]


def update(space, fibre, readout, response):
    return [x for x in fibre if readout(x) == response]


def predict_mass(space, mass):
    """Push a (possibly nonuniform) distribution {state: probability} one step through the law: the mass of every
    state moves to its image, and masses landing on one image add (so a non-bijective step is handled too).
    Added on ChatGPT's review of CB-151 (6 December 2026); predict() is kept for compatibility."""
    out = {}
    for x, p in mass.items():
        if p < 0:
            raise ValueError("negative mass")
        y = space.step(x)
        out[y] = out.get(y, 0) + p
    return out


def update_mass(space, mass, readout, response):
    """Condition {state: probability} on readout(x) == response and renormalize. An impossible response (no mass)
    raises ValueError rather than returning an empty or undefined posterior."""
    kept = {x: p for x, p in mass.items() if readout(x) == response and p > 0}
    total = sum(kept.values())
    if total == 0:
        raise ValueError("impossible response: no prior mass is consistent with it")
    return {x: p / total for x, p in kept.items()}


def horizon_count(k, n):
    m = 3 ** k
    f, g = 0, 1
    for _ in range(n):
        f, g = g, f + g
    return m // gcd(f, m)


def selftest():
    ok = []
    S = InquirySpace(2)
    a = lambda x: x[0]
    seven = lambda x: x[0] % 7
    N = lambda x: (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % 9
    const = lambda x: 0
    p = profile(S, a, linear=(1, 0))
    ok.append(("QI.HISTORY coordinate: counts [9, 81], depth 2, H_Y = [log2 9, log2 81], residual 0",
               p["counts"] == [9, 81] and p["depth"] == 2 and abs(p["H_Y"][1] - log2(81)) < 1e-12 and p["H_residual"][1] == 0))
    ok.append(("QI.HISTORY linear report for (1, 0) at k=2: r=0, first 9, final 81", p["linear"]["r"] == 0 and p["linear"]["final"] == 81))
    p7 = profile(S, seven)
    ok.append(("QI.HISTORY mod-7 readout: 7,49,73,77,80,81 (CB-139)", p7["counts"] == [7, 49, 73, 77, 80, 81]))
    pc, pn = profile(S, const), profile(S, N)
    ok.append(("negative control: constant readout gives 1 class, 0 bits", pc["counts"] == [1] and pc["H_Y"] == [0.0]))
    ok.append(("negative control: norm (Q o T = -Q) never refines; 7 classes; H below log2 7", pn["depth"] == 1 and pn["final"] == 7 and pn["H_Y"][0] < log2(7)))
    ok.append(("linear_depth matches CB-143 for (3, 6) at k=2: r=1, first 3, final 9, fibre 9",
               {k: v for k, v in linear_depth(2, 3, 6).items() if k != "assumes"} == {"r": 1, "first": 3, "final": 9, "fibre": 9, "residual_bits": 2 * log2(3)}
               and len(qi.partition(lambda x: (3 * x[0] + 6 * x[1]) % 9, S.states, 2, S.step)) == 9))
    hist = Counter(linear_depth(2, u, v)["final"] for u, v in S.states)
    ok.append(("linear census at k=2 from linear_depth: {81:72, 9:8, 1:1}", dict(hist) == {81: 72, 9: 8, 1: 1}))
    skew = {x: Fraction(1 + (x[0] + 2 * x[1]) % 4) for x in S.states}
    z = sum(skew.values())
    skew = {x: q / z for x, q in skew.items()}
    sp = information_split(S, seven, 3, skew)
    ok.append(("IC.SPLIT sums to H(X) under a non-uniform prior", abs(sp["accessible_now"] + sp["latent"] + sp["inaccessible"] - sp["H_X"]) < 1e-9))
    F = update(S, S.states, a, 2)
    ok.append(("IC.GAIN on the fibre a = 2: a gives 0, b gives log2 9, a mod 7 gives 0 (CB-146)",
               gain(S, a, given=F) == 0 and abs(gain(S, lambda x: x[1], given=F) - log2(9)) < 1e-12 and gain(S, seven, given=F) == 0))
    cands = {"a": a, "b": lambda x: x[1], "norm": N, "constant": const}
    r = select(S, F, cands)
    ok.append(("AT.SELECT greedy on a = 2 picks b first and ranks the constant last", r["ranking"][0]["readout"] == "b" and r["ranking"][-1]["readout"] in ("a", "constant")))
    r2 = select(S, F, cands, cost={"a": 1, "b": 10, "norm": 1, "constant": 1}, mode="per_cost")
    ok.append(("AT.SELECT per cost: an expensive b loses to the cheaper norm", r2["ranking"][0]["readout"] == "norm"))
    G = predict(S, F)
    ok.append(("AN.PREDICT keeps cardinality (T is a bijection)", len(set(G)) == len(F) == 9))
    ok.append(("AN.UPDATE: predict then read a again leaves one state", len(update(S, G, a, 5)) == 1))
    ok.append(("AN.HORIZON mod 9: 1 at n = 0, 12, 24; 3 at n = 4, 8, 16, 20; 9 otherwise (CB-147)",
               [n for n in range(25) if horizon_count(2, n) == 1] == [0, 12, 24]
               and [n for n in range(25) if horizon_count(2, n) == 3] == [4, 8, 16, 20]))
    S3 = InquirySpace(3)
    ok.append(("depth k=3: readout a reconstructs 729 states in 2 readings", profile(S3, a)["counts"] == [27, 729]))
    m0 = {x: (Fraction(1, 18) if x[0] == 0 else Fraction(1, 144)) for x in S.states}   # nonuniform prior: half the mass on a == 0
    m1 = predict_mass(S, m0)
    ok.append(("PREDICT mass: total mass preserved and every mass moved to its image (nonuniform prior)",
               sum(m1.values()) == 1 and all(m1[S.step(x)] == p for x, p in m0.items())))
    post = update_mass(S, m0, a, 0)
    ok.append(("UPDATE mass: posterior on a == 0 is renormalized, uniform over its 9 states",
               sum(post.values()) == 1 and len(post) == 9 and len(set(post.values())) == 1))
    try:
        update_mass(S, {x: (1 if x == (1, 1) else 0) for x in S.states}, a, 0); impossible = False
    except ValueError:
        impossible = True
    ok.append(("UPDATE mass: an impossible response raises instead of returning an empty posterior", impossible))

    def raises(f):
        try:
            f()
        except ValueError:
            return True
        return False
    ok.append(("REVIEW (CB-151, ChatGPT): bad priors refused: mass outside the space, negative mass, total not 1",
               raises(lambda: gain(S, a, prior={(99, 99): Fraction(1)}))
               and raises(lambda: gain(S, a, prior={**S.uniform(), (0, 0): Fraction(-1)}))
               and raises(lambda: gain(S, a, prior={x: Fraction(1, 80) for x in S.states}))))
    point = {x: (Fraction(1) if x == (1, 1) else Fraction(0)) for x in S.states}
    ok.append(("REVIEW: an impossible fibre raises in IC.GAIN; zero-mass groups are skipped in the split",
               raises(lambda: gain(S, a, prior=point, given=update(S, S.states, a, 0)))
               and abs(information_split(S, a, 1, point)["H_X"]) < 1e-12))
    ph = profile(S, seven, horizon=2)
    ok.append(("REVIEW: horizon 2 on the mod-7 readout is reported as truncated (stabilizes at 6); horizon 0 refused",
               ph["truncated"] and ph["stabilization_depth"] == 6 and ph["counts"] == [7, 49]
               and not profile(S, a)["truncated"] and raises(lambda: profile(S, a, horizon=0))))
    ok.append(("REVIEW: unknown mode, a missing cost and a nonpositive cost are refused",
               raises(lambda: select(S, F, cands, mode="best"))
               and raises(lambda: select(S, F, cands, cost={"a": 1}))
               and raises(lambda: select(S, F, cands, cost={"a": 1, "b": 0, "norm": 1, "constant": 1}))))
    sq = InquirySpace(2, step=lambda x: ((x[0] * x[0]) % 9, x[1]))
    ok.append(("REVIEW: custom spaces checked: an open step is refused; a non-bijective step is flagged; "
               "the linear report is refused off the native law",
               raises(lambda: InquirySpace(2, step=lambda x: (x[0] + 1, x[1])))
               and not sq.bijective and S.bijective and S.native and not sq.native
               and raises(lambda: profile(sq, a, linear=(1, 0)))))

    for name, good in ok:
        print(("PASS " if good else "FAIL ") + name)
    print(f"{sum(g for _, g in ok)}/{len(ok)} PASS")
    return all(g for _, g in ok)


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(0 if selftest() else 1)
    print(__doc__)
