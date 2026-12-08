from omega_penrose_reuse import tiling
from random import Random
from time import perf_counter
from statistics import median

def classify(A,D):
 c=[0]*len(A); levels=[]
 for _ in range(D):
  keys=[tuple(sorted(c[u] for u in a)) for a in A]; unique=list(dict.fromkeys(keys)); ids={k:i for i,k in enumerate(unique)};c=[ids[k] for k in keys];levels.append((unique,c))
 return levels

def direct(A,D,seed):
 v=[seed]*len(A)
 for _ in range(D):v=[sum(v[u] for u in a) for a in A]
 return v

def reuse(L,seed):
 v=[seed]
 for keys,c in L:v=[sum(v[u] for u in k) for k in keys]
 return [v[i] for i in c]

def timed(f):
 t=perf_counter();r=f();return r,perf_counter()-t

def main():
 P=tiling(12);n=len(P);r=Random(42);R=[set() for _ in P];target=sum(map(len,P))//2
 while target:
  a,b=r.randrange(n),r.randrange(n)
  if a!=b and b not in R[a]:R[a].add(b);R[b].add(a);target-=1
 T=[[(i//63*63+(i+1)%63),(i//63*63+(i-1)%63),(i+63)%3969,(i-63)%3969] for i in range(3969)]
 for name,A in [('Penrose',P),('periodic',T),('random',R)]:
  ts=[]
  for _ in range(5):
   L,c=timed(lambda:classify(A,8));x,d=timed(lambda:direct(A,8,1));y,u=timed(lambda:reuse(L,1))
   if x!=y:raise RuntimeError(name)
   ts.append((c,d,u))
  c,d,u=map(median,zip(*ts));print(name,len(A),sum(map(len,A)),len(L[-1][0]),'ms',*[round(t*1000,3) for t in (c,d,u)],'break-even',c/(d-u) if d>u else 'none')
if __name__=='__main__':main()
