"""Direct noiseless first-coordinate solver. Validate inputs before shortcuts."""
import math
def pair(m,a,t,x,u):
    if any(type(v)!=int for v in (m,a,t,x,u)) or m not in (3,9,27,81) or u not in (3,9,27,81) or u>m or not (0<=a<m and 0<=x<m and 1<=t<=96):
        raise ValueError('outside the controlled grammar')
    prev,f=0,1
    for _ in range(t-1):prev,f=f,(prev+f)%m
    residual=(x-prev*a)%m
    g=math.gcd(m,f)
    proof={'coefficient':f,'residual':residual,'gcd':g}
    if residual%g:return ('inconsistent',0,()),proof
    step=m//g
    base=(residual//g*pow(f//g,-1,step))%step if step>1 else 0
    stride=math.gcd(step,u)
    distinct=u//stride
    pairs=tuple((a%u,b) for b in range(base%stride,u,stride))
    proof.update(first_possible=base,spacing=step,projected_count=distinct)
    return ('fixed' if distinct==1 else 'open',g,pairs),proof

def next_time(start,times,k,j,planner):
    times=list(times)
    if not all(type(v)==int for v in [start,k,j]+times) or not (0<=start<=96 and 1<=k<=4 and 0<=j<=k) or any(t<0 or t>96 for t in times):
        raise ValueError('invalid observation plan')
    return planner(start,times,k,j)
