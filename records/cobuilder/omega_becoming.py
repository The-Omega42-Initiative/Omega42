from math import log2
def check(c):
    if not c: raise RuntimeError('check failed')
for k in range(1,9):
    m=3**k; p=8*3**(k-1); x=(2%m,5%m); y=x; seen=set()
    for t in range(p):
        check(y not in seen); seen.add(y)
        y=(y[1],sum(y)%m)
    check(y==x)
    if k>1:
        check(len({(a%(m//3),b%(m//3)) for a,b in seen})==p//3)
    print(k,m,p,len(seen),round(log2(p),9))
