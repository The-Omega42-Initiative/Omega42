from collections import Counter
from itertools import product
def mul(x,y,m):
 a,b=x;c,d=y
 return (a*c+b*d)%m,(a*d+b*c+b*d)%m
def orbit(z,m):
 s=set();x=(1,0)
 while x not in s:s.add(x);x=mul(x,z,m)
 return s
for k in range(1,6):
 m=3**k
 A=orbit((0,1),m);B=orbit((2,0),m)
 AB={mul(a,b,m) for a in A for b in B}
 assert A&B=={(1,0),(m-1,0)} and len(AB)==8*9**(k-1)
 print('P0113',m,len(A),len(B),len(AB))
for m in (9,27):
 reps={}
 for e in range(m):
    seen=bytearray(m**4);C=Counter()
    for i in range(m**4):
        if seen[i]:continue
        x=i;n=0
        while not seen[x]:
            seen[x]=1;n+=1
            q,b=divmod(x,m);q,a=divmod(q,m);c,d=divmod(q,m)
            f=e*b*d
            x=((d*m+(c+d+f)%m)*m+b)*m+(a+b+f)%m
        assert x==i
        C[n]+=1
    assert reps.setdefault(bool(e%3),C)==C
 assert len(set(map(str,reps.values())))==2
 print('P0111',m,reps)
