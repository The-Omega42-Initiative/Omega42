"""CB656: exact canonical-distance certificate, mixed symbol faults, known polynomials.
Standalone Python 3. Run python cb656_fault_tolerant_lens.py.
One symbol is one full ring element; None is known erasure. Distinct channel indices,
equal cost, arbitrary substitutions (not bit flips), fixed acquisition, no iid assumption.
"""
import itertools as it, random, json, statistics, time
from collections import Counter

def mul(x,y,m):
    a,b=x;c,d=y
    return ((a*c+b*d)%m,(a*d+b*c+b*d)%m)
def ev(p,z,m):
    r=(0,0)
    for c in reversed(p):
        a,b=mul(r,z,m);r=((a+c)%m,b)
    return mul(r,z,m)
def der(p,z):
    return ((p[0]+ev([i*p[i-1] for i in range(2,len(p)+1)],z,3)[0])%3,
            ev([i*p[i-1] for i in range(2,len(p)+1)],z,3)[1])
def states(m):return list(it.product(range(m),repeat=2))
RES=states(3); CAN=states(9)
def masks(bank,canonical=True):
    S=CAN if canonical else RES
    pairs=list(it.combinations(range(len(S)),2)); out=[]
    for p in bank:
        v=[ev(p,z,9 if canonical else 3) for z in S]
        a=sum(1<<i for i,(x,y) in enumerate(pairs) if v[x]!=v[y])
        if not canonical:a|=sum(1<<(len(pairs)+i) for i,z in enumerate(RES) if der(p,z)!=(0,0))
        out.append(a)
    full=(1<<(len(pairs)+(0 if canonical else 9)))-1
    return out,full
def covers(ms,full,ids,d):
    levels=[full]+[0]*d
    for i in ids:
        a=ms[i]
        for j in range(d,0,-1): levels[j]|=levels[j-1]&a
    return levels[d]==full
def plan(M,d):
    ms,f=M
    if not covers(ms,f,range(len(ms)),d):return []
    for n in range(d,len(ms)+1):
        good=[ids for ids in it.combinations(range(len(ms)),n) if covers(ms,f,ids,d)]
        if good:return good
def distance(bank,k):
    m=3**k
    rows=[tuple(ev(p,z,m) for p in bank) for z in states(m)]
    return min(sum(a!=b for a,b in zip(x,y)) for x,y in it.combinations(rows,2))
def prepare(bank):
    return [(z,tuple(ev(p,z,9) for p in bank)) for z in CAN]
def recover_one(p,y,z,k):
    # z is residue mod 9, already consistent with y mod 9.
    r=tuple(v%3 for v in z);d=der(p,r)
    inv=next(w for w in RES if mul(w,d,3)==(1,0))
    h=9;m=3**k
    while h<m:
        v=ev(p,z,3*h)
        q=tuple(((y[i]-v[i])//h)%3 for i in (0,1))
        step=mul(inv,q,3);z=tuple(z[i]+h*step[i] for i in (0,1));h*=3
    return z
def decode(bank,table,ys,k,e,s):
    # PRECONDITION: selected bank has certified canonical distance >= 2*e+s+1.
    # Not a validator for uncertified banks or out-of-contract input.
    if k<2 or len(ys)!=len(bank) or sum(y is None for y in ys)>s:return None
    y2=[None if y is None else tuple(v%9 for v in y) for y in ys]
    match=[z for z,row in table if sum(y is not None and y!=v for y,v in zip(y2,row))<=e]
    if len(match)!=1:return None
    a=match[0];r=tuple(v%3 for v in a);found=set()
    for p,y,v in zip(bank,ys,tuple(ev(p,a,9) for p in bank)):
        if y is None or tuple(x%9 for x in y)!=v or der(p,r)==(0,0):continue
        z=recover_one(p,y,a,k)
        if sum(w is not None and ev(q,z,3**k)!=w for q,w in zip(bank,ys))<=e:
            found.add(z);break # certified planner guarantees uniqueness
    return next(iter(found)) if len(found)==1 else None
def damaged(bank,z,k,e,s,rng,stealth=False):
    m=3**k;ys=[ev(p,z,m) for p in bank];ids=rng.sample(range(len(bank)),e+s)
    for i in ids[:s]:ys[i]=None
    for i in ids[s:]:
        # stealth errors share canonical prefix, when k>2.
        a,b=ys[i]
        scale=9 if stealth and k>2 else 1
        da,db=0,0
        while da==0 and db==0:da,db=rng.randrange(m//scale),rng.randrange(m//scale)
        ys[i]=((a+scale*da)%m,(b+scale*db)%m)
    return ys
def scan(bank,ys,k,e):
    m=3**k
    out=[]
    for z in it.product(range(m),repeat=2):
        mismatches=0
        for p,y in zip(bank,ys):
            if y is not None and ev(p,z,m)!=y:
                mismatches+=1
                if mismatches>e:break
        else:out.append(z)
    return out
def run():
    rng=random.Random(656);stats={};total=0;sample=None
    # Independent direct arithmetic witness for Claude's fixed-depth exception.
    example=[[2,-2],[0,1,-2],[2,-2,3]]
    ex=[distance(example,k) for k in (1,2,3)]
    assert ex[0]==0 and ex[1]>=1 and ex[2]>=ex[1]
    # exact depth-2 minimum distances on 200 new seven-polynomial banks.
    contracts=[(0,0),(1,0),(1,1),(2,0)]
    for e,s in contracts:
        stats[f'{e},{s}']={'certified':0,'all_depth_certified':0,'rescued':0,'paired_all_depth_probes':0,'paired_canonical_probes':0,'selected_hist':{},'tests':0}
    depths=(2,3,12,100)
    for i in range(200):
        bank=[[rng.randrange(-8,9) for _ in range(6)] for _ in range(7)]
        c=masks(bank);a=masks(bank,False)
        for e,s in contracts:
            d=2*e+s+1;v=stats[f'{e},{s}'];p=plan(c,d);old=plan(a,d)
            if old:
                v['all_depth_certified']+=1;assert p and len(p[0])<=len(old[0])
                v['paired_all_depth_probes']+=len(old[0]);v['paired_canonical_probes']+=len(p[0])
            if not p:continue
            v['certified']+=1;v['rescued']+=not old
            n=len(p[0]);v['selected_hist'][n]=v['selected_hist'].get(n,0)+1
            pp=[bank[j] for j in p[0]];tab=prepare(pp)
            # Independent brute distance check for selected subset.
            assert distance(pp,2)>=d
            for k in depths:
                for _ in range(5):
                    z=(rng.randrange(3**k),rng.randrange(3**k))
                    ys=damaged(pp,z,k,e,s,rng,stealth=bool(_%2))
                    assert decode(pp,tab,ys,k,e,s)==z
                    v['tests']+=1;total+=1
            if e==1 and s==1 and sample is None:sample=(bank,pp)
    # Targeted mixed-fault certificate for the Claude exception, repeated channels.
    pp=example*4;tab=prepare(pp)
    assert distance(pp,2)>=4 and not plan(masks(pp,False),4)
    adversarial=0
    for z in CAN:
        y=[ev(p,z,9) for p in pp]
        for error,erase in it.permutations(range(len(pp)),2):
            ys=y.copy();ys[erase]=None;ys[error]=((ys[error][0]+1)%9,ys[error][1])
            assert decode(pp,tab,ys,2,1,1)==z;adversarial+=1
    # Insufficiency witness at depth2: construct shared noisy word for nearest pair when d<=2e+s.
    p=[[1],[2],[1,3]];m=9;x=(0,0);z=(1,0);a=[ev(q,x,m) for q in p];b=[ev(q,z,m) for q in p]
    ys=[None,a[1],b[2]]
    assert len(scan(p,ys,2,1))>=2 and not plan(masks(p),4)
    # matched benchmark, including complete planning+table preparation and 31 decode medians.
    bank,p=sample;bench=[]
    for k in (2,3,4,5,6,20,100):
        z=(3**k-1,3**k//2);ys=damaged(p,z,k,1,1,rng,True)
        ta=[];tb=[]
        for _ in range(31):
            t=time.perf_counter_ns();ids=plan(masks(bank),4)[0];pp=[bank[i] for i in ids];tab=prepare(pp);ta.append(time.perf_counter_ns()-t)
            t=time.perf_counter_ns();assert decode(pp,tab,ys,k,1,1)==z;tb.append(time.perf_counter_ns()-t)
        row={'k':k,'channels':len(p),'plan_ms':statistics.median(ta)/1e6,'decode_ms':statistics.median(tb)/1e6}
        if k<=6:
            t=time.perf_counter_ns();assert scan(p,ys,k,1)==[z];row['scan_ms']=(time.perf_counter_ns()-t)/1e6;row['ratio']=row['scan_ms']/(row['plan_ms']+row['decode_ms'])
        bench.append(row)
    return {'cohort':stats,'sampled_recoveries':total,'targeted_fault_positions':adversarial,'claude_example_d1_d2_d3':ex,'bench':bench,'example_bank':sample[0]}
if __name__=='__main__':print(json.dumps(run(),indent=2))
