from math import gcd
for k in range(1,5):
    m=3**k; p=8*3**(k-1); f,g=0,1
    for t in range(p):
        for y in (0,1,m-1):
            vals=set()
            for z in range(m):
                a,b=y,z
                for _ in range(t): a,b=b,(a+b)%m
                if a!=((g-f)*y+f*z)%m: raise RuntimeError('formula')
                vals.add(a)
            if len(vals)!=m//gcd(f,m): raise RuntimeError('fibre')
        if k==2: print(t,m//gcd(f,m))
        f,g=g,(f+g)%m
    print('depth',k,'phases',p,'PASS')
