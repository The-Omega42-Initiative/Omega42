import pentome_candidate_v02 as V
from collections import Counter
from functools import lru_cache
from itertools import product,combinations
for n,multi,h in [(4,True,11),(6,False,12)]:
    S,M=V.menu(n,multi); N=len(S); full=(1<<N)-1
    @lru_cache(None)
    def policy(A,B,q):return V.choose(A,B,q,M,full)
    hist=Counter()
    for i in range(N):
        for lie in range(h+1):
            A,B=full,0;t=[]
            for k in range(1,h+1):
                if (A|B).bit_count()<=1:break
                mask=policy(A,B,h-k+1); yes=bool(mask&(1<<i))^(k==lie);t.append(yes)
                A,B=V.transition(A,B,mask if yes else full^mask)
            assert A|B==1<<i;hist[len(t)]+=1
    assert N*h>2**(h-1)
    # actual public request interface replay of one path
    r=V.execute({'op':'weighted_inquire','params':{'depth':n,'multi':multi,'horizon':h,'transcript':t}})
    assert r['result']['compatible']==[list(S[-1][:2])]
    print('weighted',N,len(M),sum(hist.values()),dict(sorted(hist.items())))
# Exhaustively compare graph feasibility and single-fault repairs to brute force.
checks=0; consistent=0; repairs=0
for n in (3,4):
    pairs=list(combinations(range(n),2))
    # each edge absent or labelled 0,1,2; 4^6 = 4096 for n=4
    potentials=list(product(range(3),repeat=n))
    for labels in product(range(-1,3),repeat=len(pairs)):
        E=[(u,v,d) for (u,v),d in zip(pairs,labels) if d>=0]
        r=V.graph({'vertices':n,'modulus':3,'edges':E,'repair':True})
        solutions=[z for z in potentials if all((z[v]-z[u])%3==d for u,v,d in E)]
        assert r['consistent']==bool(solutions) and int(r['solution_count'])==len(solutions)
        if not solutions:
            expected={(i,(z[v]-z[u])%3) for i,(u,v,d) in enumerate(E) for z in potentials if all(j==i or (z[b]-z[a])%3==x for j,(a,b,x) in enumerate(E))}
            assert {(a['edge'],a['replacement']) for a in r['single_edge_repairs']}==expected
            repairs+=len(expected)
        consistent+=bool(solutions);checks+=1
print('graph',checks,'consistent',consistent,'repair_candidates',repairs)
for req in [{'op':'graph','params':{'vertices':3,'modulus':3,'edges':[[0,0,1]]}},{'op':'weighted_inquire','params':{'depth':5,'multi':True,'horizon':11}},{'op':'weighted_inquire','params':{'depth':4,'horizon':11,'transcript':[1]}}]:assert V.execute(req)['execution']=='NOT COMPUTED'
print('invalid 3')
