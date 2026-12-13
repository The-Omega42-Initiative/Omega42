from collections import Counter
from itertools import combinations, product
from bisect import bisect_left
from random import Random

def counts(n):
    C=[(1,1)]
    for _ in range(n):
        a,b=C[-1];C.append((a+b,a+2*b))
    return C

def hierarchy(n, residuals, squared=False):
    C=counts(n); queries=0; found={}
    def read(a,b):
        nonlocal queries
        queries+=1
        return sum((v*v if squared else v) for i,v in residuals.items() if a<=i<b)
    def signed(a):
        nonlocal queries
        queries+=1
        return residuals.get(a,0)
    def visit(k,d,a,v):
        if not v:return
        if not d:
            found[a]=signed(a) if squared else v
            return
        kids=((0,1),(1,1,0))[k]; start=a
        for j in kids[:-1]:
            end=start+C[d-1][j]; w=read(start,end);visit(j,d-1,start,w);v-=w;start=end
        visit(kids[-1],d-1,start,v)
    visit(0,n,0,read(0,C[n][0]));return found,queries

def binary(n,residuals,squared=False):
    queries=0;found={}
    def read(a,b):
        nonlocal queries
        queries+=1
        return sum(v*v if squared else v for i,v in residuals.items() if a<=i<b)
    def signed(a):
        nonlocal queries
        queries+=1
        return residuals.get(a,0)
    def visit(a,b,v):
        if not v:return
        if b-a==1:found[a]=signed(a) if squared else v;return
        m=(a+b)//2;w=read(a,m);visit(a,m,w);visit(m,b,v-w)
    visit(0,n,read(0,n));return found,queries

def run():
    N=counts(6)[6][0]; H=Counter();B=Counter();tests=0
    for i in range(N):
        for v in (-3,-1,1,3):
            s={i:v};a,h=hierarchy(6,s);b,k=binary(N,s);assert a==b==s;H[h]+=1;B[k]+=1;tests+=1
    print('single',N,tests,'hierarchy',sorted(H.items()),'binary',sorted(B.items()))
    # Two opposite signed changes always cancel at the root.
    fail=0;repair=0;hh=Counter();bb=Counter()
    for i,j in combinations(range(N),2):
        s={i:1,j:-1};a,_=hierarchy(6,s);fail+=a!=s
        a,h=hierarchy(6,s,True);b,k=binary(N,s,True);assert a==b==s;repair+=1;hh[h]+=1;bb[k]+=1
    print('opposite pairs',fail,repair,'hierarchy squared query max',max(hh),'binary squared max',max(bb),'means',sum(k*v for k,v in hh.items())/repair,sum(k*v for k,v in bb.items())/repair)
    rng=Random(496); n=100;N=counts(n)[n][0]
    for k in (1,2,8,32):
        hs=[];bs=[]
        for _ in range(20):
            s={}
            while len(s)<k:s[rng.randrange(N)]=rng.choice((-3,-1,1,3))
            a,h=hierarchy(n,s,True);b,j=binary(N,s,True);assert a==b==s;hs.append(h);bs.append(j)
        print('deep',N,k,'hierarchy',min(hs),max(hs),'binary',min(bs),max(bs))
    # Signed leaf reads are included in query counts.
    # Oracle is synthetic; sums use sparse ground truth, not actual sensor acquisition.
if __name__=='__main__':run()
