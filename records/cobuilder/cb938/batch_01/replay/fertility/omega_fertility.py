from itertools import product
def census(c,m):
 seen=set();hist={};eligible=0
 for a,b in product(range(m),repeat=2):
  if (a,b)==(0,0) or (a,b) in seen:continue
  x=(a,b);orb=[]
  while x not in seen:
   seen.add(x);orb.append(x);x=(x[1],(x[0]+c*x[1])%m)
  L=len(orb);hist[L]=hist.get(L,0)+1
  if L%2==0 and orb[L//2]==(-a%m,-b%m):eligible+=L
 return hist,eligible
if __name__=='__main__':
 for c in range(1,13):
  print(c,[census(c,m) for m in (3,9,27,81)])
