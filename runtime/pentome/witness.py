"""witness.py -- what a record of readings settles (PenTOME 0.5.9, PT-27; CB-954). Python 3.9+, standard library only.

The world is the Fibonacci step A(a,b) = (b, a+b) modulo 3^depth, or one of its rivals uA (both new numbers multiplied by a
unit u). The instrument sees the first number only. Given what it saw and a claim, the verdict is one of

  ENTAILED      every case that fits the record satisfies the claim
  EXCLUDED      every case that fits the record violates it
  UNRESOLVED    cases of both kinds fit; one of each is shown, with the next tick to read
  INCOMPATIBLE  no case fits: a reading, an assumption or the error allowance is wrong

    {"op": "witness", "params": {"depth": 2, "laws": [1, 8], "sensor": [1, 2, 3, 4],
                                 "readings": [[0, 1], [1, 0], [2, 0]], "claim": {"law": 1}}}

laws      a list of units, or "all" for every unit modulo 3^depth; [1] means that the law A is known
sensor    "number"  a reading is the residue itself
          "marks"   a reading is a name whose meaning is unknown but stable; only "same" and "different" count
          [list]    a yes/no switch: 1 when the residue is in the list, otherwise 0
readings  [tick, reading] pairs, each tick once; errors (0, 1 or 2) is how many readings may be wrong
claim     {"law": u} | {"start": [a, b]} | {"start": [a, b], "modulo": 3} | {"value": [tick, residue]} | {"same": [tick, tick]}

Method: every law and start is tried, with x(t) = u^t (F(t-1) a + F(t) b). Nothing is sampled."""
from itertools import combinations
MAX_READINGS = 100


def _fib(n, m):
    """(F(n-1), F(n)) modulo m by fast doubling."""
    def d(n):
        if n == 0: return 0, 1
        f, g = d(n // 2); c, e = f * (2 * g - f) % m, (f * f + g * g) % m
        return (e, (c + e) % m) if n % 2 else (c, e)
    f, g = d(n)
    return (g - f) % m, f


def period(k): return 8 * 3 ** (k - 1)


def _pattern(v):
    f = {}
    return tuple(f.setdefault(x, len(f)) for x in v)


def _fits(seen, got, marks, errors):
    if not marks:
        return sum(x != y for x, y in zip(seen, got)) <= errors
    if _pattern(seen) == _pattern(got): return True
    n = len(seen)
    for e in range(1, min(errors, n) + 1):
        for drop in combinations(range(n), e):
            if _pattern([x for i, x in enumerate(seen) if i not in drop]) == _pattern([x for i, x in enumerate(got) if i not in drop]): return True
    return False


def witness(depth, laws, sensor, readings, claim, errors=0):
    m, marks = 3 ** depth, sensor == "marks"
    yes = None if isinstance(sensor, str) else set(sensor)
    see = (lambda x: x) if yes is None else (lambda x: int(x in yes))
    def rows(t):
        p, q = _fib(t, m)
        return {u: (pow(u, t, m) * p % m, pow(u, t, m) * q % m) for u in laws}
    def value(c, r): return (r[c[0]][0] * c[1] + r[c[0]][1] * c[2]) % m
    R = [rows(t) for t, _ in readings]; seen = [v for _, v in readings]
    cases = [(u, a, b) for u in laws for a in range(m) for b in range(m)]
    alive = [c for c in cases if _fits(seen, [see(value(c, r)) for r in R], marks, errors)]
    if "law" in claim: holds = lambda c: c[0] == claim["law"]
    elif "start" in claim:
        q = claim.get("modulo", m); holds = lambda c: (c[1] - claim["start"][0]) % q == 0 == (c[2] - claim["start"][1]) % q
    elif "value" in claim: r0 = rows(claim["value"][0]); holds = lambda c: value(c, r0) == claim["value"][1]
    else: r1, r2 = map(rows, claim["same"]); holds = lambda c: value(c, r1) == value(c, r2)
    good = [c for c in alive if holds(c)]; bad = [c for c in alive if not holds(c)]
    show = lambda c: {"law": c[0], "start": [c[1], c[2]]}
    out = {"verdict": "INCOMPATIBLE" if not alive else "ENTAILED" if not bad else "EXCLUDED" if not good else "UNRESOLVED",
           "cases_tried": len(cases), "cases_that_fit": len(alive)}
    if out["verdict"] != "UNRESOLVED": return out
    out["fits_and_satisfies"], out["fits_and_violates"] = show(good[0]), show(bad[0])
    P = period(depth); full = [rows(t) for t in range(P)]; rec = {}
    for c in alive:
        w = [see(value(c, r)) for r in full]
        key = _pattern(w) if marks else tuple(w)
        rec.setdefault(key, {}).setdefault(holds(c), c)
    mixed = {k for k, v in rec.items() if len(v) == 2}
    if mixed:
        # Exhibit a pair with identical full instrument records, not merely two
        # cases agreeing on the readings so far. Preserve deterministic order.
        both = next(v for v in rec.values() if len(v) == 2)
        out["indistinguishable_pair"] = [show(both[True]), show(both[False])]
    out["reading_on"] = ("settles the claim in every case that fits" if not mixed else
                         "never settles the claim: all cases that fit look alike under this instrument" if len(mixed) == len(rec) == 1 else
                         "never settles the claim: every possible full report fits both answers" if len(mixed) == len(rec) else
                         "settles the claim in some cases only: in others both answers look alike for ever")
    if errors == 0 and len(mixed) < len(rec):
        last = max([t for t, _ in readings], default=-1); best = None
        old = [[value(c, r) for r in R] for c in alive]
        for t in range(last + 1, last + 1 + P):
            r, g = rows(t), {}
            for c, w in zip(alive, old):
                x = see(value(c, r)); key = (w.index(x) if x in w else -1) if marks else x
                g.setdefault(key, [0, 0])[holds(c)] += 1
            worst = max(sum(v) if all(v) else 0 for v in g.values())
            if best is None or worst < best[0]: best = (worst, t)
        if best[0] < len(alive): out["next_tick"] = {"tick": best[1], "cases_left_at_worst": best[0]}
    return out


def execute(request):
    def need(ok, msg):
        if not ok: raise ValueError(msg)
    def integer(x, lo, hi): return type(x) is int and lo <= x <= hi
    try:
        need(type(request) is dict and set(request) == {"op", "params"} and request["op"] == "witness", "witness request required")
        p = request["params"]
        need(type(p) is dict and {"depth", "laws", "sensor", "readings", "claim"} <= set(p) <= {"depth", "laws", "sensor", "readings", "claim", "errors"},
             "params: depth, laws, sensor, readings, claim and optionally errors")
        k, L, S, R, C, e = p["depth"], p["laws"], p["sensor"], p["readings"], p["claim"], p.get("errors", 0)
        need(integer(k, 1, 3), "depth 1..3"); m = 3 ** k
        if L == "all": L = [u for u in range(m) if u % 3]
        need(type(L) is list and L and all(integer(u, 1, m - 1) and u % 3 for u in L) and len(set(L)) == len(L), "laws: distinct units modulo %d, or \"all\"" % m)
        need(S in ("number", "marks") or type(S) is list and all(integer(x, 0, m - 1) for x in S) and 0 < len(set(S)) == len(S) < m,
             "sensor: \"number\", \"marks\" or a proper, nonempty list of distinct residues")
        need(type(R) is list and len(R) <= MAX_READINGS and all(type(r) is list and len(r) == 2 and integer(r[0], 0, 10 ** 9) for r in R), "readings are [tick, reading]")
        need(len({r[0] for r in R}) == len(R), "each tick once")
        R = sorted(R, key=lambda r: r[0])
        for _, v in R:
            if S == "number": need(integer(v, 0, m - 1), "a number reading is a residue modulo %d" % m)
            elif S == "marks": need(type(v) in (str, int) and v != "", "a mark is a name or an integer")
            else: need(integer(v, 0, 1), "a switch reading is 0 or 1")
        need(S != "marks" or len({type(v) for _, v in R}) <= 1, "marks are all names or all integers")
        need(S != "marks" or len({v for _, v in R}) <= m, "at most %d different marks exist" % m)
        need(integer(e, 0, 2), "errors 0..2")
        ok = type(C) is dict and (
            set(C) == {"law"} and C["law"] in L and type(C["law"]) is int
            or set(C) in ({"start"}, {"start", "modulo"}) and type(C["start"]) is list and len(C["start"]) == 2 and all(integer(x, 0, m - 1) for x in C["start"])
            and ("modulo" not in C or type(C["modulo"]) is int and C["modulo"] in [3 ** j for j in range(1, k + 1)])
            or set(C) == {"value"} and type(C["value"]) is list and len(C["value"]) == 2 and integer(C["value"][0], 0, 10 ** 9) and integer(C["value"][1], 0, m - 1)
            or set(C) == {"same"} and type(C["same"]) is list and len(C["same"]) == 2 and all(integer(x, 0, 10 ** 9) for x in C["same"]))
        need(ok, "claim: law (one of the laws), start with optional modulo, value or same")
        return dict({"op": "witness", "execution": "EXECUTED", "version": "0.5.9"}, **witness(k, L, S, R, C, e),
                    assumption="the world is uA modulo %d with u in %s; the order of the readings and the instrument are trusted; %s" % (
                        m, L if len(L) < 7 else "the %d units" % len(L), "no reading is wrong" if not e else "at most %d reading%s wrong" % (e, " is" if e == 1 else "s are")))
    except (ValueError, TypeError, KeyError) as x:
        return {"execution": "NOT COMPUTED", "error": str(x)}
