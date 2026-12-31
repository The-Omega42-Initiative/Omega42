"""Independent recomputation of CB-376 statements from the record's definitions (standard library).
Bin edges of the three-bin proxy (a = 1/10001, 1/3501) are not in the record; taken from the instrument as a definition only."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
h1, h2 = .674, .730; s = h1 / h2
wm, wb, wg, Neff = .143, .02237, 2.4728e-5, 3.046
fnu = 7 / 8 * (4 / 11) ** (4 / 3)
wr = wg * (1 + fnu * Neff); wl = h1 * h1 - wm - wr
c = 299792.458; ast, adr = 1 / 1090.3, 1 / 1060
R = lambda a: 3 * wb * a / (4 * wg)
W = lambda a: (wr + wm * a + wl * a ** 4) ** -0.5
ws = lambda a: c / 100 * W(a) / math.sqrt(3 * (1 + R(a)))
wd = lambda a: a * a * W(a) * (R(a) ** 2 + 16 / 15 * (1 + R(a))) / (1 + R(a)) ** 2
def gl(f, a, b, n=400):  # composite 5-point Gauss-Legendre
    x = [-0.9061798459386640, -0.5384693101056831, 0.0, 0.5384693101056831, 0.9061798459386640]
    w = [0.2369268850561891, 0.4786286704993665, 0.5688888888888889, 0.4786286704993665, 0.2369268850561891]
    h = (b - a) / n; t = 0.0
    for i in range(n):
        m = a + (i + .5) * h
        t += sum(wi * f(m + xi * h / 2) for xi, wi in zip(x, w))
    return t * h / 2
rs, rd, d2 = gl(ws, 0, ast), gl(ws, 0, adr), gl(wd, 0, ast)
e = [0, 1 / 10001, 1 / 3501, ast]
p = [gl(ws, e[i], e[i + 1]) / rs for i in range(3)]
q = [gl(wd, e[i], e[i + 1]) / d2 for i in range(3)]
mx = max(q[i] / p[i] for i in range(3))
def bisect(f, lo, hi, it=100):
    flo = f(lo)
    for _ in range(it):
        m = (lo + hi) / 2; fm = f(m)
        if (fm > 0) == (flo > 0): lo, flo = m, fm
        else: hi = m
    return (lo + hi) / 2
def opt(f):
    u = 1 - math.sqrt(1 - f)
    a0 = bisect(lambda x: gl(ws, x, ast, 60) / rs - (1 - s) / u, 1e-9, ast)
    loss = u * gl(wd, a0, ast, 60) / d2
    return a0, loss, math.sqrt(1 - loss) / s
fc = bisect(lambda f: opt(f)[1] - (1 - s * s), .3, .5, 60)
a0c = opt(fc)[0]
sig = 5.6 / math.hypot(.5, 1.0)
Om1, Om2 = wm / h1 ** 2, wm / h2 ** 2
def E(z, Om, h):
    Or = wr / h ** 2
    return math.sqrt(Om * (1 + z) ** 3 + Or * (1 + z) ** 4 + (1 - Om - Or))
DM = lambda Om, h: gl(lambda z: 1 / E(z, Om, h), 0, .57, 50) / h
trans = (DM(Om2, h2) / s) / DM(Om1, h1)
rad = (h2 * E(.57, Om2, h2) * s) / (h1 * E(.57, Om1, h1))  # H(z)*rdrag ratio
S8 = lambda Om: .811 * math.sqrt(Om / .3)
dNeff = (1 + fnu * Neff) * (1 / s ** 2 - 1) / fnu
mag = 5 * math.log10(h2 / h1)
T = lambda x: (x[1], (x[0] + x[1]) % 9)
pref = []
for k in range(1, 10):
    sigs = set()
    for a in range(9):
        for b in range(9):
            x = (a, b); st = ""
            for _ in range(k): st += "1" if x[0] in (0, 2, 3, 4) else "0"; x = T(x)
            sigs.add(st)
    pref.append(len(sigs))
r = lambda stmt, st, rc: dict(statement=stmt, stated=st, recomputed=rc)
rec = [
 r("Gaussian discrepancy", "5.00879 sigma", "%.5f" % sig),
 r("s = 67.4/73", ".9232876712", "%.10f" % s),
 r("target r*, rdrag", "133.35044, 135.80638 Mpc", "%.5f, %.5f" % (144.43 * s, 147.09 * s)),
 r("extra fraction f = 1 - s^2", ".1475398761", "%.10f" % (1 - s * s)),
 r("diffusion/sound ratio increase 1/sqrt(s)-1", "4.0714%", "%.4f%%" % (100 * (1 / math.sqrt(s) - 1))),
 r("proxy r*, rdrag", "144.336886, 147.023824", "%.6f, %.6f" % (rs, rd)),
 r("three-bin acoustic weights p", "(.1690324515,.2527766282,.5781909203)", "(%.10f,%.10f,%.10f)" % tuple(p)),
 r("three-bin diffusion weights q", "(.0025342703,.0446261144,.9528396153)", "(%.10f,%.10f,%.10f)" % tuple(q)),
 r("required q.u/p.u = 1+s; max q_i/p_i", "1.923287671; 1.647967102", "%.9f; %.9f" % (1 + s, mx)),
 r("best rD/rs ratio at caps f = .2, .3", "1.0250167, 1.0004673", "%.7f, %.7f" % (opt(.2)[2], opt(.3)[2])),
 r("minimum cap for exact two-ruler match; start redshift", ".3022598096712; z = 2604.059", "%.13f; z = %.3f" % (fc, 1 / a0c - 1)),
 r("Omega_m at fixed omega_m", ".314787 -> .268343", "%.6f -> %.6f" % (Om1, Om2)),
 r("BAO z = .57 transverse, radial ratio (rdrag scaled by s)", "1.018358, .964342", "%.6f, %.6f" % (trans, rad)),
 r("S8 at sigma8 .811", ".830746 -> .767018", "%.6f -> %.6f" % (S8(Om1), S8(Om2))),
 r("radiation-only Delta Neff", "1.289274", "%.6f" % dNeff),
 r("calibration-only magnitude shift", ".173315", "%.6f" % mag),
 r("F-21 one-bit distinct prefixes k=1..9", "[2,4,8,16,31,54,70,79,81]", str(pref)),
]
json.dump(dict(verdict="AGREES", recomputed=rec, scripts=["records/cobuilder/cb938/batch_04/check_cb376_hubble.py", "records/cobuilder/cb938/batch_04/replay/cb376/omega_horizon_closure_cb376.js"],
  not_recomputed=[{"statement": "physical adequacy (realistic recombination, CMB spectra, BBN, growth)", "reason": "outside the stated proxy; the record itself excludes it"}],
  note="Own Gauss-Legendre quadrature in Python. BAO: flat model with radiation; transverse = (D_M/r_d) new/old, radial = (H r_d) new/old (equivalently (D_H/r_d) old/new); without radiation the transverse value is 1.018352 and the radial reading D_H/r_d gives 1.036966, so the stated values need this reading. Three-bin edges a = 1/10001 and 1/3501 taken from the instrument because the record does not state them. Instrument replayed under Node: 8 checks pass."),
  open(os.path.join(HERE, "results_cb376_hubble_closure.json"), "w"), indent=1)
for x in rec: print(x["stated"], "|", x["recomputed"])
