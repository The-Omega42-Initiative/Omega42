for k in range(1,5):
 m=3**k; inv=(m+1)//2
 for a in range(m):
  for b in range(m):
   for c in range(m):
    u,v,w=(a+b)%m,(b+c)%m,(c+a)%m
    assert tuple(inv*x%m for x in (u+w-v,u+v-w,v+w-u))==(a,b,c)
    assert (u+v+w-2*(a+b+c))%m==0
 print(k,m**3)
