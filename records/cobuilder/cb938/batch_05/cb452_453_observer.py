# Independent check of CB-452 (participatory observer) and CB-453 (unknown coupling) for F_e(a,b,r)=(b,a+b+e*s,s), s=r+a mod m.
import math
from collections import Counter, defaultdict
def step(a,b,r,e,m): s=(r+a)%m; return b,(a+b+e*s)%m,s
def H(cnt,N): return -sum(c/N*math.log2(c/N) for c in cnt.values())
for m in (3,9,27):
    for e in (0,1,3):
        imgs=set(); rec=defaultdict(list); dist=0
        for a in range(m):
            for b in range(m):
                for r in range(m):
                    x=(a,b,r); imgs.add(step(*x,e,m)); R=[]
                    for i in range(3): x=step(*x,e,m); R.append(x[2])
                    rec[tuple(R)].append((a,b,r))
                    if (e*((r+a)%m))%m: dist+=1
        N=m**3
        # I((a,b); s,t) and with r known; three-record classes
        def MI(keyf,cond=None):
            joint=Counter(); obs=Counter(); ab=Counter()
            for R,L in rec.items():
                for (a,b,r) in L:
                    k=keyf(R,r); joint[(k,a,b)]+=1; obs[k]+=1
            ab=Counter({(a,b):m for a in range(m) for b in range(m)})
            return H(obs,N)+H(ab,N)-H(joint,N)
        print(f"CB452 m={m} e={e} bijective={len(imgs)==N} I1={MI(lambda R,r:R[0]):.6f} I2={MI(lambda R,r:R[:2]):.6f} I2cal={MI(lambda R,r:(R[:2],r)):.6f} I3={MI(lambda R,r:R):.6f} classes3={len(rec)} Pdist={dist}/{N}")
# CB-453: e unknown uniform; readings s,t,u,v,w,z
for m in (3,9,27):
    cls=[defaultdict(list) for _ in range(6)]; bad=0
    for e in range(m):
        for a in range(m):
            for b in range(m):
                for r in range(m):
                    x=(a,b,r); R=[]
                    for i in range(6):
                        x=step(*x,e,m); R.append(x[2])
                    for n in range(6): cls[n][tuple(R[:n+1])].append((e,a,b,r))
    N=m**4
    uniq=[sum(1 for L in c.values() if len(set(z[0] for z in L))==1 for _ in L) for c in cls]
    final=cls[5]; hist=Counter(len(L) for L in final.values())
    state_ok=all(len(set(z[1:] for z in L))==1 for L in final.values())
    resid=sum(len(L)*math.log2(len(L)) for L in final.values())/N
    print(f"CB453 m={m} unique-e after 1..6: {[f'{u}/{N}' for u in uniq]} classes={[len(c) for c in cls]} final hist={dict(sorted(hist.items()))} state recovered={state_ok} residual bits={resid:.11f}")
print("CB453 limit log2(3)/26 =",math.log2(3)/26, " formula m=9:",math.log2(3)*(1/27+1/27**2))
