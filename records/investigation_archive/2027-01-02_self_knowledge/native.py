"""No package dependencies. Internal repeat detector, reversal and external comparison."""
from itertools import product
from collections import Counter
def check(x):
    if not x: raise ValueError("failure")
def step(s,m,u=1):
    a,b=s
    return u*b%m,u*(a+b)%m
def factor(k):
    m=3**k
    size=8*3**(k-1)
    states=list(product(range(m),repeat=2))
    def stream(s):
        x=s
        r=[]
        for t in range(size):
            a,b=x
            r.append(int((b-2*a)%m==0))
            x=step(x,m)
        check(x==s)
        return tuple(r)
    code={s:stream(s) for s in states}
    trans={}
    for s,q in code.items():
        nxt=code[step(s,m)]
        check(q[1:]+q[:1]==nxt)
        check(trans.setdefault(q,nxt)==nxt)
    check(len(trans)==len(set(trans.values()))==2*m-1)
    print('mod',m,'states',len(trans),'class sizes',Counter(Counter(code.values()).values()))
    return trans
def C(s):
    a,b=s
    return a,(a-b)%9
def review():
    S=list(product(range(9),repeat=2))
    for a,b in S:
        check(C(((b-a)%9,a))==step(C((a,b)),9,-1))
    for u in (1,2,4,5,7,8):
        extended=set()
        for s,z in product(S,range(9)):
            extended.add((step(s,9,u),(s[0]-z)%9))
        check(len(extended)==729)
        for c in (1,2,4,5,7,8):
            s,z=(0,c),0
            for i in range(3):
                s,z=step(s,9,u),(s[0]-z)%9
            check((z==0)==(u==1))
    print('PASS reversal 81, reversible extension 6 x 729, prepared trials 36')
if __name__=='__main__':
    for k in (1,2,3,4):factor(k)
    review()
