"""Run with Python 3.9+ from the checkout or extracted review tree."""
from pathlib import Path
import sys, runpy
from itertools import combinations, product
sys.path.insert(0, str(Path(__file__).resolve().parents[3]/'runtime/pentome/instruments'))
import omegacompletion_ext as X

def require(test):
    if not test:
        raise ValueError("independent replay failed")

total = 0
for k in range(1,4):
    m=3**k
    states=list(product(range(m),repeat=2))
    rows=[]
    for t in range(12):
        rows.append([a for a,b in states])
        states=[(b,(a+b)%m) for a,b in states]
    for n in range(1,5):
        for times in combinations(range(12),n):
            p=X.observation_profile(times,k)
            obs=[rows[t] for t in times]
            joint=list(zip(*obs))
            require(len(set(joint))==p['pooled'])
            seen={0}
            while True:
                old=len(seen)
                for r in obs:
                    reached={r[i] for i in seen}
                    seen.update(i for i,v in enumerate(r) if v in reached)
                if len(seen)==old: break
            require(p['common']*len(seen)==m*m)
            h=p['pooled_alphabet']
            if h:
                v=[x%h for x in rows[p['supplemental_time'] or 0]]
                require(len(set(zip(joint,v)))==p['pooled']==m*h)
                for r in obs:
                    require(len(set(zip(r,v)))==p['pooled'])
            total+=1
    if m==9:
        for n in range(1,13):
            q=X.broadcast_plan(n)
            for t,table in enumerate(q['decoder']):
                for i,label in enumerate(q['labels']):
                    require(table[rows[t][i],label]==divmod(i,9))
for m in range(3,502,2):
    r=X.fourth_observer(m)
    require(r['twice_sum_mod']==sum(2*i*i for i in range(m))%m)
    require((r['four_exact']==m)==(m%3!=0))
for bad in (0,2,4,True,3.5):
    try: X.fourth_observer(bad)
    except ValueError: pass
    else: raise ValueError("bad modulus accepted")
g=X.generator_audit()
require(g['projective']==[(0,u,u,u) for u in [1,2,4,5,7,8]])
require(g['calibrated']==[(0,1,1,1)] and len(g['determinant_minus_one'])==2)
print("PASS",total,"schedules, 6318 decodes, 250 moduli, invalid inputs, scalar audit")
runpy.run_path(str(Path(__file__).parents[1]/'2027-01-01_knowledge_atlas/broadcast.py'),run_name='__main__')
