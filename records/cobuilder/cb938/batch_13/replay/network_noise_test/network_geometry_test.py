"""Synthetic resistor ladder inverse benchmark; extends CB891, no field data."""
from fractions import Fraction as Q
import random
def solve(g):
    # unit series resistors; boundary voltages 1, 0
    n=len(g); a=[Q(2)+x for x in g]; b=[Q(0)]*n;b[0]=1
    for i in range(1,n):
        a[i]-=1/a[i-1];b[i]+=b[i-1]/a[i-1]
    v=[Q(0)]*n;v[-1]=b[-1]/a[-1]
    for i in range(n-2,-1,-1):v[i]=(b[i]+v[i+1])/a[i]
    return [Q(1)]+v+[Q(0)]
def infer(v):
    return {i: (v[i-1]+v[i+1]-3*v[i])/v[i] for i in range(1,len(v)-1) if v[i-1]+v[i+1]!=3*v[i]}
def check(ok):
    if not ok:raise RuntimeError("failed")
# B P = P A^2 by explicit integer multiplication
A=((0,1),(1,1));B=((0,1),(-1,3));P=((1,0),(1,1))
def mul(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
check(mul(B,P)==mul(P,mul(A,A)))
rng=random.Random(42);cases=0;faults=0
for n in (12,32,64):
    for _ in range(40):
        ids=rng.sample(range(1,n+1),rng.randrange(1,7))
        truth={i:rng.choice([Q(-1,2),Q(1,3),Q(1),Q(2)]) for i in ids}
        v=solve([1+truth.get(i,0) for i in range(1,n+1)])
        check(infer(v)==truth);cases+=1;faults+=len(ids)
    print("NETWORK",n,"40 exact multi-fault trials")
# Missing voltage ambiguity: two distinct positive conductance profiles, identical observed voltages
v=solve([Q(1)]*12);w=v.copy();w[6]*=Q(101,100)
d=infer(w);check(all(1+x>0 for x in d.values()))
check(solve([1+d.get(i,0) for i in range(1,13)])==w)
check(v[:6]+v[7:]==w[:6]+w[7:] and d)
print("NETWORK ambiguity witness",sorted(d), "missing node 6")
print("NETWORK total",cases,"faults",faults,"zero errors; ambiguity witnessed")
