"""Proposed AD.TIME: temporal valuation spectrum."""
from collections import Counter
def valuation(n,k):
    r=0
    while r<k and n%3==0:
        n//=3;r+=1
    return r
def verify():
    for k in range(1,7):
        m=3**k; L=4*m//3;a,b=1,0;h=Counter()
        for n in range(L):
            r=valuation(b,k)
            expected=k if n==0 else 0 if n%4 else 1+valuation(n//4,k)
            if r!=expected:raise RuntimeError((k,n,r,expected))
            h[r]+=1
            a,b=b,(a+b)%m
        target={0:3**k,k:1}
        target.update({r:2*3**(k-r-1) for r in range(1,k)})
        if h!=target or b!=0:raise RuntimeError((k,h))
    print("PASS")
if __name__=="__main__":verify()
