"""Exact simulator and four-numerical-mark decoder for any depth. Python 3.9+."""
from math import gcd
from itertools import product
def decode(k,marks):
    if type(k)!=int or k<1 or len(marks)!=4:raise ValueError('depth and 4 marks required')
    m=3**k
    if any(type(t)!=int or not 0<=t<m for t in marks):raise ValueError('mark out of range')
    d=gcd(m,*marks[:2])
    if any(t%d for t in marks):return None
    if d==m:return (0,0,0,1)
    n=m//d
    a,y,z,w=(t//d for t in marks)
    det=(a*z-y*y)%n
    if det%3==0:return None
    u=(a*w-y*z)*pow(det,-1,n)%n
    if u%3==0 or (z-u*y-u*u*a)%n or (w-u*z-u*u*y)%n:return None
    return a*d,y*pow(u,-1,n)%n*d,u,n
def marks(k,a,b,u):
    r=[]
    for _ in range(4):
        r.append(a)
        a,b=(u*b)%(3**k),(u*(a+b))%(3**k)
    return tuple(r)
for k in range(1,5):
    m=3**k
    histories=set()
    for u in range(1,m):
        if u%3==0:continue
        for a,b in product(range(m),repeat=2):
            r=marks(k,a,b,u)
            n=m//gcd(m,a,b)
            if decode(k,r)!=(a,b,u%n,n):raise ValueError('inverse')
            histories.add(r)
    if len(histories)!=1+16*(27**k-1)//26:raise ValueError('count')
    if k<=2:
        for r in product(range(m),repeat=4):
            if (decode(k,r)!=None)!=(r in histories):raise ValueError('admissibility')
    print(k,m,len(histories),m*m*2*m//3,'checked')
