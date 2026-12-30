"""instruments_selftest.py -- readiness tests of the mathematical instruments in the PenTOME package (CB-924).

omegacompletion  (standard library)          ΩCOMPLETION measurement profile v0.2 (CB-893): information resolution in
                                              trits, frozen frames and fibres, coverage, the structural spectrum of a law.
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
print(json.dumps({"instrument_tests": len([r for r in results if "ok" in r]), "failed": failed,
                  "skipped": [r["instrument"] for r in results if "skipped" in r]}))
sys.exit(1 if failed else 0)
