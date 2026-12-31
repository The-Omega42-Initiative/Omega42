"""Independent checks for CB568, CB569/570, CB571/572, CB575, CB577, CB578, CB579, CB580."""
import collections, itertools, math
def H(counter):
    n=sum(counter.values()); return -sum(c/n*math.log2(c/n) for c in counter.values())
def MI(pairs):
    return H(collections.Counter(p[0] for p in pairs))+H(collections.Counter(p[1] for p in pairs))-H(collections.Counter(pairs))
# CB568
tot=0
for q in (3,9,27):
    T=list(itertools.product(range(q),repeat=3)); tot+=len(T)
    Ishared=MI([(z,z) for z,r,s in T]); Iind=MI([(z,r) for z,r,s in T]); Inull=MI([(s,(z+s)%q) for z,r,s in T])
    # conditional I(S;V|Z) = H(S|Z)-H(S|V,Z)
    Icond=math.log2(q)-0  # S=V-Z determined given V,Z
    Hs_given_vz=H(collections.Counter((s,(z+s)%q,z) for z,r,s in T))-H(collections.Counter(((z+s)%q,z) for z,r,s in T))
    print('CB568 q',q,'n',len(T),'I(X;Y) shared',Ishared,'independent',round(Iind,12),'I(S;V)',round(Inull,12),'H(S|V,Z)',round(Hs_given_vz,12))
print('CB568 total',tot)
# CB569: R = ((a+b+s mod q)-a-b) mod m equals s mod m for m=3^j, j=1..k
checks=0
for k in range(1,5):
    q=3**k
    for j in range(1,k+1):
        m=3**j
        for a,b,s in itertools.product(range(q),repeat=3):
            assert (((a+b+s)%q)-a-b)%m==s%m; checks+=1
print('CB569 checks',checks)
# CB571: T_s(a,b)=(b,a+b+s) from seed (2,5)
rows=[]; tot=0
for q in (3,9,27):
    for n in (1,2,3):
        ends=collections.Counter(); cnt=0
        for S in itertools.product(range(q),repeat=n):
            a,b=2%q,5%q
            for s in S: a,b=b,(a+b+s)%q
            ends[(a,b)]+=1; cnt+=1
        tot+=cnt; rows.append((q,n,cnt,len(ends),min(ends.values()),max(ends.values())))
print('CB571',rows,'total',tot)
# CB575: generated coordinates x2..x_{n+1}; fixing endpoint and r earlier coordinates
tot=0; tests=0; byq=collections.Counter()
for q in (3,9,27):
    for n in (2,3,4):
        hist=[]
        for S in itertools.product(range(q),repeat=n):
            a,b=2%q,5%q; xs=[]
            for s in S: a,b=b,(a+b+s)%q; xs.append(b)
            hist.append(xs)
        tot+=len(hist); byq[q]+=len(hist)
        for r_set in itertools.chain.from_iterable(itertools.combinations(range(n-2),r) for r in range(n-1)):
            g=collections.Counter(tuple(x[i] for i in r_set)+tuple(x[n-2:]) for x in hist)
            r=len(r_set)
            assert len(g)==q**(r+2) and set(g.values())=={q**(n-2-r)}; tests+=1
print('CB575 histories',tot,'by q',dict(byq),'subset tests',tests)
# CB577
for q in (3,9,27,81):
    rec=cor=dis=alt=mim=0; n=0
    for a,b,s in itertools.product(range(q),repeat=3):
        c=(a+b+s)%q; R=(c-a-b)%q; n+=1
        rec+= R==s
        Y=(b+c-R)%q; cor+= Y==(a+2*b)%q
        dis+= (b+c)%q==(a+2*b)%q   # feedback disabled (R=0)
        alt+= (b+c-(s+1))%q==(a+2*b)%q
        mim+= (a+2*b)%q==Y
    print('CB577 q',q,'configs',n,'recovered',rec,'corrected',cor,'disabled success',dis,'forced R=s+1 success',alt,'mimic match',mim)
# CB578: fiber sizes of (a, first coord of A^t x)
def fibm(t,q):
    f=[0,1]
    while len(f)<=t+1: f.append((f[-1]+f[-2])%q)
    return f
tot=0
for k in range(1,5):
    q=3**k; P=8*3**(k-1); F=fibm(P+1,q); cnt=collections.Counter(); ok=True
    for t in range(P):
        g=math.gcd(F[t],q) if t>=1 else q
        outs=collections.Counter()
        for a in range(q):
            for b in range(q):
                second=a if t==0 else (F[t-1]*a+F[t]*b)%q
                outs[(a,second)]+=1
        tot+=q*q
        ok&= set(outs.values())=={g} and len(outs)==q*q//g
        cnt[g]+=1
        ok&= (g==1)==(t%4!=0)
    print('CB578 q',q,'counts by g',dict(sorted(cnt.items())),'fiber law and 4|t criterion',ok)
print('CB578 checks',tot)
# v3(F_4m) = 1+v3(m)
def v3(x):
    n=0
    while x%3==0: x//=3; n+=1
    return n
Fz=[0,1]
for i in range(2000): Fz.append(Fz[-1]+Fz[-2])
print('CB578 v3(F_4m)=1+v3(m) for m<=400:',all(v3(Fz[4*m])==1+v3(m) for m in range(1,401)))
# CB579
grand=0
for k in range(1,5):
    q=3**k
    for j in range(0,k+1):
        m=3**j; n=0; guess=fb=0
        fib=collections.Counter()
        for a,b,s in itertools.product(range(q),repeat=3):
            c=(a+b+s)%q; R=((c-a-b)%q)%m; n+=1
            guess+= R==s  # representative guess
            fb+= (b+c-R)%q==(a+2*b)%q
            fib[R]+=1
        grand+=n
        assert set(fib.values())=={q**3//m}
        print('CB579 q',q,'m',m,'n',n,'guess',guess,'feedback',fb,'q^2 m',q*q*m)
print('CB579 total',grand)
# CB580: target b (next first coordinate) from a vs from b; joint (b, a+b) identifies a
tot=0
for q in (3,9,27,81):
    W=[(a,b) for a in range(q) for b in range(q)]; tot+=len(W)
    sa=sum(1 for a,b in W if a==b)  # guess b by a
    best_a=sum(max(collections.Counter(b for a2,b in W if a2==a).values()) for a in range(q))
    joint=len({(b,(a+b)%q) for a,b in W})==len(W)
    single=set(collections.Counter(b for a,b in W).values())
    print('CB580 q',q,'guess-by-a successes',sa,'optimal from a',best_a,'from b',len(W),'joint identifies',joint,'b alone fiber',single)
print('CB580 states',tot)
