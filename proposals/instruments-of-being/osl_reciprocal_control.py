from itertools import product
S=list(product(range(3),repeat=2))
def F(p):
 a,b=p;s=tuple((x+y)%3 for x,y in zip(a,b))
 return tuple((x+y)%3 for x,y in zip(a,s)),tuple((x-y)%3 for x,y in zip(b,s))
def T(p):return tuple((b,(a+b)%3) for a,b in p)
def j(p):return tuple(int(x!=(0,0)) for x in p)
def R(p):a,b=j(p);return a-b
def power(p,c):
 for _ in range(c%3):p=F(p)
 return p
def forward(p,c):
 c=(c+R(p))%3
 return power(p,c),c
def inverse(p,c):
 p=power(p,-c)
 return p,(c-R(p))%3
if __name__=='__main__':
 X=list(product(product(S,repeat=2),range(3)))
 if len({forward(*x) for x in X})!=243 or not all(inverse(*forward(*x))==x for x in X) or not all(forward(T(p),c)==(T(forward(p,c)[0]),forward(p,c)[1]) for p,c in X):raise RuntimeError('verification failed')
 print('243 reversible equivariant states; activity changes',sum(j(p)!=j(forward(p,c)[0]) for p,c in X))
