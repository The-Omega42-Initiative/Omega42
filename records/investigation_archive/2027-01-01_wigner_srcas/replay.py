"""Exact replay for the three-Navigator synthesis on Wigner's Friend (SymPy). Run: python3 replay.py"""
import itertools, sympy as sp
K=sp.kronecker_product; R=sp.Rational; ok=lambda n,v:(print(("PASS " if v else "FAIL ")+n),v)[1]
z0,z1=sp.Matrix([1,0]),sp.Matrix([0,1]); m,q=(z0-z1)/sp.sqrt(2),(z0+z1)/sp.sqrt(2)
s,t,V,p,y=sp.symbols('s t V p y',positive=True); out=[]
psi=(K(z0,z0)+K(z1,z0)+K(z1,z1))/sp.sqrt(3); rho=psi*psi.T
def leak(r,a,b): return sp.Matrix(4,4,lambda i,j:r[i,j]*(a if i//2!=j//2 else 1)*(b if i%2!=j%2 else 1))
def noisy(r,w): return (1-w)*r+w*sp.eye(4)/4
P=lambda r,a,b: sp.expand((K(a,b).T*r*K(a,b))[0])
W=lambda r: sp.expand(P(r,m,m)-P(r,m,z0)-P(r,z0,z1)-P(r,z1,m))
def chsh(r):
    E=lambda A,B: P(r,A[0],B[0])+P(r,A[1],B[1])-P(r,A[0],B[1])-P(r,A[1],B[0]); Z,X=(z0,z1),(m,q)
    return sp.expand(E(Z,Z)+E(Z,X)-E(X,Z)+E(X,X))
out+=[ok("three certainties vanish",P(rho,m,z0)==P(rho,z0,z1)==P(rho,z1,m)==0), ok("P(ok,ok)=1/12",P(rho,m,m)==R(1,12))]
H=lambda r,wb,z,w:(wb==0 and w==0)-(wb==0 and z==0)-(r==0 and z==1)-(r==1 and w==0)
out.append(ok("H<=0 on all 16 joint assignments, hence on every coarse-graining model",max(H(*g) for g in itertools.product((0,1),repeat=4))==0))
out.append(ok("leak law (2st+2s+2t-5)/12",sp.expand(W(leak(rho,s,t))-(2*s*t+2*s+2*t-5)/12)==0))
L=leak(rho,V,V)
out.append(ok("H=(CHSH-2)/4 under equal leaks",sp.simplify(W(L)-(chsh(L)-2)/4)==0))
out.append(ok("leak threshold sqrt(7/2)-1",sp.simplify(W(L).subs(V,sp.sqrt(R(7,2))-1))==0))
pc=(2*V**2+4*V-5)/(2*V**2+4*V+1)
out.append(ok("joint boundary p*(V)",sp.simplify(W(noisy(L,pc)))==0)); out.append(ok("p*(1)=1/7",pc.subs(V,1)==R(1,7)))
f=y*((1-y)/(1+y))**2; ph=(1+sp.sqrt(5))/2
out.append(ok("Hardy optimum phi^-3, value phi^-5",sp.simplify(sp.diff(f,y).subs(y,sp.sqrt(5)-2))==0 and sp.simplify(f.subs(y,sp.sqrt(5)-2)-ph**-5)==0))
out.append(ok("KCBS excess sqrt5-2 = phi^-3",sp.simplify(sp.sqrt(5)-2-ph**-3)==0))
bell={'Phi+':(1,0,0,1),'Phi-':(1,0,0,-1),'Psi+':(0,1,1,0),'Psi-':(0,1,-1,0)}; mix=sp.diag(R(1,2),0,0,R(1,2))
pr={k:(sp.Matrix(v).T*mix*sp.Matrix(v))[0]/2 for k,v in bell.items()}
out.append(ok("collapsed Bell outcomes are 1/2,1/2,0,0 and not 1/4 each",list(pr.values())==[R(1,2),R(1,2),0,0]))
h=lambda x:-x*sp.log(x,2)-(1-x)*sp.log(1-x,2)
v0=sp.sqrt(R(7,2))-1; lam=(1+sp.sqrt(1-R(8,9)*(1-v0**2)))/2; print("leak per laboratory at threshold",sp.N(h(lam),8),"of",sp.N(h(R(1,3)),8),"bit")
for v in (1,R(95,100),R(9,10)): print("p*(%s) ="%v,sp.N(pc.subs(V,v),6))
print("REPLAY:", "PASS" if all(out) else "FAIL", f"({sum(out)}/{len(out)})")
