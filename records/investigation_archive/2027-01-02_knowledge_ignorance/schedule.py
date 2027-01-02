from itertools import combinations,product
for mode in ['hold','switch']:
 def marks(a,b,u,c):
  for j in range(12):
   yield a
   s=u if j<c or c==10 and mode=='hold' else -u
   a,b=s*b%9,s*(a+b)%9
 words={bytes(marks(*h)) for h in product(range(9),range(9),(1,2,4,5,7,8),(2,4,6,8,10))}
 def works(J):
  s=set()
  for w in words:
   z=bytes(w[j] for j in J)
   if z in s:return False
   s.add(z)
  return True
 essential=[j for j in range(12) if not works([k for k in range(12) if k!=j])]
 for n in range(len(essential),13):
  good=[J for J in combinations(range(12),n) if set(essential)<=set(J) and works(J)]
  if good:break
 print(mode,essential,n,len(good),good[:4])
