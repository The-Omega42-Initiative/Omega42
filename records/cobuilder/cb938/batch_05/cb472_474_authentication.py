# Independent check of CB-472 (passive law identification), CB-473 (minimal pulse), CB-474 (two unknown coefficients).
from collections import Counter
from math import gcd
# CB-472
tot={'u':0,'a':0}
for k in (1,2,3,4):
    m=3**k
    t1={b:sum(1 for t in range(m) if t*b%m==0) for b in range(m)}
    t2={(b,c):sum(1 for t in range(m) if t*b%m==0 and t*c%m==0) for b in range(m) for c in range(m)}
    h3=Counter(); h4=Counter(); amb=0; uniq=0
    for a in range(m):
        for b in range(m):
            for d in range(m):
                c=(a+d*b)%m; h3[t1[b]]+=1; n4=t2[(b,c)]; h4[n4]+=1; uniq+= n4==1; amb+= n4>1
    tot['u']+=uniq; tot['a']+=amb
    f4={3**v:(m*(3**(2*(k-v))-3**(2*(k-v-1))) if v<k else m) for v in range(k+1)}
    f3={3**v:(m*m*2*3**(k-v-1) if v<k else m*m) for v in range(k+1)}
    print(f"CB472 m={m} unique after 3={h3[1]} after 4={uniq} ambiguous={amb} h3={dict(sorted(h3.items()))} h4={dict(sorted(h4.items()))} formulas match: {dict(h4)==f4} {dict(h3)==f3}")
print("CB472 totals unique",tot['u'],"ambiguous",tot['a'],"all",tot['u']+tot['a'])
# brute check at m=27: candidate d sets from 4 readings, and permanence of ambiguity over a full period
m=27; bad=0
def traj(a,b,d,n,m):
    out=[]; 
    for _ in range(n): out.append(a); a,b=b,(a+d*b)%m
    return out
for a in range(m):
    for b in range(m):
        for d in range(m):
            r4=traj(a,b,d,4,m); cands=[e for e in range(m) if traj(a,b,e,4,m)==r4]
            full=[e for e in cands if traj(a,b,e,8*m,m)==traj(a,b,d,8*m,m)]
            bad+= len(cands)!=gcd(gcd(b,(a+d*b)%m),m) or full!=cands
print("CB472 brute m=27: 4-reading candidates = gcd(b,c,m) and identical over 8m steps, failures",bad)
# CB-473
tot=Counter()
for k in (1,2,3,4):
    m=3**k; c=Counter()
    for a in range(m):
        for b in range(m):
            for d in range(m):
                cc=(a+d*b)%m; p=1 if a%3==0 and b%3==0 else 0
                z=(cc+p)%m
                if b%3: dd=(z-p-a)*pow(b,-1,m)%m; nread=3
                else:
                    assert z%3; e=(b+d*z)%m; dd=(e-b)*pow(z,-1,m)%m; nread=4
                c['err']+= dd!=d; c['pulse']+=p; c[nread]+=1; c['tot']+=1
                # fixed +1 pulse strategy
                z1=(cc+1)%m; c['fixed_ok']+= (b%3!=0) or (z1%3!=0)
    tot.update(c); print(f"CB473 m={m}",dict(c))
print("CB473 totals",dict(tot),"mean readings",(3*tot[3]+4*tot[4])/tot['tot'])
# CB-474
def solve(r1,r2,rhs,m):
    (p,q),(s,t)=r1,r2; D=(p*t-q*s)%m; inv=pow(D,-1,m)
    return ((rhs[0]*t-q*rhs[1])*inv%m,(p*rhs[1]-s*rhs[0])*inv%m)
agg=Counter()
for k in (1,2,3):
    m=3**k; c=Counter()
    for a in range(m):
        for b in range(m):
            for u in range(m):
                if u%3==0: continue
                for d in range(m):
                    c['tot']+=1
                    cc=(u*a+d*b)%m
                    if a%3==0 and b%3==0:
                        z=(cc+1)%m; y=(u*b+d*z)%m; w=(u*z+d*y)%m; got=solve((b,z),(z,y),(y,w),m); c['pulse']+=1; c['nonprim']+=1; nr=5
                    else:
                        D=(a*cc-b*b)%m
                        if D%3:
                            e=(u*b+d*cc)%m; got=solve((a,b),(b,cc),(cc,e),m); c['pass']+=1; nr=4
                        else:
                            e=(u*b+d*cc)%m; z=(e+1)%m; y=(u*cc+d*z)%m; got=solve((a,b),(cc,z),(cc,y),m); c['pulse']+=1; c['primblind']+=1; nr=5
                    c['err']+= got!=(u,d); c['maxreads']=max(c['maxreads'],nr)
    agg.update({x:c[x] for x in c if x!='maxreads'}); print(f"CB474 m={m}",dict(c))
print("CB474 aggregate m=3..27",dict(agg))
# passive blindness census by brute (full period comparison)
for m in (3,9):
    laws=[(u,d) for u in range(m) if u%3 for d in range(m)]; c=Counter()
    def hist(a,b,u,d):
        out=[]
        for _ in range(4*m*m): out.append(a); a,b=b,(u*a+d*b)%m
        return tuple(out)
    for a in range(m):
        for b in range(m):
            H=Counter(hist(a,b,u,d) for u,d in laws)
            for u,d in laws:
                uniq=H[hist(a,b,u,d)]==1
                c['passive_unique' if uniq else ('nonprim_blind' if a%3==0 and b%3==0 else 'prim_blind')]+=1
    print(f"CB474 passive census m={m}",dict(c))
