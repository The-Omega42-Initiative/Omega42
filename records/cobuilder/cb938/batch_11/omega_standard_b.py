"""CB-938 batch 11: ΩSTANDARD IX-XV independent checks (from the record statements)."""
from math import sin, cos, pi, log, sqrt, floor
import random
# IX CB676 exchange on R=(Z/3^k)[phi]
def mul(x,y,m): a,b=x; c,d=y; return ((a*c+b*d)%m,(a*d+b*c+b*d)%m)
N=lambda x,m:(x[0]*x[0]+x[0]*x[1]-x[1]*x[1])%m
for k in (1,2,3):
    m=3**k; i2=pow(2,-1,m); phi2=(1,1); R=[(a,b) for a in range(m) for b in range(m)]
    ch=0; bad=0; pairs=0
    for x in R:
        for y in R:
            pairs+=1; s=((x[0]+y[0])%m,(x[1]+y[1])%m); d=((x[0]-y[0])%m,(x[1]-y[1])%m); pd=mul(phi2,d,m)
            X=(((s[0]+pd[0])*i2)%m,((s[1]+pd[1])*i2)%m); Y=(((s[0]-pd[0])*i2)%m,((s[1]-pd[1])*i2)%m)
            ch+= (X,Y)!=(x,y); bad+= (N(X,m)+N(Y,m)-N(x,m)-N(y,m))%m!=0
            if k==2 and x==(0,0) and y==(0,1): ex=(X,Y,N(x,m),N(y,m),N(X,m),N(Y,m))
    print('IX k',k,'pairs',pairs,'changed',ch,'norm-sum failures',bad)
print('IX example mod 9', ex)
# X new detail modes and gaps
for k in range(2,8):
    Nn=8*3**(k-1); det=[mm for mm in range(Nn) if mm%3]
    print('X k',k,'new detail',len(det),'min',min(4*sin(pi*mm/Nn)**2 for mm in det))
print('X gap ratios', [ (sin(pi/(8*3**(k-1)))/sin(pi/(8*3**k)))**2 for k in (1,4,7)])
# XI linear interpolation minimizes and gives Q_N/3
rng=random.Random(42); okq=0
for _ in range(50):
    Nn=8; x=[rng.uniform(-1,1) for _ in range(Nn)]; Q=sum((x[(i+1)%Nn]-x[i])**2 for i in range(Nn))
    fine=[]
    for i in range(Nn):
        a,b=x[i],x[(i+1)%Nn]; fine+= [a,a+(b-a)/3,a+2*(b-a)/3]
    Qf=sum((fine[(i+1)%24]-fine[i])**2 for i in range(24))
    pert=fine[:]; pert[1]+=1e-3; Qp=sum((pert[(i+1)%24]-pert[i])**2 for i in range(24))
    okq+= abs(Qf-Q/3)<1e-12 and Qp>Qf
print('XI interpolation Q_3N = Q_N/3 and local minimum', okq, 'of 50')
# XII reachability
chk=0; bad=0
for Nn in (8,24,72,216,648):
    R={0}
    for t in range(Nn//2+1):
        chk+=1; bad+= len(R)!=min(Nn,2*t+1); R={(r+dlt)%Nn for r in R for dlt in (-1,0,1)}
print('XII checks', chk, 'failures', bad)
# XIII strobe observer
pos=0; qf=0; qs=0; pf=0
for Nn in (8,24,72,216,648):
    M=3*Nn; q=lambda j:(j%M)//3 % Nn; p=lambda j: j%Nn
    for j in range(M):
        pos+=1; qf+= q(j+3)!=(q(j)+1)%Nn; qs+= q(j+1)!=q(j); pf+= p(j+3)!=(p(j)+1)%Nn
print('XIII positions',pos,'q strobe failures',qf,'q single-step changes',qs,'p strobe failures',pf)
# XIV ternary boosts
cnt=[]; allok=True
for mm in range(7):
    c=0
    for t in range(-100,101):
        for x in range(-100,101):
            u,v=t+x,t-x
            if v%3**mm: continue
            c+=1; U,V=u*3**mm,v//3**mm
            allok&= U*V==u*v and (U+V)%2==0
    cnt.append(c)
print('XIV eligible', cnt, 'sum', sum(cnt), 'interval and integrality', allok)
# XV covering radius
al=2*log((1+sqrt(5))/2); be=log(3)
for M in (4,16,64,256,1024):
    res=sorted((mm*al)%be for mm in range(-M,M+1))
    gaps=[res[i+1]-res[i] for i in range(len(res)-1)]+[res[0]+be-res[-1]]
    cov=max(gaps)/2
    err=0
    for i in range(1001):
        tg=-5+i*0.01; r=tg%be
        e=min(min(abs(r-s),be-abs(r-s)) for s in res); err=max(err,e)
    print('XV M',M,'max error',err,'covering radius',cov)
