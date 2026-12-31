"""CB-938 batch 11: ΩSTANDARD XXV-XXXIII independent checks (from the record statements)."""
from itertools import product, combinations
from collections import Counter
# XXV
inv=[(a,b,d) for a in range(-10,11) for b in range(-10,11) for d in range(-10,11)
     if (lambda Q:(Q[0][0],Q[0][1],Q[1][1]))([[a+2*b+d, a+3*b+2*d],[a+3*b+2*d, a+4*b+4*d]])==(a,b,d)]
print('XXV triples',21**3,'invariant',len(inv),'criterion a=2b=-d',all(a==2*b==-d for a,b,d in inv))
# XXVI
pairs=list(combinations(range(4),2)); conn=0; bad=0; cases=0
for mask in range(64):
    E=[pairs[i] for i in range(6) if mask>>i&1]
    p=list(range(4))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for u,v in E: p[f(u)]=f(v)
    connected=len({f(x) for x in range(4)})==1; conn+=connected
    for c in product((1,2,3),repeat=4):
        cases+=1
        if connected: bad+= all(c[u]==c[v] for u,v in E)!=(len(set(c))==1)
print('XXVI cases',cases,'connected graphs',conn,'mismatches',bad)
# XXVII dual pairs fixed by A^T
tot=0; fixed=0
for k in range(1,5):
    m=3**k
    for a in range(m):
        for b in range(m):
            tot+=1; fixed+= ((b)%m,(a+b)%m)==(a,b)  # A^T=A symmetric
print('XXVII dual pairs',tot,'A-fixed',fixed)
# XXVIII rank mod 101 of single-site conservation rows
def Bp(r,m):
    X=[[1,0],[0,1]]
    for _ in range(r): X=[[X[0][1],(X[0][0]+2*X[0][1])],[X[1][1],(X[1][0]+2*X[1][1])]]  # X*B with B=[[1,1],[1,2]]
    X=[[sum([[1,0],[0,1]][i][kk]*0 for kk in range(2)) for j in range(2)] for i in range(2)] if False else X
    return [[x%m for x in row] for row in X]
def rank_p(rows,n,p=101):
    basis={}
    for r in rows:
        r=[x%p for x in r]
        for piv in sorted(basis):
            if r[piv]: f=r[piv]; r=[(a-f*b)%p for a,b in zip(r,basis[piv])]
        nz=next((i for i,x in enumerate(r) if x),None)
        if nz is not None:
            iv=pow(r[nz],-1,p); r=[x*iv%p for x in r]
            for piv in list(basis):
                if basis[piv][nz]: f=basis[piv][nz]; basis[piv]=[(a-f*b)%p for a,b in zip(basis[piv],r)]
            basis[nz]=r
    return len(basis)
rowsT=0
for m in (3,9):
    G=list(product(range(m),repeat=2)); idx={g:i for i,g in enumerate(G)}; out=[]
    for r in (1,2,4):
        # B^r directly
        M=[[1,0],[0,1]]
        for _ in range(r): M=[[(M[i][0]*1+M[i][1]*1)%m,(M[i][0]*1+M[i][1]*2)%m] for i in range(2)]
        V=lambda d:((M[0][0]*d[0]+M[0][1]*d[1])%m,(M[1][0]*d[0]+M[1][1]*d[1])%m)
        rows=[]
        for s in G:
            for d in G:
                vd=V(d); row=[0]*len(G)
                for g,c in (((s[0]+d[0])%m,(s[1]+d[1])%m),1),(((s[0]-d[0])%m,(s[1]-d[1])%m),1),(((s[0]+vd[0])%m,(s[1]+vd[1])%m),-1),(((s[0]-vd[0])%m,(s[1]-vd[1])%m),-1):
                    row[idx[g]]+=c
                rows.append(row)
        rowsT+=len(rows); out.append(rank_p(rows,len(G)))
    print('XXVIII m',m,'ranks r=1,2,4',out)
print('XXVIII rows',rowsT)
# common pair gate with V=B
def gate(x,y,m):
    i2=pow(2,-1,m); s=((x[0]+y[0])%m,(x[1]+y[1])%m); d=((x[0]-y[0])%m,(x[1]-y[1])%m)
    vd=((d[0]+d[1])%m,(d[0]+2*d[1])%m)
    return (((s[0]+vd[0])*i2)%m,((s[1]+vd[1])*i2)%m),(((s[0]-vd[0])*i2)%m,((s[1]-vd[1])*i2)%m)
N=lambda v,m:(v[0]*v[0]+v[0]*v[1]-v[1]*v[1])%m
# XXIX triangle census
for m in (3,9):
    G=list(product(range(m),repeat=2)); st=[(x,y,((-x[0]-y[0])%m,(-x[1]-y[1])%m)) for x in G for y in G]
    p={s:s for s in st}
    def f(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for s in st:
        for i,j in ((0,1),(1,2),(0,2)):
            t=list(s); t[i],t[j]=gate(s[i],s[j],m); p[f(s)]=f(tuple(t))
    orb=Counter(f(s) for s in st); sizes=Counter(orb.values())
    qb=Counter(sum(N(v,m) for v in r)%m for r in orb)
    print('XXIX m',m,'states',len(st),'orbits',len(orb),'sizes',dict(sorted(sizes.items())),'Q buckets',dict(sorted(qb.items())))
# XXX
cnt=0;bad=0
for m in (3,9,27):
    i2=pow(2,-1,m)
    for a in range(m):
        for b in range(m):
            if (a,b)==(0,0): continue
            cnt+=1; Bx=((a+b)%m,(a+2*b)%m)
            P=(((a+Bx[0])*i2)%m,((b+Bx[1])*i2)%m); Q=(((a-Bx[0])*i2)%m,((b-Bx[1])*i2)%m)
            bad+= P==(0,0) or Q==(0,0)
print('XXX nonzero frequencies',cnt,'failures',bad)
# XXXI / XXXII reservoir and direction doubling
e=lambda v,m:1 if N(v,m)%3==2 else 0
for m in (3,9,27):
    G=list(product(range(m),repeat=2)); dh=Counter(); acc=0; rej=0; F={}
    for x in G:
        for y in G:
            X,Y=gate(x,y,m); dl=e(X,m)+e(Y,m)-e(x,m)-e(y,m); dh[dl]+=1
            for z in range(3):
                z2=z-dl
                if 0<=z2<=2: acc+=1; F[(x,y,z)]=(X,Y,z2)
                else: rej+=1
    inj=len(set(F.values()))==len(F)
    states=2*len(G)**2*3; active=2*len(F)
    zero_edges=sum(1 for k,v in F.items() if v[2]==k[2])
    print('XXXI m',m,'delta hist',dict(sorted(dh.items())),'accepted',acc,'rejected',rej,
          '| XXXII states',states,'active',active,'fixed',states-active,'injective',inj,'zero/nonzero-delta edges',zero_edges,len(F)-zero_edges)
# XXXIII marker on ring
chk=0; bad=0
for Nn in (8,24,72,216):
    swapE=lambda x:x+1 if x%2==0 else x-1
    swapO=lambda x:(x+1)%Nn if x%2==1 else (x-1)%Nn
    for x0 in range(Nn):
        x=x0; y=x0
        for t in range(Nn):
            chk+=1
            want=(x0+(t if x0%2==0 else -t))%Nn; want_c=x0 if t%2==0 else swapE(x0)
            bad+= x!=want or y!=want_c
            x=swapE(x) if t%2==0 else swapO(x); y=swapE(y)
        bad+= x!=x0  # period N
print('XXXIII checks',chk,'discrepancies',bad)
