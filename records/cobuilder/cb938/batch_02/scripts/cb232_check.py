# Independent: CB-232 frequency partition of (Z/3^k)^2 by depth and projective line; A orbit on lines; gauge witness H0 and j.
from collections import defaultdict
def val(x,p=3):
    v=0
    while x%p==0 and v<20: x//=p; v+=1
    return v
for k in range(1,5):
    q=3**k; cls=defaultdict(int)
    for a in range(q):
        for b in range(q):
            if a==0 and b==0: continue
            v=min(val(a) if a else 99, val(b) if b else 99); h=k-v; mh=3**h
            a1,b1=(a//3**v)%mh,(b//3**v)%mh
            # normalize line: scale so first unit coordinate is 1
            if a1%3: inv=pow(a1,-1,mh)
            else: inv=pow(b1,-1,mh)
            cls[(h,(a1*inv)%mh,(b1*inv)%mh)]+=1
    byh=defaultdict(list)
    for (h,a,b),n in cls.items(): byh[h].append(n)
    lay=[(h,len(byh[h]),set(byh[h])) for h in sorted(byh)]
    # A orbit on lines at top depth h=k: (a,b)->(b,a+b) acting on frequency
    mh=q; lines={(h,a,b) for (h,a,b) in cls if h==k}
    def norm(a,b):
        inv=pow(a,-1,mh) if a%3 else pow(b,-1,mh); return (k,(a*inv)%mh,(b*inv)%mh)
    start=next(iter(lines)); x=start; L=0
    while True:
        x=norm(x[2],(x[1]+x[2])%mh); L+=1
        if x==start: break
    print('k',k,'layers (h, lines, rank)',lay,'total sectors',len(cls),'=2(3^k-1)',2*(q-1),'dims',sum(cls.values()),'A cycle length on top lines',L,'of',len(lines))
# gauge witness on 3x3x3 periodic cubic lattice
V=[(x,y,z) for x in range(3) for y in range(3) for z in range(3)]
psi={v:0j for v in V}; psi[(0,0,0)]=0.4; psi[(1,0,0)]=0.4j
H=0.5*0.5*sum(abs(p)**2 for p in psi.values())
for v in V:
    for d in range(3):
        w=list(v); w[d]=(w[d]+1)%3; w=tuple(w)
        H+=0.5*abs(psi[w]-psi[v])**2
j=(psi[(0,0,0)].conjugate()*psi[(1,0,0)]).imag
print('H0',H,'current on link',j,'forward edges',27*3)
