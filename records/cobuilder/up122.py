import sympy as s
q,p,g=s.symbols('q p g',real=True)
c=(s.sqrt(6)+s.sqrt(2))/4; a=(s.sqrt(6)-s.sqrt(2))/4
Q=c*q-a*(p+g*q**3); P=a*q+c*(p+g*q**3)-g*Q**3
assert s.simplify(s.det(s.Matrix([Q,P]).jacobian([q,p])))==1
assert s.expand(Q.subs({q:-q,p:-p},simultaneous=True)+Q)==0
assert s.expand(P.subs({q:-q,p:-p},simultaneous=True)+P)==0
assert s.simplify(s.expand(Q**2+(P+g*Q**3)**2-q**2-(p+g*q**3)**2))==0
assert s.simplify(Q.subs({q:1,p:0,g:1})-s.sqrt(2)/2)==0
# Spatial shear gradient of quartic edge potential, exact on 27 sites.
from itertools import product
V=list(product(range(3),repeat=3)); edges=[(i,j) for i in range(27) for j in range(i+1,27) if sum(a!=b for a,b in zip(V[i],V[j]))==1]
assert len(edges)==81
x=[0]*27;x[0]=1; grad=[0]*27
for i,j in edges:
 d=(x[i]-x[j])**3;grad[i]+=d;grad[j]-=d
assert grad[0]==6 and grad.count(-1)==6 and grad.count(0)==20
print('PASS: scalar symplecticity, oddness, invariant, nonlinear witness; 81 edges and exact local shear witness')
