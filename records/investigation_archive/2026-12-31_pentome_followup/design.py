from scipy.stats import binom
import numpy as np
# Paired endpoint, D discordant tasks; under alternative B wins (d+delta)/2d of discordances.
def power(n,d,delta,alpha=.005):
 D=np.arange(n+1)
 c=binom.isf(alpha/2,D,.5).astype(int)+1
 p=.5+delta/(2*d)
 return binom.pmf(D,n,d)@(binom.sf(c-1,D,p)+binom.cdf(D-c,D,p))
for n in (768,960,1152):
 for d in (.2,.3,.4):
  print(n,d,[(delta,round(power(n,d,delta),4)) for delta in (.06,.07,.08)])
a=[(h,r,12-h-r) for h in range(13) for r in range(13-h)]
def scores(h,r,e):return 4*h+r,2*h+4*r+e,h+2*r+4*e
print('CB252',len(a),max(min(scores(*x)) for x in a),[x for x in a if min(scores(*x))>=24])
assert len(set(map(lambda z:scores(*z),a)))==91
assert all(not any(all(i>=j for i,j in zip(scores(*x),scores(*y))) for x in a if x!=y) for y in a)
