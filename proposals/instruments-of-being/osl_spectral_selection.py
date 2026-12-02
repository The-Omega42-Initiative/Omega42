from fractions import Fraction as F
def spectrum(k):return [(r,F(1,r)+k*r) for r in range(1,27)]
def select(k):
 s=spectrum(k);m=min(v for r,v in s);return [r for r,v in s if v==m]
if __name__=='__main__':
 for k,v in [(F(1,10),[3]),(F(1,12),[3,4]),(F(1,6),[2,3])]:
  if select(k)!=v:raise RuntimeError(k)
 print('rank selection thresholds verified')
