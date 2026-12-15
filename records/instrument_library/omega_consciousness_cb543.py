"""CB543: exact finite aperture and rival-law checks; standard library."""
from collections import Counter
def step(x,n):
    a,b=x
    return b,(a+b)%n
def orbit(x,n):
    out=[]
    while x not in out:
        out.append(x); x=step(x,n)
    return out
for k in range(1,5):
    n=3**k
    for j in range(1,k+1):
        q=3**j
        counts=Counter()
        for a in range(n):
            for b in range(n):
                x=(a,b); history=[]
                for t in range(8*3**(k-1)):
                    history.append(x[0]%q); x=step(x,n)
                counts[tuple(history)]+=1
        assert len(counts)==q*q and set(counts.values())=={(n//q)**2}
        print(k,j,len(counts),(n//q)**2)
W=[(a,b) for a in range(9) for b in range(9)]
train=orbit((2,5),9); held=orbit((3,6),9)
assert len(train)==24 and len(held)==8 and not set(train)&set(held)
reverse={x:held[i-1] for i,x in enumerate(held)}
rival=lambda x:reverse.get(x,step(x,9))
assert len({rival(x) for x in W})==81
assert all(rival(x)==step(x,9) for x in train)
assert sum(rival(x)!=step(x,9) for x in W)==8
print("PASS")
