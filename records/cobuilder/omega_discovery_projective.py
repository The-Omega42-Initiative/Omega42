"""Proposed AD.PROJECTIVE: Fibonacci action on primitive directions."""
def directions(k):
    m=3**k
    return [(1,t) for t in range(m)]+[(3*t,1) for t in range(m//3)]
def norm(a,b,m):
    z=a if a%3 else b
    inv=pow(z,-1,m)
    return a*inv%m,b*inv%m
def verify():
    for k in range(1,7):
        m=3**k; D=set(directions(k)); x=(1,0); seen=set()
        while x not in seen:
            seen.add(x);x=norm(x[1],(x[0]+x[1])%m,m)
        if x!=(1,0) or seen!=D:raise RuntimeError(k)
        if norm(2,0,m)!=(1,0):raise RuntimeError("unit control")
    print("PASS")
if __name__=="__main__":verify()
