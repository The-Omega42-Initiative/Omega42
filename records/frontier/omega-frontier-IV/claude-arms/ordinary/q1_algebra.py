# Q1: det T2 and R3 for H(a,b)=(b,-a+beta b + ...), linear part A=[[0,1],[-1,beta]]
import sympy as sp
from itertools import product
be,x,y=sp.symbols('beta x y')
A=sp.Matrix([[0,1],[-1,be]])
def Tmat(n):
    mons=[x**i*y**(n-i) for i in range(n,-1,-1)]
    basis=[]
    for comp in range(2):
        for m in mons:
            v=[0,0]; v[comp]=m; basis.append(sp.Matrix(v))
    Ax=A*sp.Matrix([x,y])
    cols=[]
    for h in basis:
        hA=h.subs({x:Ax[0],y:Ax[1]},simultaneous=True)
        img=sp.expand(hA-A*h)
        col=[]
        for comp in range(2):
            P=sp.Poly(img[comp],x,y)
            for m in mons:
                col.append(P.coeff_monomial(m))
        cols.append(col)
    return sp.Matrix(cols).T
T2=Tmat(2); d2=sp.factor(T2.det()); print("det T2 =",d2, "=", sp.expand(d2))
T3=Tmat(3); d3=sp.factor(T3.det()); print("det T3 =",d3)
# R3 via eigenvalues lam,mu symbolic: product over nonresonant
l=sp.symbols('l'); mu=1/l
prod=1
for a in range(3,-1,-1):
    b=3-a
    for li in (l,mu):
        ev=sp.simplify(l**a*mu**b-li)
        if ev==0: continue
        prod*=ev
prod=sp.simplify(prod)
# express symmetric in l+1/l = beta
num=sp.together(prod)
# substitute numerically check against candidate
cand=be**2*(4-be**2)**3
for t in [3,5,sp.Rational(7,2)]:
    lv=sp.nsolve(l**2-t*l+1,l,5) if False else (t+sp.sqrt(t**2-4))/2
    print(t, sp.N(prod.subs(l,lv)), sp.N(cand.subs(be,t)))
print("R3 candidate:", sp.expand(cand))
# eigenvalue product check for det T2
p2=1
for a in range(2,-1,-1):
    for li in (l,mu): p2*=(l**a*mu**(2-a)-li)
lv=(sp.Rational(5)+sp.sqrt(21))/2
print("T2 eig product at beta=5:",sp.N(p2.subs(l,lv)), sp.N(d2.subs(be,5)))
