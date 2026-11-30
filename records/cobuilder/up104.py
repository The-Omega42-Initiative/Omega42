import sympy as S
from itertools import product
V=list(product(range(3),repeat=3)); n=len(V)
D=[]
for i in range(3):
 d=S.zeros(n)
 for j,x in enumerate(V):
  for t in (-1,1):
   y=list(x); y[i]=(y[i]+t)%3; d[j,V.index(tuple(y))]=t
 D.append(d)
L=sum((d.T*d for d in D),S.zeros(n))
assert L.eigenvals()=={0:1,3:6,6:12,9:8}
# Local kinetic term -1/2 P_x (G P)_x, symmetric lapse weighting.
# At spike R=1+delta0, choose P=3 on six neighbors, zero elsewhere.
R=S.ones(n,1); R[0]=2; rho=R.multiply_elementwise(R)
e=S.Matrix([sum((d*rho)[x]**2 for d in D) for x in range(n)])
a=S.symbols('alpha', real=True); G=S.eye(n)+a*L
P=e.applyfunc(S.sqrt)
res=e-P.multiply_elementwise(G*P)
print('spectrum',L.eigenvals());print('nonzero doubled residuals',[(i,v) for i,v in enumerate(res) if v])
# Rescale all six momenta by 1/sqrt(1+5 alpha) if L P=5 P on support.
print('LP on support',[(i,(L*P)[i]) for i in range(n) if P[i]])
assert all((L*P)[i]==5*P[i] for i in range(n) if P[i])
# central velocity for unit lapse is -GP; central momentum derivative unchanged.
print('central velocity',-(G*P)[0]);print('central momentum derivative',-2*R[0]*sum((d.T*d*rho)[0] for d in D))
c=S.sqrt(1+5*a); Q=P/c
assert all(S.simplify(v)==0 for v in e-Q.multiply_elementwise(G*Q))
N=S.Matrix(S.symbols('N0:27')); T=sum(N[i] for i in [1,2,3,6,9,18])
J=S.Matrix(n,n,lambda x,y:2*R[y]*sum((d*rho)[x]*d[x,y] for d in D))
Pd=-J.T*N
assert S.expand(Pd[0]+12*T)==0
h0dot=S.simplify(-Pd[0]*(G*Q)[0]/2)
assert S.simplify(h0dot+108*a*T/c)==0
print('central constraint derivative:',h0dot)
