from math import gcd

def recover(x,y,n,k):
    m=3**k; a,b=1,0
    for _ in range(n): a,b=b,(a+b)%m
    return [(x,z) for z in range(m) if (a*x+b*z)%m==y]

def verify():
    checks=0
    for k in range(1,4):
        m=3**k; a,b=1,0
        for n in range(4*m//3):
            g=gcd(b,m)
            for x in range(m):
                for z in range(m):
                    f=recover(x,(a*x+b*z)%m,n,k)
                    if len(f)!=g or (x,z) not in f: raise RuntimeError((k,n,x,z))
                    checks+=1
            a,b=b,(a+b)%m
    if len(recover(0,0,4,2))!=3 or recover(0,1,4,2): raise RuntimeError('negative control')
    print('PASS',checks)
if __name__=='__main__': verify()
