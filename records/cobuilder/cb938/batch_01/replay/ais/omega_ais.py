"""ΩAIS v0.1: bounded prepared parity plans, exact cache identity, routing heuristic."""
from collections import OrderedDict
from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter
from itertools import product
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from omega_pbc_penrose import Cached, tiling, partition
from omega_pbc_baseline import Direct
VERSION='1'

def need(ok,msg):
    if not ok: raise ValueError(msg)

class Plan:
    def __init__(self,key,route):
        self.key=key; self.route=route
        _,n,fixed,cross=key
        self.solver=Cached(n,fixed,cross) if route=='regional' else Direct(n,fixed,cross)
    def run(self,bits):
        bits=tuple(bits)
        need(len(bits)==len(self.key[3]) and all(type(b) is int and b in (0,1) for b in bits),'invalid dynamic bits')
        return self.solver.run(bits,True) if self.route=='regional' else self.solver.run(bits)

class Dispatcher:
    def __init__(self,capacity=4):
        need(type(capacity) is int and 1<=capacity<=8,'capacity')
        self.capacity=capacity;self.cache=OrderedDict();self.hits=0;self.misses=0
    def prepare(self,n,fixed,cross,expected_queries=1):
        need(type(n) is int and 1<=n<=10000,'vertex bound')
        need(type(expected_queries) is int and expected_queries>=1,'query estimate')
        need(len(fixed)+len(cross)<=50000,'edge bound')
        def vertex(v):return type(v) is int and 0<=v<n
        F=[];C=[]
        for u,v,b in fixed:
            need(vertex(u) and vertex(v) and type(b) is int and b in (0,1),'invalid fixed edge')
            F.append((min(u,v),max(u,v),b))
        for u,v in cross:
            need(vertex(u) and vertex(v),'invalid variable edge')
            C.append((min(u,v),max(u,v)))
        key=(VERSION,n,tuple(sorted(F)),tuple(C))
        route='regional' if expected_queries>=3 and len(F)>=len(C) and len(F)>0 else 'direct'
        identity=(key,route)
        if identity in self.cache:
            self.hits+=1;self.cache.move_to_end(identity);return self.cache[identity],True
        self.misses+=1;plan=Plan(key,route);self.cache[identity]=plan
        if len(self.cache)>self.capacity:self.cache.popitem(last=False)
        return plan,False

def verify(n,fixed,cross,bits,result,expected):
    count,w=result
    need(count==expected,'count disagreement')
    need((w is None)==(count==0),'witness status')
    if w is not None:
        need(len(w)==n and all(w[u]^w[v]==b for u,v,b in fixed) and all(w[u]^w[v]==b for (u,v),b in zip(cross,bits)),'invalid witness')

def selftest():
    r=Random(52);d=Dispatcher();tests=0
    for i in range(150):
        n=5;F=[(r.randrange(n),r.randrange(n),r.randrange(2)) for _ in range(i%6)];C=[(r.randrange(n),r.randrange(n)) for _ in range(i%4)]
        plan,_=d.prepare(n,F,C,5 if i%2 else 1)
        for bits in product((0,1),repeat=len(C)):
            expected=sum(all(x[u]^x[v]==b for u,v,b in F) and all(x[u]^x[v]==b for (u,v),b in zip(C,bits)) for x in product((0,1),repeat=n))
            verify(n,F,C,bits,plan.run(bits),expected);tests+=1
    d=Dispatcher(2);F=[(0,1,0)];C=[(1,2)]
    a,hit=d.prepare(3,F,C,10);need(not hit,'first hit')
    b,hit=d.prepare(3,[(1,0,0)],C,10);need(hit and a is b,'canonical fixed identity')
    F[0]=(0,1,1);c,hit=d.prepare(3,F,C,10);need(not hit and c is not a,'stale fixed signs')
    need(a.run([0])[1]!=(c.run([0])[1]),'old snapshot changed')
    e,hit=d.prepare(3,F,[(0,2)],10);need(not hit,'stale topology')
    _,hit=d.prepare(3,[(0,1,0)],C,10);need(not hit,'LRU eviction')
    d=Dispatcher();a,_=d.prepare(3,[],[(0,1),(1,2)],1);b,hit=d.prepare(3,[],[(1,2),(0,1)],1);need(not hit and a is not b,'dynamic order')
    for bad in [lambda:a.run([0]),lambda:a.run([0,True]),lambda:d.prepare(3,[(0,4,0)],[],1),lambda:d.prepare(10001,[],[],1)]:
        try:bad()
        except ValueError:continue
        raise RuntimeError('validation failure')
    print('AIS EXACT PASS',tests,'brute cases; cache and validation controls')

def benchmark():
    A=tiling(12);n=len(A);E=sorted((u,v) for u,ns in enumerate(A) for v in ns if u<v);p=partition(A);r=Random(42);x=[r.randrange(2) for _ in A];d=Dispatcher();total=0
    for name,regional,queries in [('stable',True,40),('all-variable',False,40),('one-shot',True,1)]:
        F=[(u,v,x[u]^x[v]) for u,v in E if regional and p[u]==p[v]];C=[(u,v) for u,v in E if not regional or p[u]!=p[v]]
        t=perf_counter();plan,hit=d.prepare(n,F,C,queries);setup=perf_counter()-t
        t=perf_counter();direct=Direct(n,F,C);ds=perf_counter()-t
        times={True:([],[]),False:([],[])}
        for i in range(queries):
            z=[r.randrange(2) for _ in range(max(p)+1)];bits=[x[u]^x[v]^z[p[u]]^z[p[v]] for u,v in C]
            if i%2:bits[r.randrange(len(bits))]^=1
            t=perf_counter();a=direct.run(bits);dt=perf_counter()-t
            t=perf_counter();b=plan.run(bits);at=perf_counter()-t
            verify(n,F,C,bits,b,a[0]);times[bool(a[0])][0].append(dt);times[bool(a[0])][1].append(at);total+=1
        print(name,plan.route,'fixed',len(F),'variable',len(C),'setup direct/ais ms',round(ds*1000,3),round(setup*1000,3))
        for sat,(a,b) in times.items():
            if a:print('sat' if sat else 'unsat',len(a),'direct/ais ms',round(median(a)*1000,3),round(median(b)*1000,3))
    print('AIS BENCH PASS',total,'queries')
if __name__=='__main__':selftest();benchmark()
