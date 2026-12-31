import math, random
from fractions import Fraction as Fr
def v3(x,q):
    x%=q
    if x==0: return round(math.log(q,3))
    v=0
    while x%3==0: x//=3;v+=1
    return v
# PARTICIPATION X: relative G(u,v)=(v+2u^3,u+v+2u^3); valuation invariance; linear window
for q in (3,9,27):
    bad=0;closed=0;n=0
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    n+=1;u=(a-c)%q;v=(b-d)%q;p=(v+2*u**3)%q;r=(u+p)%q
                    bad+= min(v3(u,q),v3(v,q))!=min(v3(p,q),v3(r,q))
                    if u%3==0 and v%3==0:
                        closed+=1;bad+=(p,r)!=(v,(u+v)%q)
    print("PART X q",q,"n",n,"bad",bad,"closed",closed)
# PARTICIPATION XI: (x1,x2,x3)->(S,d1,d2) scalar census
for q in (3,9,27):
    from collections import Counter
    C=Counter()
    for x1 in range(q):
        for x2 in range(q):
            for x3 in range(q): C[((x1+x2+x3)%q,(x1-x3)%q,(x2-x3)%q)]+=1
    print("PART XI q",q,"inputs",q**3,"outputs",len(C),"fibres",sorted(set(C.values())))
# VITALIS I: variance change identity on random graphs (exact rationals)
random.seed(7);ok=True
for _ in range(50):
    n=random.randint(3,6);E=[(i,j) for i in range(n) for j in range(i+1,n) if random.random()<.6]
    L=[[0]*n for _ in range(n)]
    for i,j in E: L[i][i]+=1;L[j][j]+=1;L[i][j]-=1;L[j][i]-=1
    x=[Fr(random.randint(-9,9)) for _ in range(n)];k=Fr(random.randint(1,9),10)
    Lx=[sum(L[i][j]*x[j] for j in range(n)) for i in range(n)];x2=[x[i]-k*Lx[i] for i in range(n)]
    V=lambda y:sum((t-sum(y)/n)**2 for t in y)
    ok&= V(x2)-V(x)== -2*k*sum(x[i]*Lx[i] for i in range(n))+k*k*sum(t*t for t in Lx)
print("VITALIS I variance identity on 50 random graphs",ok)
# VITALIS II: rates and threshold phi^-2, a=1..30,b=0..30
phi=(1+5**.5)/2;disc=0;n=0
for a in range(1,31):
    for b in range(31):
        n+=1;r=[a*(math.cos(2*math.pi*j/5)-1)-b*(math.cos(4*math.pi*j/5)-1) for j in (1,2)]
        disc+= (all(x<0 for x in r)) != (b/a<phi**-2)
print("VITALIS II combinations",n,"discrepancies",disc,"ratio (1-cos72)/(1-cos144)",(1-math.cos(2*math.pi/5))/(1-math.cos(4*math.pi/5)),"phi^-2",phi**-2)
# VITALIS III: C24 + antipodal w
ws=math.cos(math.pi/12)-math.cos(math.pi/6)
def gap(w): return min(2-2*math.cos(2*math.pi*j/24)+w*(1-(-1)**j) for j in range(1,24))
print("VITALIS III w*",ws,"ratio",(1-math.cos(math.pi/6))/(1-math.cos(math.pi/12)),"gap(w*)",gap(ws),"2-2cos(pi/6)",2-2*math.cos(math.pi/6))
best=max((gap(w)/(2+w),w) for w in [i/100000 for i in range(0,200001)]);print("VITALIS III argmax gap/(2+w) on grid",best[1])
# antipodes on seed (2,5) mod 9
q=9;x=(2,5);orb=[x]
for _ in range(23): x=(x[1],(x[0]+x[1])%q);orb.append(x)
print("VITALIS III antipodes A^12 x=-x on orbit",sum(orb[(i+12)%24]==((-orb[i][0])%q,(-orb[i][1])%q) for i in range(24)),"/24 (12 pairs)")
# VITALIS IV: RK4 h=.001, 5000 steps
def f(s): x,y,z=s;return (-y*z,-x*z,x*y)
for s0 in [(1,1,0),(1,.8,0),(1,0,0),(1,-1,0)]:
    s=s0;h=.001;C1=s[0]**2+s[2]**2;C2=s[1]**2+s[2]**2;err=0
    for _ in range(5000):
        k1=f(s);k2=f(tuple(s[i]+h/2*k1[i] for i in range(3)));k3=f(tuple(s[i]+h/2*k2[i] for i in range(3)));k4=f(tuple(s[i]+h*k3[i] for i in range(3)))
        s=tuple(s[i]+h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in range(3))
        err=max(err,abs(s[0]**2+s[2]**2-C1),abs(s[1]**2+s[2]**2-C2))
    print("VITALIS IV",s0,"final z %.10f"%s[2],"max invariant error %.3g"%err)
# VITALIS V: swaps and disturbance-labelled bijections
cnt=bad=0;cnt2=bad2=0
for q in (3,9,27):
    for x in range(q):
        for e in range(q):
            cnt+=1;y=(e,x);bad+=(y[1],y[0])!=(x,e) or (x*x+e*e-y[0]**2-y[1]**2)%q
            for d in range(q):
                cnt2+=1;y=(e,(x+d)%q);bad2+=((y[1]-d)%q,y[0])!=(x,e)
print("VITALIS V swap states",cnt,"failures",bad,"; F_d cases",cnt2,"failures",bad2)
# VITALIS VII: F_d(x,m,e)=(e,m+r,r), r=x+d-m
for q in (3,9,27):
    n=bad=0
    for d in range(q):
        for x in range(q):
            for m in range(q):
                for e in range(q):
                    n+=1;r=(x+d-m)%q;A,B,C=e,(m+r)%q,r
                    bad+=((B-d)%q,(B-C)%q,A)!=(x,m,e)
                    if x==0 and e==0: bad+=(A,B,C)!=(0,d%q,(d-m)%q)
    print("VITALIS VII q",q,"cases",n,"failures",bad)
