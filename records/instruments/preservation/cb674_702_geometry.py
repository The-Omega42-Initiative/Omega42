"""CB674; python3 cb674_702_geometry.py"""
from collections import Counter
m=81
def mul(x,y):
 a,b=x;c,d=y
 return ((a*c+b*d)%m,(a*d+b*c+b*d)%m)
s=[(1,0)]
for i in range(26):s.append(mul(s[-1],(13,21)))
assert len(set(s))==27 and mul(s[-1],(13,21))==s[0]
assert all((a*a+a*b-b*b)%m==1 for a,b in s)
from math import gcd
c=Counter(27//gcd(i-j,27) for i in range(27) for j in range(27) if i!=j)
assert c=={3:54,9:162,27:486}
print(c)
