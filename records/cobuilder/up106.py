import sympy as s
from itertools import combinations
q=s.symbols('q0:4'); p=s.symbols('p0:4'); g=s.symbols('gamma'); lam=[0,3,6,9]
h=[(p[i]**2+(1+lam[i])*q[i]**2)/2 for i in range(4)]
F=[h[i]+g*h[i]*sum(h[j] for j in range(4) if j!=i)/2 for i in range(4)]
H=sum(F)
def pb(a,b): return s.expand(sum(s.diff(a,q[i])*s.diff(b,p[i])-s.diff(a,p[i])*s.diff(b,q[i]) for i in range(4)))
for i,j in combinations(range(4),2): assert pb(F[i],F[j])==0
for i in range(4):
 assert pb(h[i],H)==0
 k=1+g*sum(h[j] for j in range(4) if j!=i)
 assert s.expand(pb(q[i],H)-k*p[i])==0
 assert s.expand(pb(p[i],H)+k*(1+lam[i])*q[i])==0
print('PASS: 6 commuting constraint pairs, 4 conserved energies, 8 Hamilton equations (one mode per sector)')
