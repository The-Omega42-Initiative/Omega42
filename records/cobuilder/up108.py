from itertools import product
from fractions import Fraction as F
V=list(product(range(3),repeat=3)); n=len(V)
# Native translation invariance and antipodal symmetry of two independent quartics.
def U(q): return sum(x**4 for x in q)
def W(q): return sum((q[i]-q[j])**4 for i in range(n) for j in range(i+1,n))
a=[1]+[0]*26;b=[1]*27
assert (U(a),W(a),U(b),W(b))==(1,26,27,0)
for t in V:
 p=[V.index(tuple((x[i]+t[i])%3 for i in range(3))) for x in V]
 for q in (a,b,list(range(27))):
  z=[q[i] for i in p]; assert U(z)==U(q) and W(z)==W(q)
  assert U([-x for x in q])==U(q) and W([-x for x in q])==W(q)
# Pointwise separable homogeneous quartic: translation forces all coefficients equal.
# Exact zero interaction-rate witness: q=(1,2,0,...), p=(8,-1,0,...).
q=[1,2]+[0]*25;p=[8,-1]+[0]*25;c=[x**3 for x in q]
assert sum(x*y for x,y in zip(p,c))==0
r0=-F(sum(p)*sum(c),27);assert r0==F(-7,3)
print('PASS: independent quartic witnesses; 27 translations; zero interaction flux; homogeneous sector rate',r0)
