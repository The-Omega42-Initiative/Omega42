"""CB544: exact recurrence identification census, standard library."""
from collections import Counter
from math import factorial

def step(x,n):
    a,b=x
    return b,(a+b)%n

def orbit(x,n):
    out=[]
    while x not in out:
        out.append(x); x=step(x,n)
    return out

def val(a,b,k):
    v=0
    while v<k and a%3==b%3==0:
        a//=3;b//=3;v+=1
    return v

for k in range(1,4):
    n=3**k; census=Counter()
    for a in range(n):
        for b in range(n):
            c=(a+b)%n; d=(b+c)%n
            candidates=[(p,q) for p in range(n) for q in range(n) if (p*a+q*b-c)%n==0 and (p*b+q*c-d)%n==0]
            v=val(a,b,k)
            assert len(candidates)==9**v
            assert all((p-1)%3**(k-v)==(q-1)%3**(k-v)==0 for p,q in candidates)
            census[v]+=1
    print(k,dict(sorted(census.items())))
# CB543 rival check
W=[(a,b) for a in range(9) for b in range(9)]
s=orbit((2,5),9);r=orbit((3,6),9)
assert len(s)==24 and len(r)==8 and not set(s)&set(r)
rev={x:r[i-1] for i,x in enumerate(r)}
B=lambda x:rev.get(x,step(x,9))
assert len({B(x) for x in W})==81
assert all(B(x)==step(x,9) for x in s)
assert sum(B(x)!=step(x,9) for x in W)==8
print('rival PASS; arbitrary permutation completions:',factorial(57))
