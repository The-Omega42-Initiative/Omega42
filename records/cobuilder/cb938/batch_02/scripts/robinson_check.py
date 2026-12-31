# Independent Robinson-triangle (P3) deflation: leaf types, dual edges, boundary edges, area; used for CB-237/238/239.
import cmath, math
from collections import Counter
phi=(1+5**.5)/2
def deflate(ts):
    out=[]
    for c,A,B,C in ts:
        if c==0:
            P=A+(B-A)/phi; out+= [(0,C,P,B),(1,P,C,A)]
        else:
            Q=B+(A-B)/phi; R=B+(C-B)/phi; out+=[(1,R,C,A),(1,Q,R,B),(0,R,Q,A)]
    return out
def key(z): return (round(z.real,9)+0.0,round(z.imag,9)+0.0)
def area(t): _,A,B,C=t; return abs(((B-A).conjugate()*(C-A)).imag)/2
ts=[(0,0j,cmath.rect(1,math.pi/10),cmath.rect(1,-math.pi/10))]
A0=area(ts[0])
for d in range(1,7):
    ts=deflate(ts)
    own=Counter()
    for _,A,B,C in ts:
        for u,v in ((A,B),(B,C),(C,A)): own[frozenset((key(u),key(v)))]+=1
    print('depth',d,'leaves',len(ts),'types (acute,obtuse)',(sum(t[0]==0 for t in ts),sum(t[0]==1 for t in ts)),'dual edges',sum(v==2 for v in own.values()),'boundary',sum(v==1 for v in own.values()),'max owners',max(own.values()),'area err',abs(sum(map(area,ts))-A0))
# conventional equilateral midpoint subdivision for CB-238/239
def mid(ts):
    o=[]
    for A,B,C in ts:
        a,b,c=(B+C)/2,(A+C)/2,(A+B)/2; o+=[(A,c,b),(c,B,a),(b,a,C),(a,b,c)]
    return o
ts=[(0j,1+0j,cmath.rect(1,math.pi/3))]
for d in range(1,5):
    ts=mid(ts); own=Counter()
    for A,B,C in ts:
        for u,v in ((A,B),(B,C),(C,A)): own[frozenset((key(u),key(v)))]+=1
    print('triangular depth',d,'leaves',len(ts),'dual edges',sum(v==2 for v in own.values()))
