import numpy as np
def verify():
    count=0
    worst=0.
    for k in range(2,6):
        n=3**k
        j=np.arange(n)[:,None]
        m=j.T
        U=np.exp(2j*np.pi*((j*j-j*m+pow(2,-1,n)*m*m)%n)/n)/np.sqrt(n)
        X=np.eye(n,dtype=complex)[:,[0,1,2,n//2,n-1]]
        a,b=0,1
        for t in range(4*3**(k-1)):
            v=k if a==0 else 0
            z=a
            if z:
                while z%3==0:
                    v+=1
                    z//=3
            for c in range(1,k):
                target=np.log2(3)*max(0,min(c,k-c-v))
                for col in X.T:
                    p=np.linalg.svd(col.reshape(3**c,3**(k-c)),compute_uv=False)**2
                    p=p[p>1e-14]
                    err=abs(-sum(p*np.log2(p))-target)
                    if err>1e-6: raise AssertionError((k,t,c,err))
                    worst=max(worst,err)
                    count+=1
            X=U@X
            a,b=(a+b)%n,(a+2*b)%n
    if count!=8520: raise AssertionError(count)
    print("PASS",count,worst)
if __name__=="__main__": verify()
