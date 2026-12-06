import sympy as s
from itertools import product
V=list(product(range(3),repeat=3)); n=27; L=s.zeros(n)
for i in range(3):
 D=s.zeros(n)
 for j,x in enumerate(V):
  for t in [-1,1]:
   y=list(x);y[i]=(y[i]+t)%3;D[j,V.index(tuple(y))]=t
 L+=D.T*D
E=[]
for a in [0,3,6,9]:
 Q=s.eye(n)
 for b in [0,3,6,9]:
  if a!=b: Q=Q*(L-b*s.eye(n))/(a-b)
 E.append(Q)
q=s.zeros(n,1);q[0]=1;p=s.ones(n,1);p[0]=-26
# p has zero mean; use p=ones + delta instead to exhibit opposite sector rates
p=s.ones(n,1);p[0]=-1
cube=q.applyfunc(lambda x:x**3)
rates=[-(p.T*Q*cube)[0] for Q in E]
print('sector rates',rates,'interaction rate',(p.T*cube)[0])
assert sum(rates)+(p.T*cube)[0]==0
assert min(rates)<0<max(rates)
print('PASS exact energy redistribution and total balance')
