"""CB589 check: norm sign flip, observation commuting with reduction, period 24 mod 9."""
T=lambda a,b:((b)%9,(a+b)%9)
N=lambda a,b:(a*a+a*b-b*b)%9
S=[(a,b) for a in range(9) for b in range(9)]
print("N(Tx)=-N(x) on all 81:",all(N(*T(*x))==(-N(*x))%9 for x in S))
print("O(Tx)=b mod 3:",all(T(*x)[0]%3==x[1]%3 for x in S))
# lifts of one reduced pair stay observationally equivalent: observation sequence depends only on x mod 3
def obs(x,n=48):
    o=[]
    for _ in range(n): o.append(x[0]%3); x=T(*x)
    return tuple(o)
print("observation histories classes:",len({obs(x) for x in S}),"(9 reduced pairs => 9 lifts each)")
x=(1,0); 
def order(x):
    y=T(*x);k=1
    while y!=x: y=T(*y);k+=1
    return k
import math
print("lcm of orbit periods mod 9:",math.lcm(*[order(x) for x in S]))
