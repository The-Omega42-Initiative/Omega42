from verify import *
import random
r=random.Random(4812)
def test():
 for n in range(10000):
  def reading():return r.randrange(24),r.randrange(9)
  q=(r.choice([1,-1]),[reading(),reading()],reading(),1,*reading(),r.randrange(24))
  for j in range(2):
   k,S=geom(q,j)
   assert scan(q,j)==S and verdict(q,S)==k
   if not j:before=set(S)
   else:assert set(S)<=before
 print('20,000 stage checks passed')
test()
