"""Independent Robinson-triangle subdivision (standard golden-triangle rules) for CB489/CB490.
Root acute triangle apex 0, other vertices 1 and e^{i pi/5}; floating coordinates, vertices merged by rounding."""
import cmath, math, collections
phi=(1+5**.5)/2
def sub(tris):
    out=[]
    for t,A,B,C in tris:
        if t==0:
            P=A+(B-A)/phi; out += [(0,C,P,B),(1,P,C,A)]
        else:
            Q=B+(A-B)/phi; R=B+(C-B)/phi; out += [(1,R,C,A),(1,Q,R,B),(0,R,Q,A)]
    return out
tris=[(0,0j,1+0j,cmath.exp(1j*math.pi/5))]
key=lambda z:(round(z.real,9),round(z.imag,9))
fib=[0,1]
for i in range(260): fib.append(fib[-1]+fib[-2])
for d in range(0,9):
    if d: tris=sub(tris)
    V=set(); Ecount=collections.Counter()
    for t,A,B,C in tris:
        ks=[key(A),key(B),key(C)]; V.update(ks)
        for i in range(3):
            a,b=ks[i],ks[(i+1)%3]; Ecount[tuple(sorted((a,b)))]+=1
    shared=sum(1 for v in Ecount.values() if v==2); bnd=sum(1 for v in Ecount.values() if v==1)
    area=sum(abs(((B-A).conjugate()*(C-A)).imag)/2 for _,A,B,C in tris)
    print('depth',d,'leaves',len(tris),'acute/obtuse',sum(1 for x in tris if x[0]==0),sum(1 for x in tris if x[0]==1),
          'V',len(V),'shared',shared,'boundary',bnd,'maxuse',max(Ecount.values()),'euler',len(V)-len(Ecount)+len(tris),'area',round(area,12))
# CB490: leaf counts from acute root N_d = F_(2d+1)
cA=[1]; cO=[1]
for d in range(1,101):
    a,o=cA[-1],cO[-1]
    cA.append(a+o); cO.append(a+2*o)
ok=all(cA[d]==fib[2*d+1] for d in range(101))
print('N_d = F_(2d+1) for d<=100:',ok)
print('N_9',cA[9],'N_20',cA[20],'N_50',cA[50],'N_100',cA[100],'sum depths 0..9',sum(cA[:10]))
print('F201',fib[201])
