import sympy as s
from itertools import product
V=list(product(range(3),repeat=3))
rounds=[[(i,j) for i,x in enumerate(V) for j,y in enumerate(V) if x[d]==a and y[d]==b and all(x[k]==y[k] for k in range(3) if k!=d)] for d in range(3) for a,b in [(0,1),(0,2),(1,2)]]
assert all(len(r)==9 and len(set(sum(([i,j] for i,j in r),[])))==18 for r in rounds)
assert len(set(e for r in rounds for e in r))==81
# A uses g=pi/2, B uses theta=pi/4. Initial actions 1,2.
z=s.Matrix([s.sqrt(2),2]); g=s.pi/2
B=s.Matrix([[1,-1],[1,1]])/s.sqrt(2)
def actions(z):return [s.simplify(s.expand_complex(x*s.conjugate(x))/2) for x in z]
def A(z):
 a,b=actions(z);return s.Matrix([s.expand_complex(z[0]*s.exp(-s.I*g*b)),s.expand_complex(z[1]*s.exp(-s.I*g*a))])
a=actions(B*A(z)); b=actions(A(B*z))
assert a==[s.Rational(3,2)]*2
assert b==[s.Rational(3,2)-s.sqrt(2),s.Rational(3,2)+s.sqrt(2)]
assert sum(a)==sum(b)==3
print('PASS: nine disjoint-edge rounds cover 81 edges; AB versus BA actions:',a,b)
