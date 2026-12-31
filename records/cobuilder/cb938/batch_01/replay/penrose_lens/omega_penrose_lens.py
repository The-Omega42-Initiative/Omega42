"""Exact Boolean binary-constraint composition benchmark, not spatial tiling."""
from itertools import product
from random import Random

def brute(n, edges):
    visits=0
    for x in product(range(2),repeat=n):
        visits+=1
        if all((x[i]^x[j])==p for i,j,p in edges): return x,visits
    return None,visits

def compose(n,edges):
    adj=[[] for _ in range(n)]
    for i,j,p in edges: adj[i].append((j,p));adj[j].append((i,p))
    x=[None]*n; visits=0
    for i in range(n):
        if x[i] is not None: continue
        x[i]=0; stack=[i]
        while stack:
            u=stack.pop()
            for v,p in adj[u]:
                visits+=1; y=x[u]^p
                if x[v] is None: x[v]=y;stack.append(v)
                elif x[v]!=y:return None,visits
    return tuple(x),visits

def test():
    r=Random(42); totals=[0,0]; counts=[0,0]
    for n in (8,12,16):
        for k in range(40):
            hidden=[r.randrange(2) for _ in range(n)]
            e=[(i,i+1,hidden[i]^hidden[i+1]) for i in range(n-1)]
            e.append((0,n-1,hidden[0]^hidden[-1]^(k%2)))
            a,b=brute(n,e);c,d=compose(n,e)
            if (a is None)!=(c is None) or (c is not None and not all(c[i]^c[j]==p for i,j,p in e)):raise RuntimeError('mismatch')
            totals[0]+=b;totals[1]+=d;counts[int(c is None)]+=1
        print(n,totals,counts)
    print('PASS',sum(counts),'cases; candidate assignments vs directed edge inspections',totals)
if __name__=='__main__':test()
