from itertools import product
import sympy as s
V=list(product(range(3),repeat=3))
# translation-invariant complex Fourier modes, dispersion lambda=3*weight
w=lambda k:sum(x!=0 for x in k)
add=lambda a,b:tuple((x+y)%3 for x,y in zip(a,b))
# quartic number-conserving resonances for dispersion lambda
counts={}; example=None
for a,b,c in product(V,repeat=3):
 d=tuple((x+y-z)%3 for x,y,z in zip(a,b,c))
 if w(a)+w(b)==w(c)+w(d):
  key=(tuple(sorted((w(a),w(b)))),tuple(sorted((w(c),w(d)))))
  counts[key]=counts.get(key,0)+1
  if key[0]!=key[1] and example is None:example=(a,b,c,d)
print('ordered resonant quartets',sum(counts.values()))
print('sector-changing quartets',sum(v for k,v in counts.items() if k[0]!=k[1]))
print('example',example,tuple(w(k) for k in example))
# oscillator frequency relation: irrational radicals independent of 1
# 1:2 cubic requires two zero momenta and one weight-one momentum, impossible.
assert all(add((0,0,0),(0,0,0))!=k for k in V if w(k)==1)
# local translation equivariant mixing on each coordinate triple
A=s.ones(3)-s.eye(3); P=s.ones(3)/3; U=s.eye(3)-2*P
assert U.T*U==s.eye(3) and U*A==A*U
print('triple mixing',U)
print('PASS')
