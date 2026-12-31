"""Illustrative labelled Penrose graph: exact reuse across distinct operators."""
from omega_penrose_reuse import tiling
from fractions import Fraction as F

def run(N=8,depth=6):
 A=tiling(N); n=len(A); labels=[int(len(a)>=5) for a in A]
 for mode in ('diffusion','threshold','reinforcement'):
  def step(x,ns):
   avg=sum(ns,F(0))/len(ns) if ns else x
   if mode=='diffusion':return (x+avg)/2
   if mode=='threshold':return F(int(avg>=F(1,2)))
   return (x+avg*avg)/2
  c=labels[:]; vals=[F(0),F(1)]; direct=list(map(F,labels)); count=0
  for t in range(depth):
   keys=[(c[i],tuple(sorted(c[j] for j in a))) for i,a in enumerate(A)]
   unique=list(dict.fromkeys(keys)); ids={k:i for i,k in enumerate(unique)}
   vals=[step(vals[x],[vals[j] for j in ns]) for x,ns in unique]
   c=[ids[k] for k in keys];direct=[step(direct[i],[direct[j] for j in a]) for i,a in enumerate(A)]
   if any(vals[k]!=x for k,x in zip(c,direct)):raise RuntimeError('mismatch')
   count+=len(unique)
  print(mode,n,depth,len(unique),count,n*depth,float(sum(direct)/n))
if __name__=='__main__':run()
