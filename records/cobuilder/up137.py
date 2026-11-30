from fractions import Fraction as F
from itertools import product
V=list(product(range(3),repeat=3)); E=[(i,j) for i,x in enumerate(V) for j,y in enumerate(V) if i<j and sum(a!=b for a,b in zip(x,y))==1]
assert len(E)==81
# Any continuous transfer of dominant site crosses max population <= 1/2.
# At that crossing sum I^2 <= 1/2, hence H >= -G/4.
for G in [24,30,60,120,480]:
 trial=6-F(G,2); lower=-F(G,4); barrier=lower-trial
 # adjacent two-site equal positive amplitude has Laplacian energy 5
 midpoint=5-F(G,4)
 assert midpoint-trial==F(G,4)-1
 print(G,'lower barrier from delta',barrier,'two-site path upper barrier from delta',midpoint-trial)
print('PASS exact rational bounds')
