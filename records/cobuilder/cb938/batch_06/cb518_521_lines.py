"""Independent checks for CB518 (P0003 half-rank line census), CB520 (P0005 census), CB521 (line union ranks)."""
import collections
def v3(x):
    n=0
    while x and x%3==0: x//=3; n+=1
    return n
for k in range(1,7):
    d=3**k
    # S_k: zero plus vectors whose primitive part reduces mod 3 to a multiple of (0,1) or (1,2)
    S=set()
    for a in range(d):
        for b in range(d):
            if a==0 and b==0: S.add((0,0)); continue
            j=min(v3(a) if a else k, v3(b) if b else k)
            pa,pb=(a//3**j)%3,(b//3**j)%3
            if pa==0 or (pa,pb) in ((1,2),(2,1)): S.add((a,b))
    # orbit of the line through (0,1) under A^-2=(a,b)->(2a-b,-a+b)
    x=(0,1); seen=set(); lines=set(); labels=set()
    while x not in seen:
        seen.add(x); L=frozenset(((i*x[0])%d,(i*x[1])%d) for i in range(d)); lines.add(L); labels|=L
        x=((2*x[0]-x[1])%d,(-x[0]+x[1])%d)
    P1=4*3**(k-1)
    print('k',k,'|S|',len(S),'(d^2+1)/2',(d*d+1)//2,'orbit labels == S',labels==S,'lines in orbit',len(lines),'2*3^(k-1)',2*3**(k-1),'P1 size',P1)
# CB520 census mod 9
d=9; T=lambda x:(x[1],(x[0]+x[1])%d)
orb={}; sizes=[]
for a in range(d):
    for b in range(d):
        if (a,b) in orb: continue
        y=(a,b); n=0
        while y not in orb: orb[y]=len(sizes); y=T(y); n+=1
        sizes.append(n)
W=list(orb)
cross=collections.Counter(sum(1 for x in W if orb[x]!=orb[((T(x)[0]+u[0])%d,(T(x)[1]+u[1])%d)]) for u in W)
nsq=collections.Counter(((a*a+a*b-b*b)**2)%9 for a,b in W)
pairs=set(); fib=collections.Counter()
for x in W:
    tx=T(x); fib[(x[0]%3,tx[0]%3)]+=1
    for y in W:
        ty=T(y); pairs.add((tx,((ty[0]+x[0]%3)%d,ty[1])))
print('CB520 orbit sizes',sorted(sizes),'crossing hist',dict(cross),'N^2 mod 9 hist',dict(sorted(nsq.items())),'coupled distinct',len(pairs),'fibers',dict(collections.Counter(fib.values())),len(fib))
for k in range(1,5):
    d=3**k; T=lambda x:(x[1],(x[0]+x[1])%d); orb={}; cnt=collections.Counter()
    for a in range(d):
        for b in range(d):
            if (a,b) in orb: continue
            y=(a,b); n=0
            while y not in orb: orb[y]=1; y=T(y); n+=1
            cnt[n]+=1
    print('CB520 depth',k,dict(sorted(cnt.items())))
# CB521: lines A^t e1, cumulative label union
for k in range(1,5):
    d=3**k; x=(1,0); seen=set(); cum=[]; U=set(); t=0
    while x not in seen:
        seen.add(x); U|={((i*x[0])%d,(i*x[1])%d) for i in range(d)}; cum.append(len(U)); x=(x[1],(x[0]+x[1])%d)
    # lines distinct = steps until -I : first t with A^t e1 = -e1
    print('CB521 k',k,'period',len(seen),'cum ranks (first 12)',cum[:12],'full at step',cum.index(d*d)+1 if d*d in cum else None)
