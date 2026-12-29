"""CB-502 exact fifth-root ring, indexed geometry and modular order."""
from math import prod
from pentome_candidate import counts, integer
ZERO=(0,0,0,0); ONE=(1,0,0,0); Z=(0,1,0,0); PHI=(0,0,-1,-1)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,k):return tuple(x*k for x in a)
def mul(a,b,m=None):
    c=[0]*7
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for i in range(6,3,-1):
        for j in range(1,5):c[i-j]-=c[i]
    return tuple(x if m is None else x%m for x in c[:4])
def power(a,n,m=None):
    b=ONE
    while n:
        if n&1:b=mul(b,a,m)
        a=mul(a,a,m);n//=2
    return b
G=sub(PHI,ONE); E=scale(power(Z,3),-1); ROOT=(ZERO,ONE,E)
def children(k,t):
    a,b,c=t
    def L(x,y):return add(x,mul(sub(y,x),G))
    if k==0:
        p=L(a,b);return [(0,(c,p,b)),(1,(p,c,a))]
    q,r=L(b,a),L(b,c);return [(1,(r,c,a)),(1,(q,r,b)),(0,(r,q,a))]
def retrieve(n,i):
    C=counts(n);integer(i,0,C[n][0]-1);k,t=0,ROOT
    for d in range(n,0,-1):
        for j,u in children(k,t):
            if i<C[d-1][j]:k,t=j,u;break
            i-=C[d-1][j]
    return {'kind':k,'vertices':t,'centroid_numerator':add(add(t[0],t[1]),t[2]),'centroid_denominator':3,'basis':'1,z,z^2,z^3; z=exp(2*pi*i/5)'}
def orders(k):
    m=3**k;L=8*3**(k-1);gen=mul(PHI,Z,m)
    result={}
    for name,a,n,primes in [('phi',PHI,L,[2]+([3] if k>1 else [])),('rotation',Z,5,[5]),('combined',gen,5*L,[2,5]+([3] if k>1 else []))]:
        closure=power(a,n,m)==ONE; proper={str(p):power(a,n//p,m)!=ONE for p in primes}
        result[name]={'order':n,'closure':closure,'prime_divisor_checks':proper,'verified':closure and all(proper.values())}
    return {'modulus':m,'states':str(m**4),'orders':result}
