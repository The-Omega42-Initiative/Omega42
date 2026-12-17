"""CB653 candidate, ChatGPT / Omega42. Run: python cb653_structural_synthesis.py.
Known polynomial channels, exact noiseless symbols. No claim of complete synthesis."""
import itertools as it
import random, time, statistics, json
def synth(rows,k):
    """Find a minimum-support unit-pivot formal identity within this solver.
    A failed result is not a nonexistence certificate over the local ring."""
    m=3**k; d=len(rows[0]); target=[1]+[0]*(d-1)
    checks=0
    for n in range(1,len(rows)+1):
        for ids in it.combinations(range(len(rows)),n):
            checks+=1
            a=[[rows[j][i]%m for j in ids]+[target[i]] for i in range(d)]
            p=0; piv=[]
            for j in range(n):
                t=next((t for t in range(p,d) if a[t][j]%3),None)
                if t is None: continue
                a[p],a[t]=a[t],a[p]; u=pow(a[p][j],-1,m)
                a[p]=[x*u%m for x in a[p]]
                for t in range(d):
                    if t!=p:
                        u=a[t][j]; a[t]=[(x-u*y)%m for x,y in zip(a[t],a[p])]
                piv.append(j);p+=1
            c=[0]*n
            for i,j in enumerate(piv):c[j]=a[i][-1]
            if all(sum(c[t]*rows[j][i] for t,j in enumerate(ids))%m==target[i] for i in range(d)):
                return ids,c,checks
    return None,None,checks

def mul(x,y,m):
    a,b=x;c,d=y
    return ((a*c+b*d)%m,(a*d+b*c+b*d)%m)
def ev(row,z,m):
    a=b=0
    for c in reversed(row):
        a,b=mul((a+c,b),z,m)
    return a,b
def decode(c,ys,m):
    return tuple(sum(w*y[i] for w,y in zip(c,ys))%m for i in (0,1))
def brute(rows,ys,m):
    found=[]; calls=0
    for a in range(m):
        for b in range(m):
            for row,y in zip(rows,ys):
                calls+=1
                if ev(row,(a,b),m)!=y:break
            else:found.append((a,b))
    return found,calls

def run():
    rng=random.Random(653)
    # Fresh random polynomial bank, chosen only if it has a certified 5+ channel identity.
    attempts=0
    while True:
        attempts+=1
        rows=[[rng.randrange(-8,9) for _ in range(6)] for _ in range(7)]
        if any(sum(v!=0 for v in r)<3 for r in rows):continue
        ix,c,n=synth(rows,2)
        if ix is not None and len(ix)>=5:break
    out={'bank':rows,'bank_attempts':attempts,'bench':[]}
    for k in (2,3,4,5,6,20,100):
        m=3**k;t=time.perf_counter_ns();ix,c,n=synth(rows,k);plan=(time.perf_counter_ns()-t)/1e6
        assert ix is not None
        selected=[rows[i] for i in ix]
        cases=200 if k<=6 else 1000
        times=[]
        for j in range(cases):
            z=(rng.randrange(m),rng.randrange(m))
            if j==0:z=(0,0)
            if j==1:z=(3%m,0)
            ys=[ev(r,z,m) for r in selected]
            t=time.perf_counter_ns();got=decode(c,ys,m);times.append(time.perf_counter_ns()-t)
            assert got==z
        rec={'k':k,'states':str(m*m),'channels':len(ix),'subsets_checked':n,'plan_ms':plan,'cases':cases,'decode_median_us':statistics.median(times)/1000}
        if k<=6:
            t=time.perf_counter_ns();found,calls=brute(selected,ys,m);elapsed=(time.perf_counter_ns()-t)/1e6
            assert found==[z]
            rec.update(brute_ms=elapsed,brute_calls=calls,ratio=elapsed/(plan+rec['decode_median_us']/1000))
        if k==2:out['certificate']={'ids':ix,'weights_mod9':c}
        out['bench'].append(rec)
    # Negative: no cert and explicit collision; no cert does not imply collision.
    for k in (2,3,4,20):
        m=3**k
        assert synth([[0,0,1]],k)[0] is None
        assert ev([0,0,1],(0,0),m)==ev([0,0,1],(m//3,0),m)
        assert synth([[1,3]],k)[0] is None
        if k<=4:
            assert len({ev([1,3],(a,b),m) for a in range(m) for b in range(m)})==m*m
    # Independent fresh banks, not selected for hard case; validate certificates only.
    checks=solved=0
    for j in range(200):
        bank=[[rng.randrange(-8,9) for _ in range(6)] for _ in range(7)]
        ix,c,_=synth(bank,3);checks+=1
        if ix is None:continue
        solved+=1
        for _ in range(10):
            z=(rng.randrange(27),rng.randrange(27))
            assert decode(c,[ev(bank[i],z,27) for i in ix],27)==z
    out['fresh_banks']={'tested':checks,'certified':solved,'unresolved':checks-solved,'recoveries':solved*10}
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
