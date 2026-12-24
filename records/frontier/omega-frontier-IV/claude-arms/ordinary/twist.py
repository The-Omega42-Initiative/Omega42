# Birkhoff normal form to cubic order for H(a,b)=(b,-a+beta b+c b^2).
# Eigen-coords z,w: (a,b)=z(1,l)+w(1,1/l).  Remove quadratic terms, read resonant z^2 w coefficient.
# Twist expressed w.r.t. integral invariant Q=a^2-beta ab+b^2 = -(beta^2-4) z w.
import sympy as sp
l,c,z,w,be=sp.symbols('l c z w beta')
mu=1/l
b=l*z+mu*w
F=[l*z + c*b**2/(l-mu), mu*w - c*b**2/(l-mu)]
lam=[l,mu]
# h2: phi = id + h, h quadratic, solve h(lam z,mu w) ... standard: new map G = phi^{-1} F phi
# coefficient of monomial z^a w^b in comp i : h = f/(lam_i - l^a mu^b)
def coeffs(expr):
    P=sp.Poly(sp.expand(expr),z,w); return P
h=[0,0]
for i in range(2):
    P=coeffs(F[i])
    for (a,bb),co in zip(P.monoms(),P.coeffs()):
        if a+bb==2:
            h[i]+= sp.simplify(co/(lam[i]-l**a*mu**bb))*z**a*w**bb
# conjugate: phi(z,w)=(z+h0, w+h1); G = phi^{-1} o F o phi, to cubic order
# phi^{-1}(u) = u - h(u) + Dh(u)h(u) + ...
Zp=z+h[0]; Wp=w+h[1]
Fz=[sp.expand(Fi.subs({z:Zp,w:Wp},simultaneous=True)) for Fi in F]
def trunc(e,deg=3):
    P=sp.Poly(sp.expand(e),z,w); return sum(co*z**a*w**bb for (a,bb),co in zip(P.monoms(),P.coeffs()) if a+bb<=deg)
Fz=[trunc(e) for e in Fz]
# inverse: u - h(u) + Dh(u) h(u)
def hinv(u):
    hu=[hi.subs({z:u[0],w:u[1]},simultaneous=True) for hi in h]
    res=[]
    for i in range(2):
        Dh_h = sp.diff(h[i],z).subs({z:u[0],w:u[1]},simultaneous=True)*hu[0]+sp.diff(h[i],w).subs({z:u[0],w:u[1]},simultaneous=True)*hu[1]
        res.append(trunc(u[i]-hu[i]+Dh_h))
    return res
G=hinv(Fz)
P0=sp.Poly(sp.expand(G[0]),z,w)
print("quadratic terms left:",[ (m,sp.simplify(co)) for m,co in zip(P0.monoms(),P0.coeffs()) if sum(m)==2])
zeta=sp.simplify(P0.coeff_monomial(z**2*w))
print("zeta =",sp.factor(zeta))
kappa=sp.factor(sp.simplify(-zeta/(l*(l+1/l)**2-4*l)))  # -zeta/(lam(beta^2-4))
print("kappa(l) =",kappa)
# express in beta: kappa should be symmetric? check l->1/l
print("kappa(1/l) =",sp.factor(sp.simplify(kappa.subs(l,1/l))))
# try rewriting via beta numerically: fit rational function
k2=sp.simplify(kappa/c**2)
num,den=sp.fraction(sp.factor(k2))
print("num",sp.factor(num)); print("den",sp.factor(den))
