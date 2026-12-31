# Independent checks for CB-430/431/432 (energy arithmetic, resonance screen) and CB-433/434/435 (native orbit census).
import math
from collections import Counter
phi=(1+5**.5)/2
# CB-430 resonance screen
def R(f,fs,Q=5): return sum(1/(1+Q*Q*(f/f0-f0/f)**2) for f0 in fs)/len(fs)
F=[10*(68.54101966/10)**(i/10000) for i in range(10001)]
lays={"single":[10*phi**2]*5,"fibonacci":[10*phi**i for i in range(5)],"linear":[10+i*(10*phi**4-10)/4 for i in range(5)],"log":[10*(phi**4)**(i/4) for i in range(5)]}
for n,fs in lays.items():
    v=[R(f,fs) for f in F]; print("CB430",n,round(sum(v)/len(v),8),round(min(v),8))
print("CB430 power",0.78*7.5,0.78*7.5/4,"Carnot",1-288/298,"Wh",0.05*20*10,"RED V",2*8.314462618*298/96485.33212*math.log(50),"waste",100*(1-298/333))
# CB-431 thermoelectric
for ZT in (1,2,3):
    r=300/400; print("CB431 ZT",ZT,(1-r)*(math.sqrt(1+ZT)-1)/(math.sqrt(1+ZT)+r))
print("CB431 a=0 states",sum(1 for a in range(9) for b in range(9) if a==0),"nonzero",sum(1 for a in range(1,9) for b in range(9)),"advantage",7/60)
# CB-432 LC and Euler
for C in (10e-12,100e-12): print("CB432 LC MHz",1/(2*math.pi*math.sqrt(3.04e-6*C))/1e6)
print("CB432 Euler",42-72+26)
# CB-433/435 canonical seed (2,5) mod 9, digital-root display (0 shown as 9)
s=(2,5); vals=[]; st=[]
for i in range(24): st.append(s); vals.append(s[0] or 9); s=(s[1],(s[0]+s[1])%9)
print("CB433 values",vals,"sum",sum(vals),"eyes",[vals[i] for i in (3,7,11,15,19,23)],"retro",vals[18:],sum(vals[18:]),sum(vals[:18]))
print("CB433 inverse ok",all(((b-a)%9,a)==x for x,(a,b) in zip(st,[st[(i+1)%24] for i in range(24)])),"bits",math.log2(81),math.log2(24))
print("CB434 P7,P19",st[7],st[19])
def orbits(m):
    seen=set(); c=Counter()
    for a in range(m):
        for b in range(m):
            if (a,b) in seen: continue
            x=(a,b); n=0
            while x not in seen: seen.add(x); x=(x[1],(x[0]+x[1])%m); n+=1
            c[n]+=1
    return dict(sorted(c.items()))
for m in (9,27,81): print("CB434 orbits",m,orbits(m))
N=lambda s:(s[0]**2+s[0]*s[1]-s[1]**2)%9
print("CB434 coord+norm classes on orbit",len(set((x[0],N(x)) for x in st)))
print("CB434/435 N(Ts)=-N(s) all 81",all(N((b,(a+b)%9))==(-N((a,b)))%9 for a in range(9) for b in range(9)),"zero only from zero",all((b,(a+b)%9)!=(0,0) for a in range(9) for b in range(9) if (a,b)!=(0,0)))
print("CB435 one reading leaves",Counter(a for a in range(9) for b in range(9))[0],"two readings classes",len(set((a,b) for a in range(9) for b in range(9))))
v1=[6]*6; v2=[1,8]*3
var=lambda v:sum((x-sum(v)/6)**2 for x in v)/6
print("CB435 variances",var(v1),var(v2),"digit sums",sum(v1),sum(v2))
