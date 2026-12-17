"""CB657: canonical support certificates for overlapping common-source faults.
Requires preserved cb656_fault_tolerant_lens.py alongside. Fixed known polynomial
channels; arbitrary corrupted coordinates within a source's dependency set.
"""
import itertools as it, random, json, time, statistics
from collections import Counter
from cb656_fault_tolerant_lens import ev,der,recover_one,prepare,CAN
def masks(groups):return [sum(1<<i for i in g) for g in groups]
def unions(G,b):
    out={0}
    for _ in range(b):out|={a|g for a in out for g in G}
    return out
def residual_table(n,G,b):
    U=unions(G,b)
    return [min((x&~g).bit_count() for g in U) for x in range(1<<n)]
def pair_supports(bank,k=2):
    m=3**k
    rows=[tuple(ev(p,z,m) for p in bank) for z in it.product(range(m),repeat=2)]
    return {sum(1<<i for i,(a,b) in enumerate(zip(x,y)) if a!=b) for x,y in it.combinations(rows,2)}
def plan(n,D,R,q):
    full=(1<<n)-1
    if any(R[d]<=q for d in D):return []
    for size in range(1,n+1):
        found=[]
        for ids in it.combinations(range(n),size):
            a=sum(1<<i for i in ids)
            if all(R[d&a]>q for d in D):found.append(a)
        if found:return found
def decode(bank,table,ys,k,e,t,G,A):
    # Pre-certified selection A, known erasures represented as None.
    U=unions(G,t)
    def support(row,y):
        return sum(1<<i for i,(a,b) in enumerate(zip(row,y)) if (A>>i)&1 and b is not None and a!=b)
    def fit(d):return any((d&~u).bit_count()<=e for u in U)
    y2=[None if y is None else tuple(a%9 for a in y) for y in ys]
    zz=[z for z,row in table if fit(support(row,y2))]
    if len(zz)!=1:return None
    a=zz[0];r=tuple(v%3 for v in a)
    for i,(p,y) in enumerate(zip(bank,ys)):
        if not ((A>>i)&1) or y is None or tuple(v%9 for v in y)!=ev(p,a,9) or der(p,r)==(0,0):continue
        z=recover_one(p,y,a,k)
        if fit(support([ev(p,z,3**k) for p in bank],ys)):return z
    return None
def corrupt(bank,z,k,G,A,t,u,e,s,rng,stealth):
    m=3**k;ys=[ev(p,z,m) for p in bank]
    ids=rng.sample(range(len(G)),t+u)
    err=0;erase=0
    for i in ids[:t]:err|=G[i]
    for i in ids[t:]:erase|=G[i]
    available=[i for i in range(len(bank)) if (A>>i)&1 and not ((err|erase)>>i)&1]
    # individual faults outside group union; use at most allowance when unavailable
    extra=rng.sample(available,min(e+s,len(available)))
    for i in extra[:s]:erase|=1<<i
    for i in extra[s:]:err|=1<<i
    for i,y in enumerate(ys):
        if not (A>>i)&1 or (erase>>i)&1:ys[i]=None
        elif (err>>i)&1:
            h=9 if stealth and k>2 else 1
            da,db=0,0
            while da==db==0:da,db=rng.randrange(m//h),rng.randrange(m//h)
            ys[i]=((y[0]+h*da)%m,(y[1]+h*db)%m)
    return ys
def run():
    rng=random.Random(657);fault_rng=random.Random(1657);n=10
    G=masks([[0,1,2],[3,4,5],[6,7],[8,9],[2,5,8]]) # known overlapping source 5
    contracts=[(1,0,0,0),(1,0,0,1),(1,0,1,0),(1,1,0,0)] # t,u,e,s
    stats={};Rs={}
    for t,u,e,s in contracts:
        key=f'{t},{u},{e},{s}';Rs[key]=residual_table(n,G,2*t+u)
        # Conservative arbitrary symbol budget: largest union of up to 2t+u groups.
        q=max(x.bit_count() for x in unions(G,2*t+u))+2*e+s
        stats[key]={'group_certified':0,'symbol_certified':0,'rescued':0,'selected_hist':{},'tests':0,'symbol_threshold':q+1}
    for _ in range(100):
        bank=[[rng.randrange(-8,9) for _ in range(6)] for _ in range(n)]
        D=pair_supports(bank);tab=prepare(bank)
        for t,u,e,s in contracts:
            key=f'{t},{u},{e},{s}';v=stats[key];R=Rs[key]
            old=min(x.bit_count() for x in D)>=v['symbol_threshold']
            v['symbol_certified']+=old
            pp=plan(n,D,R,2*e+s)
            if not pp:
                assert not old;continue
            v['group_certified']+=1;v['rescued']+=not old
            A=pp[0];size=A.bit_count();v['selected_hist'][size]=v['selected_hist'].get(size,0)+1
            for k in (2,3,12,100):
                for l in range(5):
                    z=(fault_rng.randrange(3**k),fault_rng.randrange(3**k))
                    ys=corrupt(bank,z,k,G,A,t,u,e,s,fault_rng,l%2)
                    assert decode(bank,tab,ys,k,e,t,G,A)==z
                    v['tests']+=1
    # Repetition vs independent evidence: 7 identical descendants, 2 singleton independent sources.
    bank=[[1]]*9;G2=masks([list(range(7)),[7],[8]]);A=(1<<9)-1
    D=pair_supports(bank);R=residual_table(9,G2,2)
    p=plan(9,D,R,0);assert len(p)==7 and p[0].bit_count()==3
    # All ordered pairs of distinct canonical truth and coherent false reports, replicated source fault.
    raw=good=0;tab=prepare(bank)
    for x,y in it.permutations(CAN,2):
        ys=[y]*7+[x]*2
        raw+=Counter(ys).most_common(1)[0][0]==x
        assert decode(bank,tab,ys,2,0,1,G2,A)==x;good+=1
    # Explicit all-inherited common source: no one-fault certificate exists.
    assert not plan(9,D,residual_table(9,[A],2),0)
    # Exhaustive independent higher-depth support checks on a small bank.
    bank=[[1],[0,1],[0,0,1],[1,3]];H=masks([[0,1],[1,2],[2,3]])
    ds={k:pair_supports(bank,k) for k in (2,3)}
    monotonic=[]
    for b in range(4):
        r=residual_table(4,H,b)
        a,c=(min(r[d] for d in ds[k]) for k in (2,3))
        assert c>=a;monotonic.append([b,a,c])
    return {'cohort':stats,'raw_vote_correct':raw,'provenance_correct':good,'replication_cases':good,'minimal_channels':p[0].bit_count(),'minimal_ties':len(p),'depth_control':monotonic}
if __name__=='__main__':print(json.dumps(run(),indent=2))
