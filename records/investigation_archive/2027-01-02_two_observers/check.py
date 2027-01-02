from collections import Counter,defaultdict
from itertools import product
def seq(m,a,b,u):
    t=[]
    for _ in range(8*m//3):
        t.append(a)
        a,b=u*b%m,u*(a+b)%m
    return tuple(t)
def records(m):
    return {seq(m,a,b,u) for a,b,u in product(range(m),repeat=3) if u%3}
R=records(9)
assert len(R)==449
for m in (3,9,27):
    C=records(m)
    for phase in (0,1):
        B=defaultdict(set)
        for r in C:
            x=r[phase::2]
            B[x[:4]].add((x,r[1-phase::2]))
        assert len(C)==1+16*(m**3-1)//26
        assert len(B)==(len(C)+1)//2
        for p,V in B.items():
            assert len({x for x,y in V})==1
            for x,y in V:
                assert (x,tuple(-t%m for t in y)) in V
                assert len(V)==1+int(any(x))
    print('modulus',m,'histories',len(C),'private records',len(B),'squares',(len(C)-1)//4)
import numpy as np
A=np.array(sorted(R))
for n in range(11,25):
 x=np.array([((np.arange(256)[:,None] << 1)>>j)&1 for j in A.T])
 a=sum(x[i]<<(i//2) for i in range(0,n,2))
 b=sum(x[i]<<(i//2+(n+1)//2) for i in range(1,n,2))
 D=[]
 for i,v in enumerate(a):
    if np.bincount(v).max()>2**(n//2):continue
    rows=np.sort(v+b,axis=1)
    D.extend((i,int(j)) for j in np.where(np.all(rows[:,1:]!=rows[:,:-1],axis=1))[0])
 mult=lambda arr:[int(np.unique(row,return_counts=True)[1].max()) for row in arr]
 da,db=mult(a),mult(b)
 c=sorted((max(da[i],db[j]),i,j) for i,j in D)
 print(n,len(D),c[:1],sorted(set(t[0] for t in c)) if n==12 else "")
 if n>=12:
    i,j=next(v for k,v in [(16,(15,15)),(20,(29,30)),(22,(31,31)),(25,(29,29))] if n<k)
    assert (i,j) in D and max(da[i],db[j])==c[0][0]
assert all((r[0]==r[1] and r[2]==r[3])== (not any(r)) for r in R)
for a,b,u,E,O,bit in [(2,5,1,'2715','5340',1),(2,5,8,'2715','4650',0),(7,4,8,'7284','5340',0),(7,4,1,'7284','4650',1)]:
    r=seq(9,a,b,u)
    x,y=r[:8:2],r[1:8:2]
    assert ''.join(map(str,x))==E and ''.join(map(str,y))==O
    orient=lambda q:q>tuple(-i%9 for i in q)
    assert (orient(x)^orient(y))==bit
