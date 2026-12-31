"""Independent check of CB488: C=Z[z]/(z^4+z^3+z^2+z+1) modulo 3^k."""
import collections, math
def mul(x,y,m):
    z=[0]*7
    for i in range(4):
        for j in range(4): z[i+j]+=x[i]*y[j]
    for d in range(6,3,-1):  # z^4 = -1-z-z^2-z^3
        c=z[d]; z[d]=0
        for t in range(1,5): z[d-t]-=c
    return tuple(v%m for v in z[:4])
def order(x,m):
    one=(1,0,0,0); y=x; n=1
    while y!=one: y=mul(y,x,m); n+=1
    return n
phi=(0,0,-1,-1); zz=(0,1,0,0)
for k in range(1,5):
    m=3**k; p=tuple(v%m for v in phi)
    # phi^2 = phi+1 check
    assert mul(p,p,m)==tuple((a+b)%m for a,b in zip(p,(1,0,0,0)))
    g=mul(p,zz,m)
    print('k',k,'ord phi',order(p,m),'ord z',order(zz,m),'ord phi*z',order(g,m),'expected',8*3**(k-1),5,40*3**(k-1))
for k in (1,2):
    m=3**k; g=mul(tuple(v%m for v in phi),zz,m); seen=set(); hist=collections.Counter()
    import itertools
    for x in itertools.product(range(m),repeat=4):
        if x in seen: continue
        y=x; L=0
        while True:
            seen.add(y); L+=1; y=mul(y,g,m)
            if y==x: break
        hist[L]+=1
    print('k',k,'orbit lengths',dict(hist),'orbits',sum(hist.values()),'formula',(27**k+12)//13)
import itertools
oh=collections.Counter(order(x,3) for x in itertools.product(range(3),repeat=4) if any(x))
print('F81 order hist',dict(sorted(oh.items())),'primitive',oh[80],'ord(2+z)',order((2,1,0,0),3))
