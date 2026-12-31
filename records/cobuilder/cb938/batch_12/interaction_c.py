# ΩINTERACTION XV-XIX
import itertools, math
from collections import Counter
def R(t,q):  # Cayley rotation mod q
    d=pow((1+t*t)%q,-1,q);return ((1-t*t)*d%q,(-2*t)*d%q,(2*t)*d%q,(1-t*t)*d%q)
def rot(t,v,q): a,b,c,d=R(t,q);return ((a*v[0]+b*v[1])%q,(c*v[0]+d*v[1])%q)
# XV
tot=bad=0
for q in (3,9,27):
    i2=pow(2,-1,q)
    for c,x1,x2,x3 in itertools.product(range(q),repeat=4):
        tot+=1;xs=(x1,x2,x3)
        def F(c,xs):
            if len(set(x%3 for x in xs))==1: return c,xs
            s=sum(xs);return ((c-s)*i2%q,tuple((x-(c+s)*i2)%q for x in xs))
        c2,y=F(c,xs);c3,z=F(c2,y)
        bad+=(c3,z)!=(c,xs) or (c2*c2+sum(t*t for t in y)-c*c-sum(t*t for t in xs))%q
print("XV configurations",tot,"inverse/energy failures",bad)
from fractions import Fraction as Fr
def Fq(c,xs):
    if len(set(int(x)%3 for x in xs))==1: return c,xs
    s=sum(xs);return (c-s)/2,tuple(x-(c+s)/2 for x in xs)
print("XV witness parent outputs",Fq(Fr(1),(0,0,0))[0],Fq(Fr(1),(1,-1,0))[0],"; downward child difference",[a-b for a,b in zip(Fq(Fr(2),(1,-1,0))[1],Fq(Fr(0),(1,-1,0))[1])])
# XVI
for q in (3,9,27):
    bad=ych=0
    for c,x,y,z in itertools.product(range(q),repeat=4):
        C,X=rot(y,(c,x),q);Y,Z=rot(C,(y,z),q)
        yb,zb=rot(-C,(Y,Z),q);cb,xb=rot(-yb,(C,X),q)
        bad+=(cb,xb,yb,zb)!=(c,x,y,z) or (C*C+X*X+Y*Y+Z*Z-c*c-x*x-y*y-z*z)%q;ych+=Y!=y
    print("XVI q",q,"states",q**4,"failures",bad,"y changes",ych)
def rotR(t,v): d=1+t*t;return (Fr((1-t*t)*v[0]-2*t*v[1],d),Fr(2*t*v[0]+(1-t*t)*v[1],d))
def F16(c,x,y,z): C,X=rotR(y,(c,x));Y,Z=rotR(C,(y,z));return (C,X,Y,Z)
print("XVI witnesses",F16(1,0,1,0),F16(1,0,0,1),F16(0,0,0,1))
# XVII / XVIII / XIX mod 3
q=3
def F17(st):
    p,v=st[0],st[1:];S=sum(a[0]**2 for a in v)%q;P=rot(S,p,q)
    return (P,)+tuple(rot((P[0]+a[0]**2+a[1]**2)%q,a,q) for a in v)
def F17inv(st):
    P,V=st[0],st[1:];v=tuple(rot((-P[0]-a[0]**2-a[1]**2)%q,a,q) for a in V);S=sum(a[0]**2 for a in v)%q
    return (rot(-S,P,q),)+v
pairs=list(itertools.product(range(q),repeat=2));states=list(itertools.product(pairs,repeat=4))
bad=sch=0;cnt=Counter()
for st in states:
    o=F17(st);bad+=F17inv(o)!=st
    bad+=any((a[0]**2+a[1]**2-b[0]**2-b[1]**2)%q for a,b in zip(st,o))
    sw=(st[0],st[2],st[1],st[3]);bad+=F17(sw)!=(o[0],o[2],o[1],o[3])
    nd=len(set(st[1:]));bad+=len(set(o[1:]))!=nd;cnt[nd]+=1
    sch+=sum(a[0]**2 for a in st[1:])%q!=sum(a[0]**2 for a in o[1:])%q
print("XVII states",len(states),"failures",bad,"S changes",sch,"distinct-children counts {1,2,3}",dict(sorted(cnt.items())))
print("XVII witness P for S=2",rotR(2,(1,0)))
i2=pow(2,-1,q)
def H(st):
    f=[st[0][0]]+[a[0] for a in st[1:]];t=sum(f)*i2%q;f=[(x-t)%q for x in f]
    return ((f[0],st[0][1]),)+tuple((f[i+1],st[i+1][1]) for i in range(3))
T=lambda st:H(F17(st))
bad=ech=0
for st in states:
    o=T(st);bad+=F17inv(H(o))!=st
    E=lambda s:sum(a[0]**2+a[1]**2 for a in s)%q;bad+=E(o)!=E(st)
    ech+=any((a[0]**2+a[1]**2-b[0]**2-b[1]**2)%q for a,b in zip(st,o))
print("XVIII mod 3 states",len(states),"failures",bad,"with individual energy change",ech)
seen=set();hist=Counter()
for st in states:
    if st in seen: continue
    x=st;n=0
    while True:
        seen.add(x);x=T(x);n+=1
        if x==st: break
    hist[n]+=1
print("XIX cycle histogram",dict(sorted(hist.items())),"distinct lengths",len(hist),"states",sum(k*v for k,v in hist.items()))
# XVIII real phase shear
for k in range(1,6):
    eps=3**-k;Dl=2*math.atan((1+eps)**2)-math.pi/2;n=round(math.pi/Dl)
    print("XVIII eps 3^-%d n %d distance %.8f"%(k,n,math.sqrt(1+(1+eps)**2-2*(1+eps)*math.cos(n*Dl))))
