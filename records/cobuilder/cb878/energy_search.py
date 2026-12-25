"""CB-878: is there a polynomial energy on the relational quotient? (ChatGPT ΩVACUUM III, proposed next study)
Relative world F(u, v) = (v, u + v + 2 eps v^r) over Q, eps = 1 (any nonzero eps is conjugate over R, and the
equations are linear in the coefficients).
E1 (D) for eps = 0 (the native law), the invariants and anti-invariants of degree <= 4 are spanned by
   Q = v^2 - uv - u^2 (anti-invariant) and Q^2 (invariant): the search finds them (control).
E2 (D) for r = 4 and r = 6, no nonconstant polynomial I of degree <= 10 satisfies I(F(x)) = I(x) or
   I(F(x)) = -I(x): no polynomial energy on the quotient at those degrees.
"""
import sympy as sp, itertools
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
u, v = sp.symbols('u v')
def search(eps, r, deg, sign):
    mons = [u ** i * v ** j for i in range(deg + 1) for j in range(deg + 1 - i) if i + j >= 1]
    cs = sp.symbols('c0:%d' % len(mons)); I = sum(c * mm for c, mm in zip(cs, mons))
    Fu, Fv = v, u + v + 2 * eps * v ** r
    expr = sp.expand(I.subs({u: Fu, v: Fv}, simultaneous=True) - sign * I)
    eqs = sp.Poly(expr, u, v).coeffs()
    M = sp.Matrix([[sp.diff(e, c) for c in cs] for e in eqs])
    ns = M.nullspace()
    return [sp.factor(sum(c * mm for c, mm in zip(vec, mons))) for vec in ns]
inv0 = search(0, 1, 4, 1); anti0 = search(0, 1, 4, -1)
Q = v ** 2 - u * v - u ** 2
ok = len(anti0) == 1 and sp.simplify(anti0[0] / Q).is_number and len(inv0) == 1 and sp.simplify(inv0[0] / Q ** 2).is_number
check('E1 native control: anti-invariant Q and invariant Q^2 found at degree <= 4', ok, 'invariants %s; anti-invariants %s' % (inv0, anti0))
ok = True; note = []
for r in (4, 6):
    for sign in (1, -1):
        sol = search(1, r, 10, sign); ok &= sol == []; note.append('r=%d sign=%+d: %d' % (r, sign, len(sol)))
check('E2 no polynomial invariant or anti-invariant of degree <= 10 for r = 4, 6', ok, ', '.join(note))
print('ALL PASS' if all(res) else 'SOME FAIL')
