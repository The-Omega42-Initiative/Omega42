"""locus.py -- the exact near-resonance locus of F_{beta,c} at the fixed point 0, as integer polynomials in beta.
For degree n, the homological operator T_n(h) = h o A - A h on vector-valued homogeneous polynomials of degree n has
eigenvalues lam^a mu^b - lam_i (a + b = n, i = 1, 2), mu = beta - lam = -1/lam. Swapping lam and mu maps (a, b, 1) to
(b, a, 2), so the product over the non-exact eigenvalues is
    R_n(beta) = prod over a + b = n, not exact, of Res_lam(lam^2 - beta lam - 1, lam^a (beta - lam)^b - lam),
exact meaning a = b + 1 with b even (lam mu = -1). (i) det T_2 is computed independently from the 6 x 6 matrix in the
monomial basis and compared with R_2 (ChatGPT's invertibility statement); (ii) R_n is factored for n = 2..8."""
import sympy as sp
beta, lam, a_, b_ = sp.symbols('beta lam a b')
def R(n):
    g = lam ** 2 - beta * lam - 1; out = sp.Integer(1)
    for a in range(n + 1):
        b = n - a
        if a == b + 1 and b % 2 == 0: continue
        out *= sp.resultant(g, sp.expand(lam ** a * (beta - lam) ** b - lam), lam)
    return sp.expand(out)
def detT2():
    x, y = sp.symbols('x y')
    A = sp.Matrix([[0, 1], [1, beta]])
    mons = [x ** 2, x * y, y ** 2]; basis = [(i, m) for i in range(2) for m in mons]
    Ax = A * sp.Matrix([x, y])
    cols = []
    for i, m in basis:
        h = sp.Matrix([m if i == 0 else 0, m if i == 1 else 0])
        img = h.subs({x: Ax[0], y: Ax[1]}, simultaneous=True) - A * h
        col = []
        for k, mm in basis:
            col.append(sp.Poly(sp.expand(img[k]), x, y).coeff_monomial(mm))
        cols.append(col)
    M = sp.Matrix(cols).T
    return sp.factor(M.det())
print('det T_2 (monomial basis, independent) =', detT2())
print('R_2 (resultant form)                  =', sp.factor(R(2)))
for n in range(3, 9):
    print('R_%d = %s' % (n, sp.factor(R(n))))
