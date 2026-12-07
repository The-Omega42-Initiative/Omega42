from itertools import product
def census(c,m=9):
 seen=set();hist={};eligible=True
 for a,b in product(range(m),repeat=2):
  if (a,b)==(0,0) or (a,b) in seen:continue
  x=(a,b);orb=[]
  while x not in seen:
   seen.add(x);orb.append(x);x=(x[1],(x[0]+c*x[1])%m)
  L=len(orb);hist[L]=hist.get(L,0)+1
  eligible &= L%2==0 and orb[L//2]==(-a%m,-b%m)
 return hist,eligible
if __name__=='__main__':
 for c in (1,2,3,4,5,7,10):print(c,census(c))
