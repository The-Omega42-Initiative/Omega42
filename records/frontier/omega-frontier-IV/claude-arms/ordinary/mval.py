# Pure linear algebra: n = order of A mod p, m = max e with A^n == I mod p^e (cap at cap)
import sys
def mat_mul(X,Y,M):
    return [[(X[0][0]*Y[0][0]+X[0][1]*Y[1][0])%M,(X[0][0]*Y[0][1]+X[0][1]*Y[1][1])%M],
            [(X[1][0]*Y[0][0]+X[1][1]*Y[1][0])%M,(X[1][0]*Y[0][1]+X[1][1]*Y[1][1])%M]]
def mat_pow(X,e,M):
    R=[[1,0],[0,1]]
    while e:
        if e&1: R=mat_mul(R,X,M)
        X=mat_mul(X,X,M); e>>=1
    return R
def order_mod_p(beta,p):
    A=[[0,1],[-1%p,beta%p]]; R=A; n=1
    while R!=[[1,0],[0,1]]: R=mat_mul(R,A,p); n+=1
    return n
def mval(beta,p,cap=12):
    n=order_mod_p(beta,p); M=p**cap
    R=mat_pow([[0,1],[-1%M,beta%M]],n,M)
    D=[[(R[0][0]-1)%M,R[0][1]],[R[1][0],(R[1][1]-1)%M]]
    e=cap
    for x in (D[0][0],D[0][1],D[1][0],D[1][1]):
        if x%M==0: continue
        v=0
        while x%p==0: x//=p; v+=1
        e=min(e,v)
    return n,e
if __name__=="__main__":
    p=int(sys.argv[1])
    for b in [int(x) for x in sys.argv[2].split(',')]:
        print(p,b,mval(b,p))
