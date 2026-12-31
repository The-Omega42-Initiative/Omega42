"""CB-938 batch 11: ΩCRYPT I-II checks (from the record statements). AES-GCM part not redone."""
from itertools import product, combinations
from math import sqrt, floor
m=27
rows=[(1,0),(0,1),(1,1),(1,2)]
enc=lambda a,b:tuple((x*a+y*b)%m for x,y in rows)
def solve(i,j,y):
    (p,q),(r,s)=rows[i],rows[j]; di=pow((p*s-q*r)%m,-1,m)
    return (((s*y[i]-q*y[j])*di)%m,((p*y[j]-r*y[i])*di)%m)
def dec(y):
    c={solve(i,j,y) for i,j in combinations(range(4),2)}
    c={v for v in c if sum(a==b for a,b in zip(enc(*v),y))>=3}
    return c
print('I pair determinants', [((rows[i][0]*rows[j][1]-rows[i][1]*rows[j][0])) for i,j in combinations(range(4),2)])
se=0; ok=0; er=0; eok=0
for a,b in product(range(m),repeat=2):
    c=enc(a,b)
    for p in range(4):
        for e in range(1,m):
            y=list(c); y[p]=(y[p]+e)%m; se+=1; ok+= dec(tuple(y))=={(a,b)}
    for i,j in combinations(range(4),2):
        er+=1; k=[t for t in range(4) if t not in (i,j)]; eok+= solve(k[0],k[1],c)==(a,b)
print('I messages',m*m,'single errors',se,'corrected',ok,'two-erasure patterns',er,'recovered',eok)
print('I two-error example (1,0,1,0) ->', dec((1,0,1,0)))
# II burst erasures: 256 words x 4 symbols on 1024 circular positions
Nw=256; L=1024
seq=[i//4 for i in range(L)]; inter=[i%Nw for i in range(L)]
g=(sqrt(5)-1)/2; order=sorted(range(L),key=lambda i:(i*g)%1); gold=[seq[i] for i in order]
def stats(lay,B):
    full=0; tot=0
    for s in range(L):
        er=[0]*Nw
        for t in range(B): er[lay[(s+t)%L]]+=1
        bad=sum(1 for x in er if x>2); full+= bad==0; tot+=bad
    return full, tot/L
for name,lay in (('sequential',seq),('interleaved',inter),('golden',gold)):
    print('II',name,[stats(lay,B) for B in (16,64,128,256,384,512,513,640)])
