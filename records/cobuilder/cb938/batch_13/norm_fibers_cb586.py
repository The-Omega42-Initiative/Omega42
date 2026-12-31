# Independent: fiber sizes of N(a,b)=a^2+ab-b^2 and of N^2 on units of (Z/3^k)^2.
from collections import Counter
for k in range(1,5):
    m=3**k
    C=Counter((a*a+a*b-b*b)%m for a in range(m) for b in range(m))
    units=[c for c in range(m) if c%3]
    s1=set(C[c] for c in units)
    C2=Counter(((a*a+a*b-b*b)**2)%m for a in range(m) for b in range(m))
    sq=set(C2[c] for c in range(m) if c%3 and C2[c])
    print("k",k,"single-norm unit fiber sizes",s1,"expected",4*3**(k-1),"| squared-norm unit fiber sizes",sq,"expected",8*3**(k-1))
