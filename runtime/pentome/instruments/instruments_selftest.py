"""instruments_selftest.py -- readiness tests of the mathematical instruments in the PenTOME package (CB-924; extended CB-926).

omegacompletion  (standard library)          ΩCOMPLETION measurement profile v0.2 (CB-893): information resolution in
                                              trits, frozen frames and fibres, coverage, the structural spectrum of a law.
omegacompletion_ext (standard library)       ΩCOMPLETION v0.3: linear frames (fibres from the Smith form) and experiment
                                              planning (minimum designs, error correction, wrong-acceptance risk).
omegageometria_ext  (standard library)       ΩGEOMETRIA v0.4: the cyclic turnpike (sets with the same overlap profile).
exceptional_albert  (standard library)       the exceptional geometry pathway (P0115): the Tits cubic, lifting of maps of
                                              the characters, the Albert algebra on the 27 domains with its symmetry.
omegageometria   (needs numpy, scipy, sympy)  ΩGEOMETRIA v0.3 (CB-902): geometry selection. It detects a rotational
                                              symmetry and names the number field it needs, identifies the least
                                              recurrence of a sequence and its level (derived, contained, related,
                                              outside), counts patterns up to symmetry, finds point sets from distances.

Each test states a known answer and checks that the instrument returns it. An instrument whose dependencies are not
installed is reported SKIPPED with the missing names; that is a statement about the host, not a failure of the
instrument. Exit 1 only if a test of an available instrument fails.
    python3 instruments/instruments_selftest.py
"""
import importlib.util, math, sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

def missing(mods):
    return [m for m in mods if importlib.util.find_spec(m) is None]

results, failed = [], 0
def check(instrument, name, ok, detail=""):
    global failed
    results.append({"instrument": instrument, "test": name, "ok": bool(ok)}); failed += not ok
    print("INSTRUMENT", "PASS" if ok else "FAIL", instrument, "|", name, "|", detail, flush=True)

# ΩCOMPLETION: standard library only
import omegacompletion as C
check("omegacompletion", "resolution of 6561 hypotheses to 1 is 8 trits", abs(C.trits(6561, 1) - 8) < 1e-12, C.trits(6561, 1))
sp = C.spectrum([[0, 1], [1, 1]])
check("omegacompletion", "the Fibonacci law passes all six structural tests", set(sp.values()) == {"V"}, sp)
sp2 = C.spectrum([[0, 1], [1, 2]])   # the Pell recurrence: not the class of A
check("omegacompletion", "the Pell law fails the class-of-A test", sp2.get("class of A (trace 1, det -1)") == "D", sp2.get("class of A (trace 1, det -1)"))
H = [(p, q) for p in range(9) for q in range(9)]   # order-2 laws x_{n+2} = p x_{n+1} + q x_n mod 9, start (1, 1)
def seq(h, n):
    a, b = 1, 1
    for _ in range(n): a, b = b, (h[0] * b + h[1] * a) % 9
    return a
F = C.Frame("laws mod 9", H, lambda h, i: seq(h, i), lambda h: seq(h, 12))
fib = F.fibre([(i, seq((1, 1), i)) for i in range(4)])
check("omegacompletion", "four Fibonacci terms mod 9 leave the Fibonacci law and predict its 12th term", (1, 1) in fib and len({seq(h, 12) for h in fib}) == 1, "fibre %d" % len(fib))

# ΩCOMPLETION v0.3 extensions and the ΩGEOMETRIA cyclic turnpike: standard library only (CB-926)
import omegacompletion_ext as X, omegageometria_ext as GX
M24 = [[int((i - j) % 24 in (0, 5, 8, 12, 18)) for j in range(24)] for i in range(24)]
check("omegacompletion_ext", "Smith form of the SRH matrix ends 5, 15, 15, 105 (det 118125)", X.smith_invariants(M24)[-4:] == [5, 15, 15, 105])
r = X.linear_frame_resolution(M24, 27)
check("omegacompletion_ext", "SRH frame mod 27: fibre 27, 3 trits unresolved", r["fibre"] == 27 and abs(r["unresolved_trits"] - 3) < 1e-9, r["fibre"])
aug = M24 + [[int(j == i) for j in range(24)] for i in range(3)]
check("omegacompletion_ext", "three coordinate readings complete the SRH frame", X.linear_frame_resolution(aug, 27)["complete"])
GRID = [(a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0)]
basis = [lambda x: x[1], lambda x: x[0], lambda x: x[0] * x[1]]
check("omegacompletion_ext", "bilinear model on the 8-point grid mod 9: distance 4", X.design_distance(basis, GRID, 9) == 4)
p = X.plan(basis, GRID, 3, errors=1)
check("omegacompletion_ext", "one-error designs: 6 observations minimum, 4 optimal designs", p["minimum_observations"] == 6 and len(p["optimal_designs"]) == 4, p["minimum_observations"])
wa = X.wrong_acceptance(basis, p["optimal_designs"][0], 3, lambda x: x[0] * x[0])
check("omegacompletion_ext", "a wrong model (an a^2 term) is wrongly accepted at a measured rate, never on clean words", wa["accepted"] > 0 and wa["accepted_clean"] == 0, "%.4f" % wa["rate"])
w2 = X.wrong_acceptance([lambda x: 1], list(range(5)), 3, lambda x: x, radius=2)
check("omegacompletion_ext", "radius 2 counts the full Hamming ball: 180 of 306 words accepted (0.5.5 counted radius 1 only; CB-939)", (w2["accepted"], w2["accepted"] + w2["rejected"]) == (180, 306), "%d/%d" % (w2["accepted"], w2["accepted"] + w2["rejected"]))
try:
    X.plan(basis, GRID, 3, errors=-1); _bad = False
except ValueError:
    _bad = True
check("omegacompletion_ext", "plan refuses a negative error count and honors max_size=0 (CB-939)", _bad and X.plan([lambda x: 1], [0, 1, 2], 9, max_size=0)["minimum_observations"] is None)
c2 = X.search_cost([lambda x: 1], 3, 5, radius=2)
try:
    X.wrong_acceptance([lambda x: 1], list(range(5)), 3, lambda x: x, radius=2, max_visits=458); _lim = False
except ValueError:
    _lim = True
check("omegacompletion_ext", "the search cost is shown before the search: ball 51, 459 words visited; max_visits 458 refuses, 459 runs (0.5.7, R186)",
      (c2["ball_size"], c2["visits"]) == (51, 459) and _lim and X.wrong_acceptance([lambda x: 1], list(range(5)), 3, lambda x: x, radius=2, max_visits=459)["accepted"] == 180)
_mixed = 0
for _kw in (dict(radius=2, candidates=5), dict()):
    try: X.search_cost([lambda x: 1], 3, 5, **_kw)
    except ValueError: _mixed += 1
check("omegacompletion_ext", "search_cost refuses a mixed or empty mode instead of overwriting the visits (0.5.8; ChatGPT, CB-951)", _mixed == 2 and X.search_cost([lambda x: 1], 3, 5, candidates=5) == {"hypotheses": 3, "designs": 31, "visits": 93})
from itertools import product as _prod
_agree = True
for _k in (1, 2):
    _m = 3 ** _k
    for _t1 in range(0, 6):
        for _t2 in range(_t1 + 1, 9):
            _fib = {}
            for _a, _b in _prod(range(_m), repeat=2):
                _s, _r = (_a, _b), []
                for _t in range(_t2 + 1):
                    if _t in (_t1, _t2): _r.append(_s[0])
                    _s = (_s[1], (_s[0] + _s[1]) % _m)
                _fib.setdefault(tuple(_r), []).append((_a, _b))
            for _j in range(_k + 1):
                _R = X.fibonacci_pair(_t1, _t2, _k, _j)
                _agree &= all(len(v) == _R["survivors"] for v in _fib.values()) and \
                          _R["determines_mod_3^j"] == all(len({(a % 3 ** _j, b % 3 ** _j) for a, b in v}) == 1 for v in _fib.values())
check("omegacompletion_ext", "pair readings leave gcd(F_d, 3^k) states and fix the state mod 3^j exactly when 3^j divides 3^k/g (enumeration, k <= 2; ChatGPT 9bb57b9f)", _agree)
check("omegacompletion_ext", "readings at times 0 and 4 leave 3 states at every depth 1..4; adding time 5 completes (next_reading picks 5)",
      all(X.fibonacci_pair(0, 4, k)["survivors"] == 3 and X.next_reading(0, [4, 5], k, k)["time"] == 5 for k in range(1, 5)))
_rej = 0
for _args in [(0, [4], 2, False), (0, [], 2, 3), (-1, [], 0, 0), (0, [4.0], 2, 1), (0, None, 2, 1), (0, [4], 0, 0)]:
    try:
        X.next_reading(*_args)
    except ValueError:
        _rej += 1
def _first(a, b, t, m):
    for _ in range(t):
        a, b = b, (a + b) % m
    return a
from collections import Counter as _Counter
_cons = True
for _k in (1, 2):
    _m = 3 ** _k
    for _t1 in range(0, 4):
        for _t2 in range(_t1 + 1, 7):
            _seen = _Counter((_first(a, b, _t1, _m), _first(a, b, _t2, _m)) for a in range(_m) for b in range(_m))
            _cons &= all(X.fibonacci_pair(_t1, _t2, _k, readings=(v1, v2))["survivors"] == _seen.get((v1, v2), 0)
                         for v1 in range(_m) for v2 in range(_m))
check("omegacompletion_ext", "next_reading refuses 6 invalid requests before any early answer; fibonacci_pair checks the readings and reports 0 survivors when inconsistent (enumeration, k <= 2; ChatGPT, 70c447ae)",
      _rej == 6 and _cons and X.fibonacci_pair(0, 4, 2, 1, readings=(2, 2))["survivors"] == 0 and X.fibonacci_pair(0, 4, 2, 1, readings=(2, 1))["survivors"] == 3)
t = GX.cyclic_turnpike((0, 5, 8, 12, 18), 24)
check("omegageometria_ext", "the native set S is the only 5-set with its overlap profile, up to rotation and reflection", t["sets"] == 48 and len(t["classes_up_to_rotation"]) == 2 and len(t["classes_up_to_rotation_and_reflection"]) == 1, t["sets"])

# The exceptional geometry pathway (P0115; CB-930): standard library only
import random as _r, time as _t
import exceptional_albert as XA
_t0 = _t.time()
T = XA.tits_cubic()
check("exceptional_albert", "the Tits cubic has 144 nonzero polarized coefficients on the character basis", len(T) == 144, len(T))
def det3(M): return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % 3
rg = _r.Random(930); sample = []
while len(sample) < 40:
    M = [[rg.randrange(3) for _ in range(3)] for _ in range(3)]
    if det3(M): sample.append(M)
ok = all(XA.lifts(M) == (det3(M) == 1) for M in sample)
check("exceptional_albert", "40 random invertible maps: lifts exactly when the determinant is 1 (full census: CB-926)", ok, sum(det3(M) == 1 for M in sample))
C = XA.domain_cubic()
check("exceptional_albert", "domain coordinates: all 3654 cubic coefficients are real", C is not None and len(C) == 3654)
g2 = (0, 0, 1)   # g^2 in coordinates (x0, x1, x2) = x0 + x1 g + x2 g^2
inv_t = all(XA.invariant(XA.affine_perm((1, 0, 0), t)) for t in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
check("exceptional_albert", "the domain cubic is invariant under translations and multiplication by g^2, not under negation",
      inv_t and XA.invariant(XA.affine_perm(g2, (0, 0, 0))) and not XA.invariant(XA.affine_perm((2, 0, 0), (0, 0, 0))))
A = XA.Albert()
diag = {A.G[i][i] for i in range(27)}; off = {A.G[i][j] for i in range(27) for j in range(27) if i != j}
check("exceptional_albert", "the trace form is the dot product divided by 9 (positive: Euclidean)", diag == {XA.Fr(1, 9)} and off == {0})
x = [XA.Fr(rg.randint(-2, 2)) for _ in range(27)]; y = [XA.Fr(rg.randint(-2, 2)) for _ in range(27)]
x2 = A.square(x)
check("exceptional_albert", "Jordan identity (x^2 y) x = x^2 (y x) and adjoint identity (x#)# = N(x) x on a random pair",
      A.jordan(A.jordan(x2, y), x) == A.jordan(x2, A.jordan(y, x)) and A.sharp(A.sharp(x)) == [A.norm(x) * v for v in x], "%.1f s" % (_t.time() - _t0))

# ΩGEOMETRIA: numpy, scipy, sympy
need = missing(["numpy", "scipy", "sympy"])
if need:
    print("INSTRUMENT SKIPPED omegageometria | needs " + ", ".join(need) + " (pip install numpy scipy sympy)")
    results.append({"instrument": "omegageometria", "skipped": need})
else:
    import omegageometria as G
    poly = lambda n: [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]
    check("omegageometria", "a regular pentagon has order 5", G.symmetry(poly(5))[0] == 5, G.symmetry(poly(5)))
    check("omegageometria", "a regular heptagon has order 7 and is outside (needs Q(zeta7))", G.symmetry(poly(7)) == (7, "outside (needs Q(zeta7))"), G.symmetry(poly(7)))
    r = G.identify([1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89])
    check("omegageometria", "Fibonacci numbers: unique least recurrence x^2 - x - 1, derived", r["status"] == "unique" and r["poly"] == "x**2 - x - 1" and r["level"].startswith("derived"), r)
    check("omegageometria", "binary necklaces of length 6: 14 (13 up to reflection)", (G.burnside(6), G.burnside(6, dihedral=True)) == (14, 13))
    check("omegageometria", "distances 1, 2, 3, 3, 5, 6 come from the points 0, 1, 3, 6", G.turnpike([1, 2, 3, 3, 5, 6]) == [(0, 1, 3, 6)], G.turnpike([1, 2, 3, 3, 5, 6]))
check("omegacompletion", "partition audit", X.generator_audit()["counts"] == [3888,324,36,6])
check("omegacompletion", "pooled record", X.observation_profile([0,4,8])["pooled_alphabet"] == 3)
check("omegacompletion", "full-state costs", [X.broadcast_plan(i)["alphabet"] for i in range(1,13)] == [9,9,9,12,12,17,17,17,27,27,27,81])
for label, fn in [("empty schedule", lambda: X.observation_profile([])),
                  ("invalid count", lambda: X.broadcast_plan(True))]:
    try:
        fn()
    except ValueError:
        check("omegacompletion", label, True)
    else:
        check("omegacompletion", label, False)
check("omegacompletion", "fourth observer", [X.fourth_observer(m)["four_lower_bound"] for m in (3, 9, 27, 49)] == [9, 12, 30, 49] and X.fourth_observer(9)["four_exact"] == 12 and X.fourth_observer(63)["four_exact"] is None)
check("omegacompletion", "one same-or-different comparison finds A among its unit multiples", all([u for u in range(1, 3**k) if u % 3 and X.same_or_different(u, k)] == [1] for k in (1, 2, 3, 4)))
for m in (15, 21, 27, 33, 39, 45, 51, 57):
    rows = [(X.fourth_label(m,a,b), (a,b,(a+b)%m,(a+2*b)%m)) for a in range(m) for b in range(m)]
    check("omegacompletion", "four observers mod %d" % m,
          len({c for c,r in rows}) == X.fourth_observer(m)["four_exact"] == m+3
          and all(len({(c,r[t]) for c,r in rows}) == m*m for t in range(4)))
print(json.dumps({"instrument_tests": len([r for r in results if "ok" in r]), "failed": failed,
                  "skipped": [r["instrument"] for r in results if "skipped" in r]}))
sys.exit(1 if failed else 0)
