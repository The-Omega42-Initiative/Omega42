from itertools import product
W=list(product(range(9),repeat=2))
M=list(product(range(9),repeat=4))
def apply(B,x):
 a,b,c,d=B;u,v=x
 return ((a*u+b*v)%9,(c*u+d*v)%9)
A=(0,1,1,1)
def verify():
 h1={};h2={};hi={}
 for x in W:
  y=apply(A,x);z=apply(A,y)
  C=[B for B in M if apply(B,x)==y]
  D=[B for B in C if apply(B,y)==z]
  E=[B for B in D if (B[0]*B[3]-B[1]*B[2])%3]
  for h,n in [(h1,len(C)),(h2,len(D)),(hi,len(E))]:h[n]=h.get(n,0)+1
  if any(apply(B,t)!=apply(A,t) for B in D for t in (W if any(v%3 for v in x) else [t for t in W if all(v%3==0 for v in t)] if x!=(0,0) else [(0,0)])):raise ValueError('restriction')
 if (h1,h2,hi)!=({81:72,729:8,6561:1},{1:72,81:8,6561:1},{1:72,81:8,3888:1}):raise ValueError('census')
 print(h1,h2,hi)
if __name__=='__main__':verify()
