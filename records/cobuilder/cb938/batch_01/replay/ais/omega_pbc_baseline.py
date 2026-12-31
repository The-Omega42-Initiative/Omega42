"""Stronger PBC control: cache direct graph adjacency, not regional solutions."""
from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from omega_pbc_penrose import tiling,partition,Cached,require

class Direct:
    def __init__(self,n,internal,cross):
        self.adj=[[] for _ in range(n)]
        for u,v,b in internal:
            self.adj[u].append((v,b,-1));self.adj[v].append((u,b,-1))
        for i,(u,v) in enumerate(cross):
            self.adj[u].append((v,0,i));self.adj[v].append((u,0,i))
    def run(self,bits):
        x=[-1]*len(self.adj);c=0
        for i in range(len(x)):
            if x[i]>=0:continue
            c+=1;x[i]=0;stack=[i]
            while stack:
                u=stack.pop()
                for v,b,j in self.adj[u]:
                    t=x[u]^(b if j<0 else bits[j])
                    if x[v]<0:x[v]=t;stack.append(v)
                    elif x[v]!=t:return 0,None
        return 2**c,tuple(x)

def main():
    A=tiling(12);n=len(A);E=sorted((u,v) for u,ns in enumerate(A) for v in ns if u<v)
    p=partition(A);r=Random(42);x=[r.randrange(2) for _ in A]
    for mode in ('regional','all_edges_variable'):
        fixed=[(u,v,x[u]^x[v]) for u,v in E if mode=='regional' and p[u]==p[v]]
        cross=[(u,v) for u,v in E if mode!='regional' or p[u]!=p[v]]
        t=perf_counter();d=Direct(n,fixed,cross);dt=perf_counter()-t
        t=perf_counter();c=Cached(n,fixed,cross);ct=perf_counter()-t
        times={True:([],[]),False:([],[])}
        for i in range(40):
            z=[r.randrange(2) for _ in range(max(p)+1)]
            bits=[x[u]^x[v]^z[p[u]]^z[p[v]] for u,v in cross]
            if i%2:bits[r.randrange(len(bits))]^=1
            t=perf_counter();a,w=d.run(bits);t1=perf_counter()-t
            t=perf_counter();b,v=c.run(bits,True);t2=perf_counter()-t
            require(a==b,'count mismatch')
            if b:
                require(all(v[u]^v[j]==s for u,j,s in fixed),'fixed witness')
                require(all(v[u]^v[j]==s for (u,j),s in zip(cross,bits)),'cross witness')
            times[bool(a)][0].append(t1);times[bool(a)][1].append(t2)
        print(mode,'fixed',len(fixed),'variable',len(cross),'roots',c.k,'setup ms',round(dt*1000,4),round(ct*1000,4))
        for status,(a,b) in times.items():
            if a:print('sat' if status else 'unsat',len(a),'direct/cached witness ms',round(median(a)*1000,4),round(median(b)*1000,4))
    print('PBC BASELINE PASS 80 queries')

if __name__=='__main__':main()
