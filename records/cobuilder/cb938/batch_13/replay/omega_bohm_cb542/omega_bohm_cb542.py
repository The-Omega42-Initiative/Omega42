"""CB542 exact finite covariance witness; standard library."""
from collections import Counter
n=9
W=[(a,b) for a in range(n) for b in range(n)]
def A(x): return x[1],(x[0]+x[1])%n
def inv(x): return (x[1]-x[0])%n,x[0]
def orbit(x):
    out=[]
    while x not in out:
        out.append(x); x=A(x)
    return out
remaining=set(W); sizes=[]
while remaining:
    o=orbit(min(remaining)); sizes.append(len(o)); remaining.difference_update(o)
assert sorted(sizes)==[1,8,24,24,24]
f={x:1+(x[0]*7+x[1]*3+x[0]*x[1])%19 for x in W}
g={x:f[inv(x)] for x in W}
def lap(f,D,x):
    return sum(f[((x[0]+d[0])%n,(x[1]+d[1])%n)]-f[x] for d in D)
D=[(1,0),(-1,0),(0,1),(0,-1)]
AD=[A(d) for d in D]
O=orbit((1,0))
assert all(lap(g,AD,x)==lap(f,D,inv(x)) for x in W)
assert all(lap(g,O,x)==lap(f,O,inv(x)) for x in W)
assert any(lap(g,D,x)!=lap(f,D,inv(x)) for x in W)
for a in range(27):
    for b in range(27):
        assert (b%9,(a+b)%9)==A((a%9,b%9))
print("PASS: orbit census, 81 transported and invariant stencil checks, fixed-stencil counterexample, 729 projection checks")
