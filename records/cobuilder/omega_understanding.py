from itertools import product

def rule(a,b,m): return b,(a+b)%m

def rival(a,b,m): return b,(4*a+b)%m

def verify():
    for m,expected in [(3,9),(9,27),(27,81)]:
        matches=sum(rule(a,b,m)==rival(a,b,m) for a,b in product(range(m),repeat=2))
        if matches!=expected: raise RuntimeError((m,matches))
        print(m,matches,m*m)
    for m in (3,9,27):
        for a,b in product(range(m),repeat=2):
            x,y=rule(a,b,m)
            if ((y-x)%m,x)!=(a,b): raise RuntimeError('inverse')
    print('PASS')
if __name__=='__main__': verify()
