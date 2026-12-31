"""Independent arithmetic for CB558-CB562 (Giza records)."""
import math
lat=math.radians(29.979)
def az(dec,h):
    d=math.radians(dec); hh=math.radians(h)
    return 360-math.degrees(math.acos((math.sin(d)-math.sin(lat)*math.sin(hh))/(math.cos(lat)*math.cos(hh))))
for dec in (23.44,24):
    print('CB558 dec',dec,[round(az(dec,h),6) for h in (0,2,4,6,8)])
print('600 tan(.6deg)',round(600*math.tan(math.radians(.6)),6),'atan(7.35/600) deg',round(math.degrees(math.atan(7.35/600)),6),'7.35/tan(.6deg)',round(7.35/math.tan(math.radians(.6)),6))
# solstice separation identity check: synthetic h, eps
h=math.radians(1.3); eps=math.radians(23.9)
As=math.acos((math.sin(eps)-math.sin(lat)*math.sin(h))/(math.cos(lat)*math.cos(h)))
Aw=math.acos((math.sin(-eps)-math.sin(lat)*math.sin(h))/(math.cos(lat)*math.cos(h)))
print('identity cosAs+cosAw = -2 tan lat tan h:',abs(math.cos(As)+math.cos(Aw)+2*math.tan(lat)*math.tan(h))<1e-12,
      'sin eps recovered:',abs(math.cos(lat)*math.cos(h)*(math.cos(As)-math.cos(Aw))/2-math.sin(eps))<1e-12)
# slope identity G^2(F^2-1)=16 with F=s/b, G=4b/h where s = slant height from base half-width... read s^2=h^2+(b)^2? test both
b,hh=1.0,1.7
for s,name in ((math.hypot(hh,b),'s=sqrt(h^2+b^2)'),):
    F=s/b; G=4*b/hh; print('CB558 slope identity',name,G*G*(F*F-1))
# CB559 canonical sequence from seed (2,5) mod 9
x=[2,5]
while len(x)<24: x.append((x[-1]+x[-2])%9)
hist=[x.count(r) for r in range(9)]
zeros=[i for i,v in enumerate(x) if v==0]
anti=all((x[i]+x[(i+12)%24])%9==0 for i in range(24))
orients=set()
for s in range(24):
    r=x[s:]+x[:s]; orients.add(tuple(r)); orients.add(tuple(r[::-1]))
print('CB559 seq',x,'hist',hist,'zeros',zeros,'antipodal',anti,'distinct dihedral images',len(orients),'9^12',9**12,'9^24',9**24)
# CB560 four consecutive six-block sums at phases 0..5
print('CB560 blocks',[[sum(x[(p+6*j+i)%24] for i in range(6))%9 for j in range(4)] for p in range(6)])
c=.525
print('CB560 cubits',[round(v/c,6) for v in (44.7,52.5,30.45,7.35)],'residual 44.7-85c',round(44.7-85*c,6))
print('CB561 7c',7*c,'residual',round(3.68-7*c,6),'pct',round((3.68-7*c)/(7*c)*100,6),'unit',3.68/7,'10c',10*c,
      '10/7 vs sqrt2 %',round((10/7/math.sqrt(2)-1)*100,6),'vs phi %',round((10/7/((1+5**.5)/2)-1)*100,6))
dr=lambda n:1+((n-1)%9)
L1=[24,12,6,4,10,58,100,14,7,440,280,220,451,48]; L2=[1800,1922256,8064,193,406,258048,262144,1608,314928,432,11664,567,302]
print('CB562 roots',[dr(n) for n in L1],[dr(n) for n in L2])
from fractions import Fraction
fr=Fraction(193*100,406); print('CB562 percent exact',fr)
for p in range(7):
    s=f'{193/406*100:.{p}f}'; print(p,s,dr(int(s.replace('.',''))))
