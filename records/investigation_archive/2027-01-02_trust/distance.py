from itertools import product
import numpy as np
def track(m,u,a,b,n):
    out=[]
    for i in range(n):
        out.append(a)
        a,b=u*u*(a+b)%m,u*u*(a+2*b)%m
    return tuple(out)
def distance(k,n):
    h=n//2
    return h if k==1 else h-(h+2)//3
for k in (1,2,3):
    m=3**k
    W=np.array(sorted({track(m,u,a,b,24) for u,a,b in product(range(m),repeat=3) if u%3}),dtype=np.int8)
    assert len(W)==1+8*(m**3-1)//26
    best=np.full(24,25)
    for i in range(0,len(W),40):
        d=np.cumsum(W[i:i+40,None,:]!=W[None,:,:],axis=2,dtype=np.int8)
        d[d[:,:,-1]==0]=25
        best=np.minimum(best,d.min(axis=(0,1)))
    print(m,len(W),best.tolist())
    assert best.tolist()==[distance(k,t) for t in range(1,25)]
    for u in range(1,m):
        if u%3==0:continue
        for a,b in product(range(m),repeat=2):
            y=track(m,u,a,b,12*m//3)
            if not any(y):continue
            p=next(j for j in range(1,4*m//3+1) if y[:4]==y[j:j+4])
            shifts=[j for j in range(p) if tuple(-x%m for x in y[:4])==y[j:j+4]]
            assert shifts==[p//2]
print('clock shifts verified')
