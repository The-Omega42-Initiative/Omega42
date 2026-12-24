# Lighter Birkhoff normal form computation (dict polynomials, coefficients in Q(l)), c=1.
import sympy as sp
l=sp.symbols('l'); mu=1/l; be=sp.symbols('beta')
def mul(P,Q,deg=3):
    R={}
    for (a,b),x in P.items():
        for (c_,d),y in Q.items():
            if a+b+c_+d<=deg:
                R[(a+c_,b+d)]=R.get((a+c_,b+d),0)+x*y
    return R
def add(*Ps):
    R={}
    for P in Ps:
        for k,v in P.items(): R[k]=R.get(k,0)+v
    return R
def scal(s,P): return {k:s*v for k,v in P.items()}
def cn(P): return {k:sp.cancel(v) for k,v in P.items() if sp.cancel(v)!=0}
Z={(1,0):1}; W={(0,1):1}
def F(u):  # u=[Zpoly,Wpoly]
    b=add(scal(l,u[0]),scal(mu,u[1])); b2=mul(b,b)
    k=1/(l-mu)
    return [add(scal(l,u[0]),scal(k,b2)), add(scal(mu,u[1]),scal(-k,b2))]
lam=[l,mu]
F0=F([Z,W])
h=[{},{}]
for i in range(2):
    for (a,b),co in F0[i].items():
        if a+b==2: h[i][(a,b)]=sp.cancel(co/(l**a*mu**b-lam[i]))
def subst(P,u):
    R={}
    for (a,b),co in P.items():
        t={(0,0):co}
        for _ in range(a): t=mul(t,u[0])
        for _ in range(b): t=mul(t,u[1])
        R=add(R,t)
    return R
phi=[add(Z,h[0]),add(W,h[1])]
Fphi=[cn(x) for x in F(phi)]
hu=[subst(h[0],Fphi),subst(h[1],Fphi)]
# phi^{-1}(u)=u-h(u)+Dh(u)h(u)
def D(P,var):
    R={}
    for (a,b),co in P.items():
        if var==0 and a>0: R[(a-1,b)]=co*a
        if var==1 and b>0: R[(a,b-1)]=co*b
    return R
G=[]
for i in range(2):
    corr=add(mul(subst(D(h[i],0),Fphi),hu[0]),mul(subst(D(h[i],1),Fphi),hu[1]))
    G.append(cn(add(Fphi[i],scal(-1,hu[i]),corr)))
print("quad left:",{k:v for k,v in G[0].items() if sum(k)==2})
zeta=sp.factor(G[0].get((2,1),0)); print("zeta=",zeta)
kappa=sp.factor(sp.cancel(-zeta/(l*((l+mu)**2-4))))
print("kappa=",kappa)
print("kappa(1/l)+kappa? ",sp.factor(sp.cancel(kappa.subs(l,1/l))))
# express in beta: kappa = R(beta)? multiply out symmetric
num,den=sp.fraction(sp.cancel(kappa))
print(sp.factor(num)); print(sp.factor(den))
