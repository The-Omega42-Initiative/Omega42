import numpy as np
F=[0,1]
for _ in range(60): F.append(sum(F[-2:]))
for k in range(1,9):
 m=3**k
 R=np.zeros((m,m),dtype=bool); R[0,0]=True
 a=np.arange(m)
 for n in range(1,60):
  Q=np.empty_like(R)
  for b in range(m): Q[b,(a+b)%m]=R[:,b]
  Q[:,1:] |= Q[:,:-1].copy(); Q[:,0] |= Q[:,-1] & False
  Q[:,0] |= R[(m-1-a)%m,a]
  R=Q
  count=int(R.sum())
  if count!=F[n+3]-1:
   print(k,n,count,F[n+3]-1,flush=True);break
