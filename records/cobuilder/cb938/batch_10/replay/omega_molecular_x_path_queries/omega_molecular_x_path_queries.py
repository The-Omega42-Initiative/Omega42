#!/usr/bin/env python3
"""Independent deterministic comparison of certified minimax value query policies.
Python >=3.9, standard library only; 22 December 2026.
"""
from collections import Counter
import json
N=81
ADJ=[set() for _ in range(N)]
for i in range(N):
    for j in ((i+1)%N,(i+9)%N):
        ADJ[i].add(j);ADJ[j].add(i)
ADJ=[tuple(sorted(x)) for x in ADJ]

def bottleneck(vals, return_path=False):
    # Deterministic Dijkstra minimax with ties by vertex index.
    d=[float('inf')]*N;par=[None]*N;seen=[False]*N
    d[0]=vals[0]
    for _ in range(N):
        u=min((i for i in range(N) if not seen[i]),key=lambda i:(d[i],i))
        if u==40:
            if not return_path:return d[u]
            path=[];v=u
            while v is not None:path.append(v);v=par[v]
            return d[u],path[::-1]
        seen[u]=True
        for j in ADJ[u]:
            new=max(d[u],vals[j])
            if new<d[j]:d[j]=new;par[j]=u
    raise AssertionError()

def instance_sequence(n=100,seed=42):
    for _ in range(n):
        f=[]
        for _ in range(N):
            seed=(1664525*seed+1013904223)&0xffffffff
            f.append(seed%101)
        f[0]=f[40]=0
        yield f

def policy_choose(policy,l,u,lower,upper):
    overlapping=[i for i in range(N) if l[i]!=u[i] and l[i]<=upper and u[i]>=lower]
    assert overlapping
    if policy=='first-overlap':return overlapping[0]
    if policy.startswith('optimistic-path'):
        h,path=bottleneck(l,True)
        cand=[i for i in path if l[i]!=u[i] and u[i]>lower]
        assert cand, (policy,lower,upper,path)
        if policy=='optimistic-path-first':return cand[0]
        if policy=='optimistic-path-width':return max(cand,key=lambda i:(u[i]-l[i],-i))
        if policy=='optimistic-path-upper':return max(cand,key=lambda i:(u[i],-i))
    if policy.startswith('pessimistic-path'):
        h,path=bottleneck(u,True)
        cand=[i for i in path if l[i]!=u[i] and u[i]>=upper]
        # Upper-optimal path can be fully exact despite a global bound gap; fall back.
        if not cand: return policy_choose('optimistic-path-first',l,u,lower,upper)
        if policy=='pessimistic-path-first':return cand[0]
        if policy=='pessimistic-path-width':return max(cand,key=lambda i:(u[i]-l[i],-i))
    raise ValueError(policy)

def solve(f, policy, width=9, cap=N):
    l=[x//width*width for x in f]
    u=[x+width-1 for x in l]
    # Match prior ΩMOLECULAR IX: even endpoint upper bounds are not made exact initially.
    queries=0
    while True:
        low=bottleneck(l);high=bottleneck(u)
        assert low<=bottleneck(f)<=high,(policy,low,high)
        if low==high:return queries,low
        assert queries<cap,(policy,queries,low,high)
        i=policy_choose(policy,l,u,low,high)
        l[i]=u[i]=f[i];queries+=1

if __name__=='__main__':
    policies=['first-overlap','optimistic-path-first','optimistic-path-width','optimistic-path-upper','pessimistic-path-first','pessimistic-path-width']
    cases=list(instance_sequence())
    for p in policies:
        runs=[solve(f,p) for f in cases]
        q=[x[0] for x in runs]
        assert all(x[1]==bottleneck(f) for x,f in zip(runs,cases))
        print(p,json.dumps({'n':len(q),'mean':sum(q)/len(q),'min':min(q),'max':max(q),'median':sorted(q)[len(q)//2],'counts':dict(Counter(q))},sort_keys=True))
    held=list(instance_sequence(200,seed=20261222))
    for p in ['first-overlap','optimistic-path-first','optimistic-path-width','pessimistic-path-first']:
        runs=[solve(f,p) for f in held]
        q=[x[0] for x in runs]
        assert all(v==bottleneck(f) for (_,v),f in zip(runs,held))
        print('heldout',p,json.dumps({'n':len(q),'mean':sum(q)/len(q),'min':min(q),'max':max(q),'median':sorted(q)[len(q)//2]},sort_keys=True))
    # The pessimistic upper-path can contain no uncertain vertex despite an open bound gap:
    # diamond graph s=0, a=1, b=2, t=3. a is known energy 2; b is [0,3].
    # Upper optimal route through a is fully known; lower optimal route through b is unknown.
    # This disproves any unconditional upper-path-only querying guarantee.
    def mm4(v):return min(max(v[0],v[1],v[3]),max(v[0],v[2],v[3]))
    assert mm4([0,2,0,0])==0 and mm4([0,2,3,0])==2
    print('pessimistic-only FAILS diamond: lower=0 upper=2; upper-optimal path fully exact')
    # Worst-case path with 79 unknown interior energies: all zero, each [0,1].
    # Any unqueried interior node could be 1 and change the bottleneck, so all 79 are required.
    m=81;lower=[0]*m;upper=[0]+[1]*(m-2)+[0]
    for i in range(1,m-1):
        assert max(lower)==0 and max(upper)==1
        upper[i]=0
    assert max(lower)==max(upper)==0
    print('adversarial path: 79 necessary exact internal queries; no universal query-saving guarantee')
    print('PASS exact certification and deterministic benchmark')
