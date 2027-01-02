"""Exact four-observer public codes. Python 3.9+. Translation seeds indexed from i=2."""
from collections import Counter
from itertools import product
SEEDS={
 15:(0,10,8,3,5,11,1,6,12,14,9,7,2),
 21:(0,7,4,1,15,19,16,6,8,9,10,12,2,20,3,17,14,11,18),
 27:(0,21,17,1,5,3,20,7,13,2,8,9,4,19,23,10,14,11,6,25,22,12,18,16,26)
}
def label(m,a,b):
    x,y=b,(a+b)%m
    i=(y-2*x)%m
    if i>=2:return (x-SEEDS[m][i-2])%m
    return m+(((2*x%m)//(m//3)-i)%3)
def verify(m):
    D=[{} for _ in range(4)]
    count=Counter()
    for a,b in product(range(m),repeat=2):
        c=label(m,a,b)
        count[c]+=1
        s=(a,b)
        for table in D:
            key=(a,c)
            if key in table:raise ValueError((key,table[key],s))
            table[key]=s
            a,b=b,(a+b)%m
    if sorted(count.values())!=sorted([m-2]*m+[2*m//3]*3):raise ValueError(count)
    if len(count)!=-(-m*m//(m-2)):raise ValueError('lower bound')
    print(m,len(count),sorted(Counter(count.values()).items()),sum(map(len,D)),'decoded')
if __name__=='__main__':
    for m in SEEDS:verify(m)
