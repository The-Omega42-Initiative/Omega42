"""transfer.py -- does a certainty survive the step? (PenTOME 0.5.8, PT-25; ChatGPT's recommendation aa0fd8b1, P0117 section 2; CB-952)

Finite deterministic step. {"op": "transfer", "params": {"kind": "map", "records": [...], "facts": [...]}}: one entry per state.
The fact is recoverable from the record exactly when it is constant on every set of states with the same record. On failure two
conflicting states are returned.

Finite quantum channel. {"op": "transfer", "params": {"kind": "channel", "kraus": [K, ...], "P": P, "Q": Q}}, matrices as rows of
[real, imaginary] pairs or real numbers, all square of one size. ONE-WAY: P E†(Q) P = P, certainty of P before gives certainty of Q
after, for every input in the range of P. PRESERVED: E†(Q) = P, the probability is the same on every input. Checked first:
sizes, trace preservation, and that P and Q are projectors, each within 1e-9. Standard library only."""
TOL = 1e-9


def _mul(A, B): return [[sum(x * y for x, y in zip(r, c)) for c in zip(*B)] for r in A]
def _dag(A): return [[x.conjugate() for x in c] for c in zip(*A)]
def _add(A, B): return [[x + y for x, y in zip(r, s)] for r, s in zip(A, B)]
def _gap(A, B): return max(abs(x - y) for r, s in zip(A, B) for x, y in zip(r, s))


def by_map(records, facts):
    first = {}
    for i, (r, f) in enumerate(zip(records, facts)):
        if r in first and facts[first[r]] != f:
            return {"verdict": "NOT RECOVERABLE", "conflict": {"states": [first[r], i], "record": r, "facts": [facts[first[r]], f]}}
        first.setdefault(r, i)
    return {"verdict": "RECOVERABLE", "decoder": [[r, facts[i]] for r, i in first.items()]}


def by_channel(kraus, P, Q):
    d = len(P); I = [[complex(i == j) for j in range(d)] for i in range(d)]; Z = [[0j] * d for _ in range(d)]
    tp, back = Z, Z
    for K in kraus: tp = _add(tp, _mul(_dag(K), K)); back = _add(back, _mul(_dag(K), _mul(Q, K)))
    if _gap(tp, I) > TOL: raise ValueError("the channel does not preserve the trace")
    for name, X in (("P", P), ("Q", Q)):
        if _gap(_mul(X, X), X) > TOL or _gap(_dag(X), X) > TOL: raise ValueError(name + " is not a projector")
    one, same = _gap(_mul(P, _mul(back, P)), P), _gap(back, P)
    return {"verdict": "ONE-WAY CERTAINTY" if one <= TOL else "NOT TRANSFERRED", "probability_preserved_on_every_input": same <= TOL,
            "gap_one_way": float("%.3g" % one), "gap_preserved": float("%.3g" % same), "tolerance": TOL}


def _matrix(M, d):
    def z(x):
        if type(x) in (int, float): x = [x, 0]
        if type(x) is not list or len(x) != 2 or any(type(t) not in (int, float) or t != t or abs(t) > 1e6 for t in x): raise ValueError("matrix entries are numbers or [real, imaginary]")
        return complex(*x)
    if type(M) is not list or len(M) != d or any(type(r) is not list or len(r) != d for r in M): raise ValueError("matrices must be square and of one size")
    return [[z(x) for x in r] for r in M]


def execute(request):
    try:
        if type(request) is not dict or set(request) != {"op", "params"} or request["op"] != "transfer" or type(request["params"]) is not dict: raise ValueError("transfer request required")
        p = request["params"]; kind = p.get("kind")
        if kind == "map":
            if set(p) != {"kind", "records", "facts"}: raise ValueError("map: records and facts")
            r, f = p["records"], p["facts"]
            if type(r) is not list or type(f) is not list or not 1 <= len(r) == len(f) <= 10000 or any(type(x) not in (int, str) for x in r + f): raise ValueError("records and facts: equally long lists of integers or text, 1 to 10000")
            out = by_map(r, f)
        elif kind == "channel":
            if set(p) != {"kind", "kraus", "P", "Q"}: raise ValueError("channel: kraus, P and Q")
            if type(p["P"]) is not list or not 1 <= len(p["P"]) <= 16 or type(p["kraus"]) is not list or not 1 <= len(p["kraus"]) <= 256: raise ValueError("size 1 to 16, 1 to 256 Kraus operators")
            d = len(p["P"]); out = by_channel([_matrix(K, d) for K in p["kraus"]], _matrix(p["P"], d), _matrix(p["Q"], d))
        else: raise ValueError("kind is map or channel; a statement without a model stays open")
        return dict({"op": "transfer", "execution": "EXECUTED", "kind": kind}, **out)
    except (ValueError, TypeError, KeyError) as e:
        return {"execution": "NOT COMPUTED", "error": str(e)}
