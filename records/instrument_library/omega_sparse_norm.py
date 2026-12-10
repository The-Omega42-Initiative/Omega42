"""Sparse primitive antipodal graph from normalized recurrence and scalar unit.
All claims conditional on these chosen generators; no spatial/physical identification.
"""
from itertools import product
from collections import Counter, deque


def need(ok, label):
    if not ok: raise RuntimeError(label)


def audit(k):
    m=3**k; q=3**(k-1); L=8*q
    def scale(c,x): return tuple(c*a%m for a in x)
    def neg(x): return scale(-1,x)
    def rep(x): return min(x,neg(x))
    def A(x): return x[1],sum(x)%m
    def N(x): a,b=x; return (a*a+a*b-b*b)%m
    def B(x,y): a,b=x;c,d=y;return (2*a*c+a*d+b*c-2*b*d)%m
    def T(x): return scale(pow(N(x),-1,m),A(x))
    def S(x): return scale(4,x)
    def I(x): n=N(x);return (n-pow(n,-1,m))%m
    X={x for x in product(range(m),repeat=2) if x[0]%3 or x[1]%3}
    need(len(X)==8*q*q,'primitive census')
    for x in X:
        t=T(x);s=S(x)
        need(B(x,t)==1 and N(t)==-pow(N(x),-1,m)%m,'normalized pairing')
        need(T(t)==neg(A(A(x))) and T(s)==scale(pow(4,-1,m),t),'relations')
        need(T(A(x))==neg(A(t)) and I(t)==I(x),'covariance/invariant')
    unseen=set(X);sizes=Counter();labels=set()
    while unseen:
        x=min(unseen); walk=[];y=x
        while y in unseen:
            unseen.remove(y);walk.append(y);y=T(y)
        need(y==x and len(walk)==L and walk[L//2]==neg(x),'T cycle')
        need(I(x) not in labels and all(I(z)==I(x) for z in walk),'cycle labels')
        labels.add(I(x));sizes[len(walk)]+=1
    need(labels==set(range(0,m,3)) and sizes=={L:q},'cycle census')
    # Normal form T^i S^j x0 (i,j). Antipodal quotient uses i mod L/2.
    base=(1,0);table={};reverse={}; x=base
    for j in range(q):
        y=x
        for i in range(L):
            need(y not in reverse,'normal form collision')
            table[i,j]=y;reverse[y]=(i,j);y=T(y)
        need(y==x,'T closure');x=S(x)
    need(x==base and set(reverse)==X,'transitive normal form')
    H=L//2;Q={rep(x) for x in X}; adj={x:set() for x in Q}
    for i in range(H):
        for j in range(q):
            x=table[i,j];r=rep(x)
            need(rep(T(x))==rep(table[(i+1)%H,j]),'T grid')
            need(rep(S(x))==rep(table[i,(j+(-1)**i)%q]),'S grid')
            for y in (T(x),S(x)):
                s=rep(y)
                if s!=r:adj[r].add(s);adj[s].add(r)
            # Lift each grid rectangle via T,S with inversion on odd T steps.
            need(T(S(x))==scale(pow(4,-1,m),T(x)),'mixed square flat')
    need(len(Q)==4*q*q and set(map(len,adj.values()))=={2 if q==1 else 4},'degree')
    # A acts on quotient preserving both edge types, because AT=-TA and AS=SA.
    for x,ns in adj.items():
        need({rep(A(y)) for y in ns}==adj[rep(A(x))],'A graph covariance')
    d={rep(base):0};todo=deque(d)
    while todo:
        x=todo.popleft()
        for y in adj[x]:
            if y not in d:d[y]=d[x]+1;todo.append(y)
    need(len(d)==len(Q) and max(d.values())==2*q+q//2,'diameter')
    # Gauge seam: T quotient loop lifts to -x, S loop to x; mixed squares close.
    for j in range(q):need(T(table[H-1,j])==neg(table[0,j]),'T seam')
    for i in range(H):need(S(table[i, (q-1)*(-1)**i%q])==table[i,0],'S closure')
    print('depth',k,'primitive',len(X),'T cycles',q,'period',L,'quotient',len(Q),'degree',len(next(iter(adj.values()))),'diameter',max(d.values()))


if __name__=='__main__':
    for k in range(1,6):audit(k)
    print('SPARSE NORM PASS depths 1-5')
