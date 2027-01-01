"""Ω42. Exact equality-only inference. Python 3.9+, no dependencies."""
from itertools import combinations, product
from math import gcd
U=(1,2,4,5,7,8)
S=tuple(product(range(9),repeat=2))
def check(b):
    if not b: raise ValueError('check failed')
def orbit(u,state):
    a,b=state
    r=[]
    for t in range(24):
        r.append(a)
        a,b=u*b%9,u*(a+b)%9
    check((a,b)==state)
    check(all(r[i+2]==(u*r[i+1]+u*u*r[i])%9 for i in range(22)))
    return tuple(r)
R={(u,s):orbit(u,s) for u in U for s in S}
def pattern(values):
    seen={}
    return tuple(seen.setdefault(x,len(seen)) for x in values)
def infer(values,units=U):
    """Return all laws and starts consistent with this stable equality record."""
    if not 1<=len(values)<=24: raise ValueError('use 1..24 readings')
    key=pattern(values)
    return [(u,s) for (u,s),r in R.items() if u in units and pattern(r[:len(key)])==key]
def census(units,n):
    groups={}
    for (u,s),r in R.items():
        if u in units:groups.setdefault(pattern(r[:n]),[]).append((u,s))
    return [sum(len(g) for g in groups.values() if {v for v,s in g}=={u}) for u in units]
def ambiguity(units,n,prim):
    d={}
    for (u,s),r in R.items():
        if u in units and (not prim or gcd(9,*s)==1) and s!=(0,0):
            key=pattern(r[:n])
            if key in d and d[key][0]!=u:return d[key],(u,s),key
            d[key]=(u,s)
def verify():
    for n in range(2,11): print(n,census((1,8),n),census(U,n))
    check(census((1,8),9)==[74]*2 and census((1,8),10)==[80]*2)
    check(census(U,10)==[72]*6)
    for u in U:
        for s in S:
            possible=infer(R[u,s][:10])
            d=gcd(9,*s)
            check({v for v,t in possible}=={v for v in U if (u-v)%(9//d)==0})
            if d==1:check({t for v,t in possible}=={tuple(k*x%9 for x in s) for k in U})
    print('9-tick collisions',ambiguity((1,8),9,False),ambiguity(U,9,True))
    x=R[1,(2,5)]
    print('seed',x[:10],pattern(x[:10]),infer(x[:10]))
    print('first unique seed',next(n for n in range(1,11) if len({v for v,s in infer(x[:n])})==1))
    for a,b in S:
        h=(b-a)%9
        check((a,(h+a)%9)==(a,b))
        check(((a+b)%9-b)%9==a)
    print('PASS 486 law-state pairs, 81 memory identities')
if __name__=='__main__': verify()

def verdict(values,claim,units=U):
    """Claim takes (u, initial_pair). Empty records of possibilities are flagged."""
    worlds=infer(values,units)
    if not worlds:return 'incompatible'
    truth={bool(claim(u,s)) for u,s in worlds}
    if len(truth)==2:return 'unresolved'
    return 'entailed' if True in truth else 'excluded'

if __name__=='__main__':
    x=R[1,(2,5)]
    A=lambda u,s:u==1
    check(verdict(x[:8],A)=='unresolved')
    check(verdict(x[:9],A)=='entailed')
    check(verdict(x[:10],lambda u,s:s==(2,5))=='unresolved')
    check(verdict(x[:10],lambda u,s:u==8)=='excluded')
    check(verdict([0]*9+[1],A)=='incompatible')
    for u in U:
        for s in S:
            for t in (0,1,2,6,17,23):
                r=R[u,s]
                rot=r[t:]+r[:t]
                check(pattern(rot)==pattern(tuple((5*v+4)%9 for v in rot)))
    print('PASS four verdicts and stable symbol renaming')
