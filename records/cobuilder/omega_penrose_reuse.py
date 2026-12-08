import math,random
from collections import Counter

def tiling(N,seed=1):
 r=random.Random(seed);g=[r.random() for _ in range(4)];g.append(-sum(g));E=[(math.cos(2*math.pi*j/5),math.sin(2*math.pi*j/5)) for j in range(5)];V={};edges=set()
 def vid(K):
  p=tuple(round(sum(K[i]*E[i][d] for i in range(5)),6) for d in (0,1));return V.setdefault(p,len(V))
 for j in range(5):
  for l in range(j+1,5):
   a,b=E[j];c,d=E[l];det=a*d-b*c
   for u in range(-N,N+1):
    for v in range(-N,N+1):
     x=((u-g[j])*d-b*(v-g[l]))/det;y=(a*(v-g[l])-c*(u-g[j]))/det
     K=[math.ceil(x*e+y*f+h) for (e,f),h in zip(E,g)]
     if max(map(abs,K))>N:continue
     C=[]
     for i,h in ((0,0),(1,0),(1,1),(0,1)):
      L=K.copy();L[j]=u+i;L[l]=v+h;C.append(vid(L))
     edges.update(tuple(sorted((C[i],C[(i+1)%4]))) for i in range(4))
 A=[[] for _ in V]
 for u,v in edges:A[u].append(v);A[v].append(u)
 return A

def test(A,depth):
 n=len(A);colors=[0]*n;values=[1];direct=[1]*n
 for t in range(1,depth+1):
  keys=[tuple(sorted(colors[u] for u in a)) for a in A];unique=list(dict.fromkeys(keys));ids={k:i for i,k in enumerate(unique)};colors=[ids[k] for k in keys];values=[sum(values[c] for c in k) for k in unique];direct=[sum(direct[u] for u in a) for a in A]
  if any(values[c]!=d for c,d in zip(colors,direct)):raise RuntimeError('mismatch')
  print(t,n,len(unique),sum(map(len,A)),sum(map(len,unique)))
if __name__=='__main__':
 for N in (4,8,12):
  print('patch',N);test(tiling(N),8)
