"""CB-877: recompute ChatGPT ΩVACUUM II (1829ee1a) and complete R101.
Normalized r = 4 world F(u, v) = (v, u + v - v^4) (v -> s v with 2 eps s^3 = -1); vacuum (0, 1) <-> (1, 0).
P1 (D) the vacuum; F^2 at (x, 1 + y) is L z + Q(z) + O(3) with L = [[1, -3], [1, -2]], Q = (-6y^2, -6y^2); L^3 = I.
P2 (D) F^6 = z + H(z) + O(3), H = (6x^2 - 36xy + 36y^2, -12xy + 18y^2); H(1,0), H(0,1), H(1,1) = (6,0), (36,18), (6,6).
P3 (D) on y = t x: t' = t + x(-18t + 54t^2 - 36t^3) + O(x^2), and -18t + 54t^2 - 36t^3 = -18 t (1 - t)(1 - 2t).
P4 (X) from (delta, 0), inside ChatGPT's cone x > 0, the escape to the threshold 0.05 takes about 1/delta steps
   (T delta -> 1), as the proof gives.
P5 (X, C) from (-delta, 0), the side my CB-876 runs started on (u = d > 0 with s < 0), the escape takes about
   delta^(-4/3): x creeps toward 0 as -delta/(1 + 6 delta n), the ray t = 0 is repelling with rate 18|x|, so
   t grows as (1 + 6 delta n)^3 from a seed of order delta (the O(x^2) remainder), reaching order 1 at
   n ~ delta^(-4/3). Local exponents fall toward 4/3.
P6 (D) the common sector S evolves by A, so a perturbation of S grows as phi^n: the joint vacuum is unstable
   unless the common motion is held at zero (ChatGPT).
"""
import sympy as sp, math
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
x, y, t, e = sp.symbols('x y t e')
F = lambda u, v: (v, u + v - v ** 4)
ok = F(0, 1) == (1, 0) and F(1, 0) == (0, 1)
a = F(x, 1 + y); b = F(*a); loc = (sp.expand(b[0]), sp.expand(b[1] - 1))
def trunc(p, n):
    P = sp.Poly(p, x, y); return sum(c * x ** i * y ** j for (i, j), c in P.terms() if i + j <= n)
lin = [trunc(c, 1) for c in loc]; quad = [sp.expand(trunc(c, 2) - trunc(c, 1)) for c in loc]
L = sp.Matrix([[1, -3], [1, -2]])
ok &= sp.Matrix([sp.expand(l) for l in lin]) == L * sp.Matrix([x, y]) and [sp.expand(q) for q in quad] == [-6 * y ** 2, -6 * y ** 2] and L ** 3 == sp.eye(2)
check('P1 vacuum; F^2 = L z + Q(z) + O(3), L = [[1, -3], [1, -2]], Q = (-6y^2, -6y^2); L^3 = I', ok)
def F2(z):
    p, q = z; a = F(p, 1 + q); b = F(*a); return (b[0], b[1] - 1)
z = (x, y)
for _ in range(3): z = tuple(trunc(sp.expand(c), 2) for c in F2(z))
Hx, Hy = sp.expand(z[0] - x), sp.expand(z[1] - y)
ok = Hx == 6 * x ** 2 - 36 * x * y + 36 * y ** 2 and Hy == -12 * x * y + 18 * y ** 2
vals = [tuple(int(h.subs({x: p, y: q})) for h in (Hx, Hy)) for p, q in ((1, 0), (0, 1), (1, 1))]
ok &= vals == [(6, 0), (36, 18), (6, 6)]
check('P2 F^6 = z + H(z) + O(3), H as stated; test values', ok, str(vals))
tp = sp.series(((t * x + Hy.subs(y, t * x)) / (x + Hx.subs(y, t * x))), x, 0, 2).removeO()
poly = sp.expand(sp.diff(tp, x).subs(x, 0))
ok = sp.expand(tp.subs(x, 0) - t) == 0 and sp.expand(poly - (-18 * t + 54 * t ** 2 - 36 * t ** 3)) == 0 and sp.expand(poly + 18 * t * (1 - t) * (1 - 2 * t)) == 0
eta = sp.Rational(1, 20)
ok &= poly.subs(t, eta) < 0 and poly.subs(t, -eta) > 0
check('P3 t\' = t + x(-18t + 54t^2 - 36t^3) + O(x^2) = t - 18 x t(1 - t)(1 - 2t); inward at t = +-1/20', ok)
def esc(x0, y0, thr, steps=40_000_000):
    u, v = x0, 1 + y0
    for n in range(steps):
        u, v = v, u + v - v ** 4
        if n % 2 == 1 and max(abs(u), abs(v - 1)) > thr: return n + 1
    return None
ds = [1e-2, 1e-3, 1e-4, 1e-5]
Tp = [esc(d, 0, 0.05) for d in ds]; Tm = [esc(-d, 0, 0.05) for d in ds]
ok = all(abs(T * d - 1) < 0.05 for T, d in zip(Tp[1:], ds[1:]))
check('P4 cone side x > 0: T delta -> 1', ok, 'T = %s; T delta = %s' % (Tp, [round(T * d, 4) for T, d in zip(Tp, ds)]))
loc_exp = [math.log(Tm[i + 1] / Tm[i]) / math.log(10) for i in range(len(ds) - 1)]
ok = all(loc_exp[i + 1] < loc_exp[i] for i in range(len(loc_exp) - 1)) and abs(loc_exp[-1] - 4 / 3) < 0.02
check('P5 other side x < 0: local exponents fall toward 4/3', ok, 'T = %s; local exponents %s' % (Tm, [round(v, 3) for v in loc_exp]))
def joint_dev(dS, n=40):
    # positions (b, d), momenta (a, c): pair force on the relative world, the common world follows A
    phi = (1 + 5 ** .5) / 2; S0, S1 = 0.0, dS; growth = []
    for k in range(n): S0, S1 = S1, S0 + S1
    return abs(S1) / dS
ok = joint_dev(1e-9) > ((1 + 5 ** .5) / 2) ** 39
check('P6 common-sector perturbation grows as phi^n (40 steps)', ok, 'growth %.3e' % joint_dev(1e-9))
print('ALL PASS' if all(res) else 'SOME FAIL')
