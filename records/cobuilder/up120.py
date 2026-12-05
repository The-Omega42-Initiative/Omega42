import sympy as s
from itertools import product
V=list(product(range(3),repeat=3)); n=27
I=s.eye(n); Z=s.zeros(n)
K=s.Matrix(n,n,lambda i,j: 7 if i==j else -1 if sum(a!=b for a,b in zip(V[i],V[j]))==1 else 0)
e=s.Rational(1,2); B=2*I-e**2*K
M=B.row_join(-I).col_join(I.row_join(Z))
J=Z.row_join(I).col_join((-I).row_join(Z))
G=I.row_join(-B/2).col_join((-B/2).row_join(I))
assert M.T*J*M==J
assert M.T*G*M==G
assert K.eigenvals()=={1:1,4:6,7:12,10:8}
assert all(abs(2-e**2*k)<2 for k in [1,4,7,10])
a=s.zeros(n,1); a[0]=1; b=s.zeros(n,1)
for step in range(1,4):
 a,b=B*a-b,a
 for j,v in enumerate(V):
  d=sum(x!=0 for x in v)
  if d>step: assert a[j]==0
  if d==step: assert a[j]==s.factorial(d)*e**(2*d)
# Rational trace of finite-order real 2x2 determinant-one block must be integer.
# For common 24 closure, each trace 2-e^2*k belongs to real cyclotomic traces.
# Exact gcd of Chebyshev trace polynomials for all four modes.
x=s.symbols('x'); polys=[s.Poly(s.chebyshevt(24,1-k*x/2)-1,x) for k in [1,4,7,10]]
g=polys[0]
for p in polys[1:]: g=s.gcd(g,p)
assert g.monic().as_expr()==x
print('PASS: symplecticity, energy conservation, stability, finite propagation; common 24-closure trace gcd =',g.monic().as_expr())
