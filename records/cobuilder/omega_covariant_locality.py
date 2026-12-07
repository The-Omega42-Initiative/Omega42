from fractions import Fraction as F
from math import log
from collections import Counter

def check(x):
    if not x: raise RuntimeError('check failed')
def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def tr(a): return tuple(zip(*a))
def rank(a):
    a=[list(map(F,r)) for r in a]; i=0
    for j in range(len(a[0])):
        p=next((p for p in range(i,len(a)) if a[p][j]),None)
        if p is None: continue
        a[i],a[p]=a[p],a[i]; v=a[i][j]; a[i]=[x/v for x in a[i]]
        for p in range(i+1,len(a)):
            v=a[p][j]; a[p]=[x-v*y for x,y in zip(a[p],a[i])]
        i+=1
    return i
B=((0,1,0,0),(1,1,2,0),(0,1,1,0),(0,0,0,-1))
cols=[]
for i in range(4):
    for j in range(i,4):
        G=tuple(tuple(int((r,c) in ((i,j),(j,i))) for c in range(4)) for r in range(4))
        H=mul(mul(tr(B),G),B); cols.append([H[r][c]-G[r][c] for r in range(4) for c in range(4)])
check(rank(list(zip(*cols)))==6)
A=((0,1),(1,1)); I=((1,0),(0,1)); inv=((-1,1),(1,0))
def power(n):
    x=I
    for _ in range(abs(n)): x=mul(x,A if n>=0 else inv)
    return x
for n in range(-4,5):
    X=power(2*n+1); Y=power(2*n+3); D=tuple(tuple(y-x for x,y in zip(r,s)) for r,s in zip(X,Y)); check(D==power(2*n+2))
    check(X[0][0]*X[1][1]-X[0][1]*X[1][0]==-1)
    check(D[0][0]*D[1][1]-D[0][1]*D[1][0]==1)
for k in range(1,7):
    m=3**k; c=Counter(a for a in range(m) for b in range(m)); check(len(c)==m and set(c.values())=={m}); print('entropy',k,log(m))
for k in range(1,5):
    m=3**k; p=8*3**(k-1)
    T=lambda v:(v[1],sum(v)%m)
    S={(1,0),(m-1,0),(0,1),(0,m-1)}; S0=S.copy(); union=set(); frames=set()
    for t in range(p):
        check(len(S)==4); frames.add(frozenset(S)); union.update(S)
        check(all(((a*d-b*c)%3)!=0 for a,b in S for c,d in S if (c,d) not in {(a,b),(-a%m,-b%m)}))
        S={T(v) for v in S}
    check(S==S0); check(len(union)==p); print('covariant',k,'frames',len(frames),'degree',4,'union',len(union))
print('PASS')
