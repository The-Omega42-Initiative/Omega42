for k in range(1,6):
 m=3**k
 H=[(1,1,0),(1,0,1),(0,1,1),(-1,0,0),(0,-1,0),(0,0,-1)]
 synd={}
 for i,col in enumerate(H):
  for e in range(1,m):
   s=tuple(e*x%m for x in col)
   assert s!=(0,0,0) and s not in synd
   synd[s]=(i,e)
 assert len(synd)==6*(m-1)
 print(k,len(synd))
