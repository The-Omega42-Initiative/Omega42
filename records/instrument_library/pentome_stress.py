from pentome_uncertainty import *
from functools import cmp_to_key
from collections import Counter

def run():
 n=6; C=counts(n); L=list(leaves(n)); P=list(map(center,L)); N=len(P)
 ranks=[]
 for f in (lambda p:p[0],lambda p:p[1],lambda p:p[0]+p[1],lambda p:p[0]-p[1]):
  V=list(map(f,P)); order=sorted(range(N),key=cmp_to_key(lambda i,j:(V[i]-V[j]).sign())); R=[0]*N
  for k,i in enumerate(order): R[i]=R[order[k-1]] if k and (V[i]-V[order[k-1]]).sign()==0 else k
  ranks.append(R)
 def tree(S,mode,level=0):
  if len(S)==1:return S[0]
  options=[]
  for a in (range(4) if mode=='minimax' else [level%2,(level+1)%2]):
   for t in sorted({ranks[a][i] for i in S})[:-1]:
    A=tuple(i for i in S if ranks[a][i]<=t); B=tuple(i for i in S if ranks[a][i]>t)
    options.append((max(len(A),len(B)),a,t,A,B))
   if mode!='minimax' and options:break
  _,a,t,A,B=min(options);return (a,t,tree(A,mode,level+1),tree(B,mode,level+1))
 for mode in ('minimax','alternating'):
  T=tree(tuple(range(N)),mode); lengths=[]; robust=[]; checks=0
  for secret in range(N):
   def solve(lie=None,protect=False):
    node=T; reads=0; steps=0; used=False
    def read(v):
     nonlocal reads
     reads+=1;return v^(reads==lie)
    while isinstance(node,tuple):
     a,t,A,B=node;v=ranks[a][secret]<=t; x=read(v);steps+=1
     if protect and not used:
      y=read(v)
      if x!=y:x=read(v);used=True
     node=A if x else B
    return node,reads,steps
   s,_,d=solve();assert s==secret;lengths.append(d)
   s,r,_=solve(protect=True);assert s==secret;robust.append(r)
   for lie in range(1,2*d+2):
    s,r,_=solve(lie,True);assert s==secret;robust.append(r);checks+=1
  print(mode,N,dict(sorted(Counter(lengths).items())),sum(lengths)/N,max(lengths),checks,max(robust))
 checks=0; mx=0
 for i in range(0,N,9):
  t=L[i]
  for p in t:
   out,_=locate(n,box(p,Z),C); ref=[j for j,u in enumerate(L) if inside(u,p)]; assert [j for a,b in out for j in range(a,b)]==ref;checks+=1;mx=max(mx,len(ref))
 print('boundary',checks,mx)
 n=100; C=counts(n);i=C[n][0]//2
 p=center(retrieve(n,i,C));q=center(retrieve(n,i+1,C)); fl=lambda x:float(x.a)+float(x.b)*5**.5
 print('exact distinct',any((a-b).sign() for a,b in zip(p,q)),'naive float',tuple(map(fl,p)),tuple(map(fl,q)))
if __name__=='__main__':run()
