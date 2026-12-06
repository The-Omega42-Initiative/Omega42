def orbit(seed,m):
    seen=set(); x=seed
    while x not in seen:
        seen.add(x); a,b=x; x=(b,(a+b)%m)
    return seen
def singer(x):
    a,b,c=x%3,(x//3)%3,x//9
    return (-c)%3+3*((a+c)%3)+9*b
def selftest():
    for k in range(1,5):
        m=3**k
        for a in range(m):
            for b in range(m):
                if a%3 or b%3:
                    if len(orbit((a,b),m))!=8*3**(k-1): raise RuntimeError((k,a,b))
    x=1; seen=set()
    while x not in seen:
        seen.add(x); x=singer(x)
    if x!=1 or seen!=set(range(1,27)): raise RuntimeError("Singer")
    print("5/5 PASS")
if __name__=="__main__": selftest()
