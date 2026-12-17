"""CB654 | ChatGPT, Omega42. Run python cb654_nonlinear_lens.py.
Exact polynomial observations in Z[phi]/3^k. Minimal all-depth certified subset.
Requires preserved cb653_structural_synthesis.py beside this source for cohort replay."""
import itertools as it
import random, json, time, statistics
from cb653_structural_synthesis import ev, mul, synth, decode
RES=list(it.product(range(3), repeat=2))
PAIRS=list(it.combinations(range(9),2))
FULL=(1<<45)-1

def derivative(p):
    # ev represents coefficients of powers 1..D, so constant is separate.
    return p[0],[(i+1)*p[i] for i in range(1,len(p))]
def dval(p,z,m):
    c,r=derivative(p);a,b=ev(r,z,m);return ((a+c)%m,b)
def masks(bank):
    out=[]
    for p in bank:
        vals=[ev(p,z,3) for z in RES]
        mask=sum(1<<i for i,(a,b) in enumerate(PAIRS) if vals[a]!=vals[b])
        mask|=sum(1<<(36+i) for i,z in enumerate(RES) if dval(p,z,3)!=(0,0))
        out.append(mask)
    return out
def plan(bank):
    ms=masks(bank)
    for n in range(1,len(ms)+1):
        valid=[]
        for ids in it.combinations(range(len(ms)),n):
            v=0
            for i in ids:v|=ms[i]
            if v==FULL:valid.append(ids)
        if valid:return valid
    return []
def lift(bank,ys,k):
    # Enumerate residue classes only. On a singular matching branch abstain;
    # no silently discarded possibility. For each regular class one root of
    # chosen probe may lift, check all remaining equations at final precision.
    m=3**k; roots=[];singular=[]
    for z0 in RES:
        if any(ev(p,z0,3)!=tuple(v%3 for v in y) for p,y in zip(bank,ys)):continue
        r=next((i for i,p in enumerate(bank) if dval(p,z0,3)!=(0,0)),None)
        if r is None:
            if k==1:roots.append(z0)
            else:singular.append(z0)
            continue
        p=bank[r];y=ys[r];d=dval(p,z0,3)
        inverse=next(w for w in RES if mul(d,w,3)==(1,0))
        z=z0;h=3
        while h<m:
            v=ev(p,z,3*h)
            delta=tuple(((y[i]-v[i])//h)%3 for i in (0,1))
            step=mul(inverse,delta,3)
            z=tuple(z[i]+h*step[i] for i in (0,1));h*=3
        if all(ev(p,z,m)==y for p,y in zip(bank,ys)):roots.append(z)
    return roots,singular
def cohort():
    # Reproduce exact CB653 random stream; timing does not affect RNG.
    rng=random.Random(653)
    while True:
        rows=[[rng.randrange(-8,9) for _ in range(6)] for _ in range(7)]
        if any(sum(v!=0 for v in r)<3 for r in rows):continue
        ix,c,n=synth(rows,2)
        if ix is not None and len(ix)>=5:break
    for k in (2,3,4,5,6,20,100):
        m=3**k
        for j in range(200 if k<=6 else 1000):rng.randrange(m);rng.randrange(m)
    for j in range(200):
        bank=[[rng.randrange(-8,9) for _ in range(6)] for _ in range(7)]
        ix,c,_=synth(bank,3)
        yield bank,ix,c
        if ix is not None:
            for _ in range(10):rng.randrange(27);rng.randrange(27)
def run():
    rng=random.Random(654)
    counts={};old={};solved=rescued=tests=0;unresolved=[]
    for j,(bank,ix,c) in enumerate(cohort()):
        old[len(ix) if ix else 0]=old.get(len(ix) if ix else 0,0)+1
        plans=plan(bank)
        n=len(plans[0]) if plans else 0
        counts[n]=counts.get(n,0)+1
        if not plans:unresolved.append(j);continue
        solved+=1;rescued+=ix is None
        chosen=[bank[i] for i in plans[0]]
        for k in (2,3,12,100):
            m=3**k
            for _ in range(10):
                z=(rng.randrange(m),rng.randrange(m))
                assert lift(chosen,[ev(p,z,m) for p in chosen],k)==([z],[])
                tests+=1
        # Independent exhaustive injection check at canonical depth.
        assert len({tuple(ev(p,z,9) for p in chosen) for z in it.product(range(9),repeat=2)})==81
    fresh={};fresh_tests=0
    for _ in range(500):
        bank=[[rng.randrange(-8,9) for _ in range(6)] for _ in range(7)]
        ps=plan(bank);n=len(ps[0]) if ps else 0;fresh[n]=fresh.get(n,0)+1
        if n:
            k=20;m=3**k;z=(rng.randrange(m),rng.randrange(m));pp=[bank[i] for i in ps[0]]
            assert lift(pp,[ev(p,z,m) for p in pp],k)==([z],[]);fresh_tests+=1
    # Controls: injective nonlinear, regular but ambiguous, singular collision.
    for k in (2,3,20,100):
        m=3**k;z=(m-1,m//3)
        p=[[1,3]]
        assert plan(p)==[(0,)] and lift(p,[ev(p[0],z,m)],k)==([z],[])
        p=[[0,1]]
        zz=(1,0);roots,s=lift(p,[ev(p[0],zz,m)],k)
        assert set(roots)=={(1,0),(m-1,0)} and not s and not plan(p)
        p=[[0,0,1]]
        assert not plan(p) and ev(p[0],(0,0),m)==ev(p[0],(m//3,0),m)
        assert lift(p,[(0,0)],k)[1]
    # Timing recovery with same selected channels; compare scan at k2..5.
    bank=next(b for b,ix,c in cohort() if ix is None)
    p=[bank[i] for i in plan(bank)[0]]
    bench=[]
    for k in (2,3,4,5,6,20,100):
        m=3**k;z=(m-2,m//2);ys=[ev(a,z,m) for a in p]
        ts=[];ps=[]
        for _ in range(31):
            t=time.perf_counter_ns();assert plan(bank);ps.append(time.perf_counter_ns()-t)
            t=time.perf_counter_ns();assert lift(p,ys,k)==([z],[]);ts.append(time.perf_counter_ns()-t)
        b={'k':k,'states':str(m*m),'channels':len(p),'plan_ms':statistics.median(ps)/1e6,'lift_ms':statistics.median(ts)/1e6}
        if k<=6:
            t0=time.perf_counter_ns(); matches=[]
            for zz in it.product(range(m),repeat=2):
                if all(ev(a,zz,m)==v for a,v in zip(p,ys)):matches.append(zz)
            b['scan_ms']=(time.perf_counter_ns()-t0)/1e6
            assert matches==[z]
            b['ratio']=b['scan_ms']/(b['plan_ms']+b['lift_ms'])
        bench.append(b)
    return dict(old=old,new=counts,certified=solved,rescued=rescued,unresolved=unresolved,tests=tests,fresh=fresh,fresh_tests=fresh_tests,bench=bench,example_bank=bank,example_selection=plan(bank))
if __name__=='__main__':print(json.dumps(run(),indent=2))
