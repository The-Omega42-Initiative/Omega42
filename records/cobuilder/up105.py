import sympy as s
from itertools import product
V=list(product(range(3),repeat=3)); n=len(V)
L=s.zeros(n)
for i in range(3):
 D=s.zeros(n)
 for j,x in enumerate(V):
  for t in (-1,1):
   y=list(x);y[i]=(y[i]+t)%3;D[j,V.index(tuple(y))]=t
 L+=D.T*D
assert L.eigenvals()=={0:1,3:6,6:12,9:8}
E=[]
for a in (0,3,6,9):
 Q=s.eye(n)
 for b in (0,3,6,9):
  if a!=b: Q=Q*(L-b*s.eye(n))/(a-b)
 E.append(Q)
for i,Q in enumerate(E):
 assert Q.T==Q and Q*Q==Q and L*Q==(0,3,6,9)[i]*Q
 for j,B in enumerate(E):
  if i!=j: assert Q*B==s.zeros(n)
assert sum(E,s.zeros(n))==s.eye(n)
v=s.Matrix([1 if x[0]==0 else -1 if x[0]==1 else 0 for x in V]);assert L*v==3*v
# q=v cos(2t), p=-2v sin(2t), K=I+L
assert (s.eye(n)+L)*v==4*v
print('PASS: four exact orthogonal spectral projectors; nonstationary mode frequency 2; commuting sector energies by orthogonality')
