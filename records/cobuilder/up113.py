from collections import Counter
from math import gcd
A=((0,1),(1,1))
def mul(a,b): return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
I=((1,0),(0,1)); P=I; hits=[]
for n in range(1,25):
 P=mul(P,A)
 if all((P[i][j]-I[i][j])%9==0 for i in range(2) for j in range(2)): hits.append(n)
 if n==12: assert all((P[i][j]+I[i][j])%9==0 for i in range(2) for j in range(2))
assert hits==[24]
# Complex monomial z^j conjugate(z)^(d-j) transforms by character 2j-d.
for d in range(1,25):
 js=[j for j in range(d+1) if (2*j-d)%24==0]
 if d<24: assert js==([d//2] if d%2==0 else [])
 else: assert js==[0,12,24]
ks=[k for k in range(24) if gcd(k,24)==1]
assert ks==[1,5,7,11,13,17,19,23]
print('PASS: mod9 order 24, antipode 12, invariant degrees 1..24, faithful characters',ks)
