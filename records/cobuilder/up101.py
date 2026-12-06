import itertools
import sympy as S
V=list(itertools.product(range(3),repeat=3)); n=27
D=[]
for i in range(3):
 d=S.zeros(n)
 for j,x in enumerate(V):
  for t in (-1,1):
   y=list(x);y[i]=(y[i]+t)%3;d[j,V.index(tuple(y))]=t
 D.append(d)
R=S.ones(n,1);R[0]=2
rho=R.multiply_elementwise(R)
e=[sum((d*rho)[x]**2 for d in D) for x in range(n)]
P=S.Matrix([S.sqrt(x) for x in e]); one=S.ones(n,1)
J=S.Matrix(n,n,lambda x,y:2*R[y]*sum((d*rho)[x]*d[x,y] for d in D))
B=S.diag(*P)*J.T-J*S.diag(*P)
assert B==S.zeros(n)
Rd=-P; Pd=-J.T*one
rhod=2*R.multiply_elementwise(Rd)
Jd=S.Matrix(n,n,lambda x,y:2*sum(d[x,y]*(Rd[y]*(d*rho)[x]+R[y]*(d*rhod)[x]) for d in D))
Bd=S.diag(*Pd)*J.T+S.diag(*P)*Jd.T-Jd*S.diag(*P)-J*S.diag(*Pd)
res=Bd*one
print('Pdot',list(Pd)); print('Bdot rank',Bd.rank());print('H second derivative',list(res))
assert any(res)
# Even varying differentiable lapse with N(0)=1 cannot cancel Bdot N since B(0)=0.
