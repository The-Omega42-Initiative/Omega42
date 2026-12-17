"""CB682 collective invariant."""
from itertools import product
def check(x,p,m):
 def L(x):return [2*x[i]-x[(i+1)%3]-x[(i+2)%3] for i in range(3)]
 def dot(a,b):return sum(u*v for u,v in zip(a,b))
 def Q(x,p):return (dot(p,p)+dot(x,L(x))-dot(p,L(x)))%m
 P=[(u-v)%m for u,v in zip(p,L(x))]
 X=[(u+v)%m for u,v in zip(x,P)]
 assert Q(x,p)==Q(X,P) and (sum(P)-sum(p))%m==0
for m in (3,9):
 for a in product(range(m),repeat=6):check(a[:3],a[3:],m)
for n in range(10000):
 a=[((n+1)*(i+7)**3+n*n*(i+1))%27 for i in range(6)]
 check(a[:3],a[3:],27)
print("CB682 passed")
