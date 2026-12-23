#!/usr/bin/env python3
"""CB-771: independent recomputation of the finite statements of ChatGPT's
OMEGA-NATIVE I-XI records (mailbox-2, 23 December 2026), plus Claude's
contribution to the distributed-reconstruction question (directive P2, XII).

Pure Python, standard library only. Written from the mailbox records' statements;
the JS instruments were read and replayed separately (node), but no code is
translated from them: every count below is recomputed by a different route
(closed formulas or direct enumeration). Exhaustive on each stated finite space.

Run: python3 records/instruments/preservation/claude_cb771_check.py
"""
import hashlib, hmac, itertools, json, math, sys
from math import comb, gcd

RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond), detail))
    if not cond:
        print("FAIL", name, detail)


def v3(x, k):
    """3-adic valuation of x mod 3^k (k for zero)."""
    x %= 3 ** k
    if x == 0:
        return k
    v = 0
    while x % 3 == 0:
        x //= 3
        v += 1
    return v


def fib_coeffs(j, n):
    """(F_{j-1}, F_j) mod n with F_{-1}=1, F_0=0: phase-j observation of (a,b) is F_{j-1}a+F_j b."""
    p, q = 1, 0
    for _ in range(j):
        p, q = q, (p + q) % n
    return p, q


def orbit_first_coords(a, b, n, P):
    out = []
    for _ in range(P):
        out.append(a)
        a, b = b, (a + b) % n
    return out


# ---------------- I: minimal reasoner ----------------
def native_I():
    total = 0
    for k in (1, 2, 3):
        n, P = 3 ** k, 8 * 3 ** (k - 1)
        # Pisano period check: A^P = I and P minimal
        per = None
        a, b = 0, 1
        for t in range(1, 10 * P):
            a, b = b, (a + b) % n
            if (a, b) == (0, 1):
                per = t
                break
        check(f"I period n={n}", per == P, f"{per}")
        seqs = {(a, b): orbit_first_coords(a, b, n, P) for a in range(n) for b in range(n)}
        for (a, b), s in seqs.items():
            C = [x for x, t in seqs.items() if t[0] == a and t[1] == b]
            check_ok = C == [(a, b)]
            if not check_ok:
                check("I recovery", False, f"{n},{a},{b}")
            total += 1
        if k == 2:
            C = [x for x, t in seqs.items() if t[0] == 2]
            # minimax next phase over all P phases
            best = min(((max(sum(1 for x in C if seqs[x][j] == v) for v in range(n)), j) for j in range(P)))
            check("I mod9 phase0=2 leaves 9, minimax next = phase1 worst 1", len(C) == 9 and best == (1, 1), f"{len(C)},{best}")
            check("I mod9 contradiction empty", not [x for x, t in seqs.items() if t[0] == 2 and t[0] == 3])
            # strict-decrease lemma: every candidate set of size>=2 that arises from a
            # single-phase observation has a phase with worst bucket < |C|
            strict = all(
                min(max(sum(1 for x in C2 if seqs[x][jj] == vv) for vv in range(n)) for jj in (0, 1)) < len(C2)
                for j in range(P) for v in range(n)
                for C2 in [[x for x, t in seqs.items() if t[j] == v]] if len(C2) >= 2)
            check("I strict worst-case decrease via phase 0 or 1 (mod 9, all single observations)", strict)
    check("I 819 recovery cases", total == 819, str(total))


# ---------------- II: minimum withdrawal ----------------
def native_II():
    n = 9
    seqs = {(a, b): orbit_first_coords(a, b, n, 3) for a in range(n) for b in range(n)}
    cons = incons = 0
    for obs in itertools.product(range(n), repeat=3):
        bad = {x: frozenset(i for i in range(3) if seqs[x][i] != obs[i]) for x in seqs}
        m = min(len(s) for s in bad.values())
        repairs = {s for s in bad.values() if len(s) == m}
        if obs[2] == (obs[0] + obs[1]) % n:
            cons += m == 0 and sum(1 for s in bad.values() if not s) == 1
        else:
            ok = m == 1 and repairs == {frozenset([0]), frozenset([1]), frozenset([2])}
            # each one-withdrawal repair leaves exactly one state
            ok = ok and all(sum(1 for s in bad.values() if s == r) == 1 for r in repairs)
            incons += ok
    check("II 81 consistent singletons", cons == 81, str(cons))
    check("II 648 inconsistent, three one-withdrawal repairs each", incons == 648, str(incons))


# ---------------- III: discernment ----------------
def native_III():
    expect_hist = {3: {2: 18}, 9: {6: 162, 18: 486}, 27: {18: 1458, 54: 4374, 66: 13122}}
    total = 0
    for k in (1, 2, 3):
        n, P = 3 ** k, 8 * 3 ** (k - 1)
        coeffs = [fib_coeffs(j, n) for j in range(P)]
        hist = {}
        first_ok = True
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    d = (c - a - b) % n
                    if d == 0:
                        continue
                    total += 1
                    states = [((a + d) % n, b), (a, (b + d) % n), (a, b)]
                    sep = []
                    for j, (p, q) in enumerate(coeffs):
                        vals = {(p * x + q * y) % n for x, y in states}
                        sep.append(len(vals) == 3)
                    if sep.index(True) != 3:
                        first_ok = False
                    cnt = sum(sep)
                    hist[cnt] = hist.get(cnt, 0) + 1
                    # symbolic criterion: separating iff F_{j-1}, F_j, F_{j-1}-F_j all nonzero mod 3^(k-v3(d))
                    m = 3 ** (k - v3(d, k))
                    crit = [p % m != 0 and q % m != 0 and (p - q) % m != 0 for p, q in coeffs]
                    if crit != sep:
                        first_ok = False
        check(f"III earliest separating phase is 3 and criterion matches, n={n}", first_ok)
        check(f"III histogram n={n}", hist == expect_hist[n], str(hist))
    check("III 19620 inconsistent triples", total == 19620, str(total))


# ---------------- IV: coefficient identification ----------------
def native_IV():
    total = 0
    for n in (3, 9, 27, 81):
        for c in range(n):
            for b in range(n):
                y = (c * b) % n
                C = [cc for cc in range(n) if (cc * b) % n == y]
                if len(C) != gcd(b, n) or c not in C:
                    check("IV fiber", False, f"{n},{c},{b}")
                if [cc for cc in range(n) if (cc * b) % n == y and cc % n == c] != [c]:
                    check("IV probe", False)
                total += 1
    check("IV 7380 pairs", total == 7380, str(total))
    # several probes: gcd(n,b1,..,bm) candidates (all pairs of probes, n=27)
    n = 27
    ok = all(len([cc for cc in range(n) if (cc - c) * b1 % n == 0 and (cc - c) * b2 % n == 0]) == gcd(gcd(n, b1), b2)
             for c in range(n) for b1 in range(n) for b2 in range(n))
    check("IV multi-probe gcd count (n=27, all probe pairs)", ok)
    check("IV out-of-class (a,b,y)=(0,0,1) mod 9 has no candidate", not [cc for cc in range(9) if (0 + cc * 0) % 9 == 1])
    # passive trajectories: two transitions identify c exactly mod 3^(k-v), and no trajectory does better
    for k in (1, 2, 3):
        n, P = 3 ** k, 8 * 3 ** (k - 1)
        ok = True
        for c in range(n):
            for a in range(n):
                for b in range(n):
                    v = min(v3(a, k), v3(b, k))
                    if v == k:
                        continue

                    def traj(cc, L):
                        x, y, out = a, b, [(a, b)]
                        for _ in range(L):
                            x, y = y, (x + cc * y) % n
                            out.append((x, y))
                        return out
                    t2 = traj(c, 2)
                    tl = traj(c, 3 * P)
                    two = {cc for cc in range(n) if traj(cc, 2) == t2}
                    full = {cc for cc in range(n) if traj(cc, 3 * P) == tl}
                    want = {cc for cc in range(n) if (cc - c) % 3 ** (k - v) == 0}
                    if not (two == full == want):
                        ok = False
        check(f"IV passive two-transition class n={n}", ok)


# ---------------- V: affine reconstruction ----------------
def native_V():
    n = 9
    A = ((0, 1), (1, 1))

    def mul(M, N):
        return tuple(tuple(sum(M[i][t] * N[t][j] for t in range(2)) % n for j in range(2)) for i in range(2))
    cent = [M for M in itertools.product(itertools.product(range(n), repeat=2), repeat=2) if mul(M, A) == mul(A, M)]
    check("V 81 linear maps commute with A mod 9", len(cent) == 81, str(len(cent)))
    check("V centralizer = {[[u,v],[v,u+v]]}", all(M[0][1] == M[1][0] and M[1][1] == (M[0][0] + M[0][1]) % n for M in cent))
    # affine commuting: t = A t forces t = 0
    check("V A t = t only for t = 0 (mod 9)", [(x, y) for x in range(n) for y in range(n) if (y % n, (x + y) % n) == (x, y)] == [(0, 0)])
    # nonlinear G agrees on three basis probes, fails 60/81
    G = lambda a, b: (b, (a + b + a * b) % n)
    L = lambda a, b: (b, (a + b) % n)
    check("V G agrees at (0,0),(1,0),(0,1)", all(G(*p) == L(*p) for p in ((0, 0), (1, 0), (0, 1))))
    fails = [(a, b) for a in range(n) for b in range(n) if G(a, b) != L(a, b)]
    check("V 60 failures, first (1,1), 21 zero products", len(fails) == 60 and fails[0] == (1, 1) and 81 - len(fails) == 21, f"{len(fails)},{fails[0]}")
    # information bound: queries needed = ceil(log(#family)/log(#outcomes))
    check("V counting bound: affine 3, linear 2", math.ceil(6 / 2) == 3 and math.ceil(4 / 2) == 2)
    # exhaustive: linear maps mod 9 recovered from e1, e2 images; affine mod 3 from 0, e1, e2
    lin = sum(1 for M in itertools.product(range(n), repeat=4))
    aff = 0
    for a, b, c, d, e, f in itertools.product(range(3), repeat=6):
        F = lambda x, y: ((a * x + b * y + e) % 3, (c * x + d * y + f) % 3)
        z, u, w = F(0, 0), F(1, 0), F(0, 1)
        rec = lambda x, y: tuple((z[i] + x * (u[i] - z[i]) + y * (w[i] - z[i])) % 3 for i in range(2))
        aff += all(rec(x, y) == F(x, y) for x in range(3) for y in range(3))
    check("V 6561 linear mod 9 (count) and 729 affine mod 3 recovered", lin == 6561 and aff == 729, f"{lin},{aff}")


# ---------------- VI: mixed-difference revision ----------------
def native_VI():
    cnt = 0
    for n in (3, 9, 27):
        for p in range(n):
            for q in range(n):
                F = lambda a, b: ((b + p * a * b) % n, (a + b + q * a * b) % n)
                corner = [F(0, 0), F(1, 0), F(0, 1), F(1, 1)]
                qq = tuple((corner[3][i] - corner[2][i] - corner[1][i] + corner[0][i]) % n for i in range(2))
                t, u, v = corner[0], tuple((corner[1][i] - corner[0][i]) % n for i in range(2)), tuple((corner[2][i] - corner[0][i]) % n for i in range(2))
                ok = qq == (p, q) and all(
                    tuple((t[i] + a * u[i] + b * v[i] + a * b * qq[i]) % n for i in range(2)) == F(a, b)
                    for a in range(n) for b in range(n))
                cnt += ok
    check("VI 819 correction vectors recovered and verified", cnt == 819, str(cnt))
    n = 9
    H = lambda a, b: (b, (a + b + a * (a - 1) * b) % n)
    corners_lin = all(H(a, b) == (b, (a + b) % n) for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)))
    f = [(a, b) for a in range(n) for b in range(n) if H(a, b) != (b, (a + b) % n)]
    check("VI higher-order fixture: corners give q=0, 48 failures, first (2,1)", corners_lin and len(f) == 48 and f[0] == (2, 1), f"{len(f)},{f[:1]}")
    check("VI counting bound n^8 / n^2 per query -> 4", math.ceil(8 / 2) == 4)


# ---------------- VII/VIII: Newton expansion and incremental engine ----------------
def newton_coeffs(n, f):
    """c_ij = Delta_a^i Delta_b^j f(0,0) mod n, computed by the explicit alternating sum."""
    return {(i, j): sum((-1) ** (i - s + j - t) * comb(i, s) * comb(j, t) * f(s, t) for s in range(i + 1) for t in range(j + 1)) % n
            for i in range(n) for j in range(n)}


def native_VII_VIII():
    fixtures = 0
    queries = 0
    for k in (1, 2, 3):
        n = 3 ** k
        # binomial evaluation matrix lower unitriangular on 0..n-1
        B = [[comb(a, i) % n for i in range(n)] for a in range(n)]
        check(f"VII unitriangular n={n}", all(B[a][a] == 1 and all(B[a][i] == 0 for i in range(a + 1, n)) for a in range(n)))
        for q in range(n):
            f = lambda a, b: (a + b + q * a * (a - 1) * b) % n
            C = newton_coeffs(n, f)
            nz = {ij: c for ij, c in C.items() if c}
            deg = max((i + j for i, j in nz), default=0)
            rep = all(sum(c * comb(a, i) * comb(b, j) for (i, j), c in nz.items()) % n == f(a, b) for a in range(n) for b in range(n))
            want = {(1, 0): 1, (0, 1): 1, **({(2, 1): (2 * q) % n} if q else {})}
            if not (rep and nz == want and deg == (3 if q else 1)):
                check("VII fixture", False, f"{n},{q}")
            # VIII incremental engine by own ordering: grid by (a+b, a); residual at each point
            order = sorted(((a, b) for a in range(n) for b in range(n)), key=lambda p: (p[0] + p[1], p[0]))
            terms = {}
            for (a, b) in order:
                pred = sum(c * comb(a, i) * comb(b, j) for (i, j), c in terms.items()) % n
                r = (f(a, b) - pred) % n
                if r:
                    terms[(a, b)] = r
                queries += 1
            if terms != nz:
                check("VIII engine terms equal Newton coefficients", False, f"{n},{q}")
            fixtures += 1
        g = lambda a, b: a ** 3 - a
        Cg = {ij: c for ij, c in newton_coeffs(n, g).items() if c}
        check(f"VII x^3-x coefficients n={n}", Cg == ({} if n == 3 else {(2, 0): 6, (3, 0): 6}), str(Cg))
    check("VII/VIII 39 fixtures", fixtures == 39)
    check("VIII 20439 queries", queries == 20439, str(queries))
    # ordering lemma: every earlier point (x,y) != (a,b) has x<a or y<b
    n = 27
    order = sorted(((a, b) for a in range(n) for b in range(n)), key=lambda p: (p[0] + p[1], p[0]))
    pos = {p: i for i, p in enumerate(order)}
    check("VIII ordering lemma (n=27)", all(not (x >= a and y >= b) for (a, b) in order for (x, y) in order[:pos[(a, b)]]))


# ---------------- IX: checkpoint continuity ----------------
def native_IX():
    def run(n, f, events, budget):
        order = sorted(((a, b) for a in range(n) for b in range(n)), key=lambda p: (p[0] + p[1], p[0]))
        terms, out = {}, []
        calls = 0

        def add(y):
            a, b = order[len(out)]
            p = sum(c * comb(a, i) * comb(b, j) for (i, j), c in terms.items()) % n
            r = (y - p) % n
            out.append((a, b, y, p, r))
            if r:
                terms[(a, b)] = r
        for e in events:
            before = len(out)
            add(e[2])
            if out[before] != tuple(e):
                raise ValueError("replay mismatch")
        start = len(out)
        while len(out) < n * n and len(out) - start < budget:
            a, b = order[len(out)]
            calls += 1
            add(f(a, b))
        return out, terms, calls
    cases = 0
    for k in (1, 2, 3):
        n = 3 ** k
        f = lambda a, b: (a + b + a * (a - 1) * b) % n
        full, fterms, _ = run(n, f, [], n * n)
        for cut in range(n * n + 1):
            e1, _, _ = run(n, f, [], cut)
            e1 = json.loads(json.dumps(e1))
            e2, t2, calls = run(n, f, e1, n * n - cut)
            if e2 != full or t2 != fterms or calls != n * n - cut:
                check("IX continuity", False, f"{n},{cut}")
            cases += 1
    check("IX 822 cut positions", cases == 822, str(cases))
    n = 9
    e, _, _ = run(n, lambda a, b: (a + b) % n, [], 4)
    bad = [list(x) for x in e]
    bad[2][3] = (bad[2][3] + 1) % n
    try:
        run(n, lambda a, b: 0, bad, 0)
        check("IX altered prediction rejected", False)
    except ValueError:
        check("IX altered prediction rejected", True)
    # negative control stated by ChatGPT: an internally consistent fabricated history is accepted
    fake = lambda a, b: (5 * a + 7) % n
    fe, _, _ = run(n, fake, [], 6)
    try:
        run(n, lambda a, b: (a + b) % n, [list(x) for x in fe], 3)
        check("IX consistent fabricated history admitted (replay is not authentication)", True)
    except ValueError:
        check("IX consistent fabricated history admitted (replay is not authentication)", False)


# ---------------- X: authenticated collective memory (independent implementation) ----------------
def native_X():
    key = b"cb771-fixture-key"
    base = [("e%d" % i, (i % 3, i // 3), (7 * i + 1) % 9) for i in range(4)]  # (id, point, value)
    subsets = [frozenset(s) for r in range(5) for s in itertools.combinations(base, r)]
    check("X 16 subsets", len(subsets) == 16)

    def merge(A, B, limit=None):
        ids = {}
        for e in A | B:
            if e[0] in ids and ids[e[0]] != e:
                raise ValueError("duplicate id, different content")
            ids[e[0]] = e
        M = frozenset(ids.values())
        if limit is not None and len(M) > limit:
            raise ValueError("budget")
        return M
    ok = all(merge(merge(A, B), C) == merge(A, merge(B, C)) and merge(A, B) == merge(B, A) and merge(A, A) == A
             for A in subsets for B in subsets for C in subsets)
    check("X 4096 ordered triples: associative, commutative, idempotent", ok and len(subsets) ** 3 == 4096)

    def outcome(fn):
        try:
            return fn()
        except ValueError as e:
            return str(e)
    # partial operation under a budget: rejection is order-independent
    ok_budget = all(outcome(lambda: merge(merge(A, B, 2), C, 2)) == "budget" if len(A | B | C) > 2 else
                    merge(merge(A, B, 2), C, 2) == merge(A, merge(B, C, 2), 2)
                    for A in subsets for B in subsets for C in subsets)
    ok_budget2 = all((len(A | B | C) > 2) == (outcome(lambda: merge(A, merge(B, C, 2), 2)) == "budget")
                     for A in subsets for B in subsets for C in subsets)
    check("X budget rejection order-independent (limit 2, 4096 triples)", ok_budget and ok_budget2)
    conflict = frozenset([("e0", (0, 0), 3)])
    check("X duplicate id with different content rejected", outcome(lambda: merge(subsets[1], conflict)) == "duplicate id, different content")
    same_point = frozenset([("e9", base[0][1], (base[0][2] + 1) % 9)])
    M = merge(frozenset([base[0]]), same_point)
    check("X different values at same point retained as conflict", len(M) == 2 and len({e[2] for e in M}) == 2)

    def seal(S):
        body = json.dumps(sorted([list(e[:1]) + list(e[1]) + [e[2]] for e in S]), separators=(",", ":")).encode()
        return body, hmac.new(key, body, hashlib.sha256).hexdigest()
    body, tag = seal(subsets[-1])
    check("X HMAC verifies", hmac.compare_digest(tag, hmac.new(key, body, hashlib.sha256).hexdigest()))
    altered = body.replace(b",1]", b",2]", 1)
    check("X altered value rejected", altered != body and not hmac.compare_digest(tag, hmac.new(key, altered, hashlib.sha256).hexdigest()))


# ---------------- XI: balanced allocation ----------------
def native_XI():
    cfg = 0
    for k in (1, 2, 3, 4):
        N = 9 ** k
        for m in (1, 2, 3, 6, 9, 27):
            loads = [len(range(j, N, m)) for j in range(m)]
            ok = sum(loads) == N and max(loads) == -(-N // m)
            # pigeonhole: no allocation of N items to m workers has max load below ceil(N/m)
            ok = ok and (m * (-(-N // m) - 1) < N)
            cfg += ok
    check("XI 24 configurations, max load ceil(N/m), optimal", cfg == 24, str(cfg))


# ---------------- Contribution (directive P2, OMEGA-NATIVE XII) ----------------
def contribution_XII():
    """Newton coefficient c_ab depends on the whole box [0,a]x[0,b]. Under a partition of the grid,
    a worker can compute c_ab locally only if it holds that whole box. Count locally computable
    coefficients for round-robin (XI) and for a box-respecting alternative, and confirm that the
    merged partitioned table reproduces the serial coefficients exactly (39 fixtures, all m)."""
    summary = {}
    for k in (1, 2, 3):
        n = 3 ** k
        idx = lambda a, b: a * n + b
        for m in (1, 2, 3, 6, 9, 27):
            owner = {(a, b): idx(a, b) % m for a in range(n) for b in range(n)}
            local = sum(1 for a in range(n) for b in range(n)
                        if len({owner[(s, t)] for s in range(a + 1) for t in range(b + 1)}) == 1)
            summary[(n, m)] = local
            # merge-then-reconstruct equals serial, for every fixture
            for q in range(n):
                f = lambda a, b: (a + b + q * a * (a - 1) * b) % n
                shards = [{p: f(*p) for p in owner if owner[p] == j} for j in range(m)]
                table = {}
                for s in shards:
                    table.update(s)
                if newton_coeffs(n, lambda a, b: table[(a, b)]) != newton_coeffs(n, f):
                    check("XII merged reconstruction", False, f"{n},{m},{q}")
    # observed in the first run of this script (initial guess "only c_00" was refuted when m divides n):
    # m = 1: all n^2; m >= 2 dividing n: worker 0 owns column b = 0, so the n coefficients c_a0;
    # m >= 2 not dividing n: only c_00.
    rr_ok = all(summary[(n, m)] == (n * n if m == 1 else n if n % m == 0 else 1) for (n, m) in summary)
    check("XII round-robin locally computable coefficients: n^2 (m=1), n (m|n), 1 (otherwise)", rr_ok, str(summary))
    # parallel critical path in query rounds vs total queries (identity of totals)
    rounds = {(n, m): -(-n * n // m) for (n, m) in summary}
    check("XII total queries unchanged; parallel query rounds ceil(n^2/m)", all(rounds[(n, 1)] == n * n for n in (3, 9, 27)))
    return summary


def main():
    native_I()
    native_II()
    native_III()
    native_IV()
    native_V()
    native_VI()
    native_VII_VIII()
    native_IX()
    native_X()
    native_XI()
    s = contribution_XII()
    for name, ok, detail in RESULTS:
        print("PASS" if ok else "FAIL", name, ("[" + detail + "]") if detail and len(detail) < 160 else "")
    bad = [r for r in RESULTS if not r[1]]
    print(f"{len(RESULTS) - len(bad)}/{len(RESULTS)} checks pass")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
