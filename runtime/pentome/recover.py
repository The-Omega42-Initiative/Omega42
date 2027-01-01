"""recover.py -- answers from your own readings (PenTOME 0.5.8, PT-24; CB-952). Python 3.9+, standard library only.

`investigate` is given a formula and certifies how few states determine it. `recover` is given readings of an unknown
quantity and answers for states that were not read:

    {"op": "recover", "params": {"depth": 2, "readings": [[a, b, value], ...], "ask": [[a, b], ...], "degree": 2}}

States and values are residues modulo 3^depth. The one assumption is that the quantity is an integer polynomial in (a, b),
of total degree at most `degree` when that is given. Everything returned is conditional on it.

Each asked state is FIXED (one value fits every admissible polynomial), OPEN (how many values fit, and the residue that is
known) or, when no admissible polynomial fits the readings, nothing is answered and the outcome is INCONSISTENT.
`checks` counts the readings that the others already predicted: with 0 the data never tested the assumption.

Method. The products of falling factorials (a)_i (b)_j span the integer polynomials of each total degree, and modulo 3^k the
product vanishes once v3(i!) + v3(j!) >= k, so finitely many unknowns remain. Elimination over Z/3^k with a pivot of least
3-adic valuation keeps every row divisible by its pivot. An asked row q has values in a coset of 3^(k-t) Z / 3^k, where t is the
least exponent with 3^t q in the row span."""
MAX_READINGS, MAX_ASK = 729, 729


def _v(x, k):
    n = 0
    while n < k and x % 3 == 0:
        x //= 3; n += 1
    return n


def _basis(k, degree):
    f = [0]                                     # v3(i!)
    while f[-1] < k: f.append(f[-1] + _v(len(f), 40))
    top = len(f) - 1
    return [(i, j) for i in range(top) for j in range(top) if f[i] + f[j] < k and (degree is None or i + j <= degree)]


def _row(a, b, basis, m):
    top = max(max(i, j) for i, j in basis) + 1
    A, B = [1], [1]
    for i in range(top): A.append(A[-1] * (a - i) % m); B.append(B[-1] * (b - i) % m)
    return [A[i] * B[j] % m for i, j in basis]


def _eliminate(rows, n, k):
    """Row echelon form over Z/3^k. rows: lists of n coefficients and a right side. Returns (pivots, rest of the rows)."""
    m, piv, rows = 3 ** k, [], [r[:] for r in rows]
    while rows:
        best = min(((_v(r[c], k), i, c) for i, r in enumerate(rows) for c in range(n)), default=(k, 0, 0))
        if best[0] >= k: break
        e, i, c = best; p = rows.pop(i); u = pow(p[c] // 3 ** e, -1, m); p = [x * u % m for x in p]   # pivot is 3^e
        for r in rows:
            q = r[c] // 3 ** e
            if q:
                for j in range(n + 1): r[j] = (r[j] - q * p[j]) % m
        piv.append((e, c, p))
    return piv, rows


def _reduce(q, piv, n, m):
    """Subtract pivot rows from q where possible. Returns the remainder and minus the accumulated right side."""
    q = q + [0]
    for e, c, p in piv:
        if q[c] % 3 ** e == 0:
            s = q[c] // 3 ** e
            if s: q = [(x - s * y) % m for x, y in zip(q, p)]
        else:
            return None
    return -q[n] % m if not any(q[:n]) else None


def recover(depth, readings, ask, degree=None):
    k, m = depth, 3 ** depth; basis = _basis(k, degree); n = len(basis)
    piv, rest = _eliminate([_row(a, b, basis, m) + [v] for a, b, v in readings], n, k)
    if any(r[n] for r in rest) or any(p[n] % 3 ** e for e, c, p in piv):
        return {"outcome": "INCONSISTENT", "answers": [], "checks": len(rest),
                "meaning": "no polynomial in the declared class fits these readings: a reading is wrong, or the class is"}
    out = []
    for a, b in ask:
        q = _row(a, b, basis, m)
        for t in range(k + 1):
            w = _reduce([3 ** t * x % m for x in q], piv, n, m)
            if w is not None: break
        known = 3 ** (k - t)
        out.append({"state": [a, b], "status": "FIXED", "value": w} if t == 0 else
                   {"state": [a, b], "status": "OPEN", "possible_values": 3 ** t, "known": None if known == 1 else "%d modulo %d" % (w // 3 ** t % known, known)})
    fixed = sum(x["status"] == "FIXED" for x in out)
    return {"outcome": "ANSWERED" if fixed == len(out) else "PARTLY ANSWERED" if fixed else "OPEN", "answers": out, "checks": len(rest),
            "meaning": "conditional on the declared class; " + ("%d of the readings were predicted by the others and agree" % len(rest) if rest else
                       "no reading was predicted by the others, so the data do not test the class")}


def execute(request):
    def need(ok, msg):
        if not ok: raise ValueError(msg)
    try:
        need(type(request) is dict and set(request) == {"op", "params"} and request["op"] == "recover", "recover request required")
        p = request["params"]
        need(type(p) is dict and {"depth", "readings", "ask"} <= set(p) <= {"depth", "readings", "ask", "degree"}, "params: depth, readings, ask and optionally degree")
        k, R, Q, d = p["depth"], p["readings"], p["ask"], p.get("degree")
        need(type(k) is int and 1 <= k <= 4, "depth 1..4")
        m = 3 ** k
        need("degree" not in p or type(d) is int and 0 <= d <= 64, "degree 0..64")
        need(type(R) is list and 1 <= len(R) <= MAX_READINGS, "1 to %d readings" % MAX_READINGS)
        need(type(Q) is list and 1 <= len(Q) <= MAX_ASK, "1 to %d asked states" % MAX_ASK)
        need(all(type(r) is list and len(r) == 3 and all(type(x) is int and 0 <= x < m for x in r) for r in R), "readings are [a, b, value], residues modulo %d" % m)
        need(all(type(q) is list and len(q) == 2 and all(type(x) is int and 0 <= x < m for x in q) for q in Q), "asked states are [a, b], residues modulo %d" % m)
        out = recover(k, R, Q, d)
        return dict({"op": "recover", "execution": "EXECUTED", "version": "0.5.8"}, **out,
                    assumption="integer polynomial in (a, b) modulo %d%s" % (m, "" if d is None else ", total degree at most %d" % d), readings=len(R))
    except (ValueError, TypeError, KeyError) as e:
        return {"execution": "NOT COMPUTED", "error": str(e)}
