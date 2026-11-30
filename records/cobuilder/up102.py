import sympy as S
from itertools import product
V=list(product(range(3),repeat=3)); n=27
D=[]
for i in range(3):
 d=S.zeros(n)
 for j,x in enumerate(V):
  for t in [-1,1]:
   y=list(x); y[i]=(y[i]+t)%3; d[j,V.index(tuple(y))]=t
 D.append(d)
R=S.ones(n,1);R[0]=2
rho=R.multiply_elementwise(R)
P=S.Matrix([S.sqrt(sum((d*rho)[x]**2 for d in D)) for x in range(n)])
N=S.Matrix(S.symbols('N0:27'))
J=S.Matrix(n,n,lambda x,y:2*R[y]*sum((d*rho)[x]*d[x,y] for d in D))
assert S.diag(*P)*J.T-J*S.diag(*P)==S.zeros(n)
Rd=-N.multiply_elementwise(P); Pd=-J.T*N
rhod=2*R.multiply_elementwise(Rd)
assert all((d*rho)[0]==0 for d in D) and P[0]==0
hdd=S.expand(-Pd[0]**2+sum((d*rhod)[0]**2 for d in D))
a=[1,3,9];b=[2,6,18]
expected=36*sum((N[i]-N[j])**2 for i,j in zip(a,b))-144*sum(N[i] for i in a+b)**2
assert S.expand(hdd-expected)==0
print('Pdot0:',Pd[0]);print('Hdd0:',S.factor(hdd));print('unit lapse:',hdd.subs(dict.fromkeys(N,1)))
assert hdd.subs(dict.fromkeys(N,1))==-5184
print('PASS: for nonnegative lapse with positive neighbor sum T, Hdd0 <= -108*T**2 < 0')
