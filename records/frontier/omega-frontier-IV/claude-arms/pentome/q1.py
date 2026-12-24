"""q1.py -- Q1 algebra for the symplectic Henon family H(a,b) = (b, -a + beta b + c b^2).
Adapted from omega-frontier-III/claude-2/locus.py: A = [[0,1],[-1,beta]], lam*mu = +1 (was -1),
exact resonance for component 1: a = b + 1 (any b), component 2: b = a + 1.
(i) det T_2 from the 6x6 monomial matrix; (ii) R_n by resultants (product over non-exact (a,b,i));
(iii) R_3 independently: charpoly of the 8x8 T_3 matrix, x^2 * Q(x), product of nonzero eigenvalues = Q(0)."""
import sympy as sp
beta, lam, X = sp.symbols('beta lam X')
x, y = sp.symbols('x y')
A = sp.Matrix([[0, 1], [-1, beta]])
def Tmat(n):
    mons = [x**(n-k) * y**k for k in range(n+1)]
    basis = [(i, m) for i in range(2) for m in mons]
    Ax = A * sp.Matrix([x, y])
    cols = []
    for i, m in basis:
        h = sp.Matrix([m if i == 0 else 0, m if i == 1 else 0])
        img = h.subs({x: Ax[0], y: Ax[1]}, simultaneous=True) - A * h
        cols.append([sp.Poly(sp.expand(img[k]), x, y).coeff_monomial(mm) for k, mm in basis])
    return sp.Matrix(cols).T
def R(n):
    g = lam**2 - beta*lam + 1; out = sp.Integer(1)
    for a in range(n+1):
        b = n - a
        if a == b + 1: continue          # exact for component 1 (component-2 exact b=a+1 is its conjugate)
        out *= sp.resultant(g, sp.expand(lam**a * (beta - lam)**b - lam), lam)
    return sp.expand(out)
M2 = Tmat(2)
print('det T_2 (6x6 monomial matrix)  =', sp.factor(M2.det()), '  expanded:', sp.expand(M2.det()))
print('R_2 (resultants)               =', sp.factor(R(2)))
M3 = Tmat(3)
cp = sp.Poly(M3.charpoly(X).as_expr(), X)
print('charpoly T_3 lowest terms      :', [ (k, sp.factor(cp.coeff_monomial(X**k))) for k in range(4)])
Q0 = sp.factor(cp.coeff_monomial(X**2))      # det(XI-T) = X^2 Q(X); Q(0) = prod(-e) over 6 = prod(e)
print('R_3 via charpoly (Q(0))        =', Q0, '  expanded:', sp.expand(Q0))
print('R_3 (resultants)               =', sp.factor(R(3)), '  expanded:', sp.expand(R(3)))
for n in range(4, 9):
    print('R_%d = %s' % (n, sp.factor(R(n))))
