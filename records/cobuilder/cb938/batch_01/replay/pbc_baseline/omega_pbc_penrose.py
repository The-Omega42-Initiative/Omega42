"""PBC v0.2: cached region parity, exact counts and witnesses; benchmark controls."""
from collections import deque
from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1]/'cobuilder'), str(HERE/'tome_recovery')]
from omega_penrose_reuse import tiling


def require(ok, label):
    if not ok: raise RuntimeError(label)


def solve(n, edges):
    adj = [[] for _ in range(n)]
    for u,v,b in edges:
        adj[u].append((v,b)); adj[v].append((u,b))
    root = [-1]*n; offset = [0]*n; count = 0
    for i in range(n):
        if root[i] >= 0: continue
        root[i] = count; count += 1; stack = [i]
        while stack:
            u = stack.pop()
            for v,b in adj[u]:
                s = offset[u]^b
                if root[v] < 0:
                    root[v] = root[u]; offset[v] = s; stack.append(v)
                elif offset[v] != s: return None
    return count, root, offset


def partition(A, width=5):
    d = [-1]*len(A); part = [-1]*len(A); shift = 0
    for start in range(len(A)):
        if d[start] >= 0: continue
        d[start] = 0; queue = deque([start]); high = 0
        while queue:
            u = queue.popleft(); band = d[u]//width
            part[u] = shift+band; high = max(high,band)
            for v in A[u]:
                if d[v] < 0: d[v] = d[u]+1; queue.append(v)
        shift += high+1
    return part


class Cached:
    def __init__(self, n, internal, cross_pairs):
        s = solve(n,internal)
        self.static_bad = s is None
        if self.static_bad: return
        self.k,self.root,self.offset = s
        self.cross = [(self.root[u],self.root[v],self.offset[u]^self.offset[v]) for u,v in cross_pairs]

    def run(self, bits, witness=False):
        if self.static_bad: return 0,None
        require(len(bits)==len(self.cross),'cross length')
        s = solve(self.k,[(u,v,b^t) for (u,v,t),b in zip(self.cross,bits)])
        if s is None: return 0,None
        k,_,x = s
        return 2**k, tuple(x[r]^o for r,o in zip(self.root,self.offset)) if witness else None


def check(A, name):
    n=len(A); E=sorted((u,v) for u,ns in enumerate(A) for v in ns if u<v)
    p=partition(A); rng=Random(42); x=[rng.randrange(2) for _ in A]
    internal=[(u,v,x[u]^x[v]) for u,v in E if p[u]==p[v]]
    cross=[(u,v) for u,v in E if p[u]!=p[v]]
    t=perf_counter(); cache=Cached(n,internal,cross); setup=perf_counter()-t
    require(not cache.static_bad,'unexpected static inconsistency')
    # Independent region root flips generate distinct satisfiable queries.
    # Flip one cross edge in alternate cases; direct solver decides consistency.
    samples=[]
    for i in range(40):
        z=[rng.randrange(2) for _ in range(max(p)+1)]
        bits=[x[u]^x[v]^z[p[u]]^z[p[v]] for u,v in cross]
        if i%2 and bits: bits[rng.randrange(len(bits))]^=1
        samples.append(bits)
    direct_t=[]; cached_t=[]; witness_t=[]; sat=0
    for bits in samples:
        full=internal+[(u,v,b) for (u,v),b in zip(cross,bits)]
        t=perf_counter(); d=solve(n,full); direct_t.append(perf_counter()-t)
        expected=0 if d is None else 2**d[0]
        t=perf_counter(); c,_=cache.run(bits); cached_t.append(perf_counter()-t)
        t=perf_counter(); cw,w=cache.run(bits,True); witness_t.append(perf_counter()-t)
        require(c==cw==expected,'count disagreement')
        require((w is None)==(expected==0),'witness status')
        if w is not None:
            require(all(w[u]^w[v]==b for u,v,b in full),'witness invalid'); sat+=1
    print(name, 'V',n,'E',len(E),'regions',len(set(p)),'cross',len(cross),'roots',cache.k,'sat',sat)
    print('ms setup/direct/cached/witness',*[round(1000*t,4) for t in (setup,median(direct_t),median(cached_t),median(witness_t))])
    return len(samples)


def main():
    P=tiling(12); n=len(P); rng=Random(42); R=[set() for _ in P]; target=sum(map(len,P))//2
    while target:
        u,v=rng.randrange(n),rng.randrange(n)
        if u!=v and v not in R[u]: R[u].add(v); R[v].add(u); target-=1
    T=[[(i//63*63+(i+1)%63),(i//63*63+(i-1)%63),(i+63)%3969,(i-63)%3969] for i in range(3969)]
    count=sum(check(A,name) for name,A in [('Penrose',P),('periodic',T),('random',R)])
    require(Cached(2,[(0,1,0),(0,1,1)],[]).run([])==(0,None),'static contradiction')
    c=Cached(3,[(0,1,0)],[(1,2)])
    require(c.run([1],True)==(2,(0,0,1)),'small witness')
    require(Cached(3,[],[]).run([])[0]==8,'isolated count')
    print('PBC PENROSE PASS',count,'queries; 3 controls')

if __name__=='__main__': main()
