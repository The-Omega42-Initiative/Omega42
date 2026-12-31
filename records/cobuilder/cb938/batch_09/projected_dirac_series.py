# Independent Birman-Schwinger recompute of the projected Dirac pair (naive and Wilson), standard library only.
import math,json
def jacobi_max(A):
    A=[r[:] for r in A]; n=len(A)
    for _ in range(100):
        off=max((abs(A[i][j]),i,j) for i in range(n) for j in range(n) if i<j)
        if off[0]<1e-15: break
        _,p,q=off
        th=0.5*math.atan2(2*A[p][q],A[q][q]-A[p][p]); c,s=math.cos(th),math.sin(th)
        for k in range(n):
            akp,akq=A[k][p],A[k][q]; A[k][p]=c*akp-s*akq; A[k][q]=s*akp+c*akq
        for k in range(n):
            apk,aqk=A[p][k],A[q][k]; A[p][k]=c*apk-s*aqk; A[q][k]=s*apk+c*aqk
    return max(A[i][i] for i in range(n))
def band(L,a,m,w):
    ks=[2*math.pi*n/L for n in range(L)]
    S=[math.sin(k)/a for k in ks]; M=[m+(w*(1-math.cos(k))/a) for k in ks]
    e=[math.hypot(s,mm) for s,mm in zip(S,M)]
    th=[math.atan2(s,mm) for s,mm in zip(S,M)]
    u=[(math.cos(t/2),math.sin(t/2)) for t in th]
    return e,u
def bs(L,a,m,w,j,E):
    e,u=band(L,a,m,w); K=[[0.0]*4 for _ in range(4)]; dmin=1e300
    for n in range(L):
        n2=(j-n)%L; d=e[n]+e[n2]; dmin=min(dmin,d)
        V=[u[n][0]*u[n2][0],u[n][0]*u[n2][1],u[n][1]*u[n2][0],u[n][1]*u[n2][1]]
        for i in range(4):
            for k in range(4): K[i][k]+=V[i]*V[k]/(d-E)/L
    return K,dmin
def thresh(L,a,m,w,j):
    e,_=band(L,a,m,w); return min(e[n]+e[(j-n)%L] for n in range(L))
def bound(L,a,m,w,j,g):
    hi=thresh(L,a,m,w,j); lo=hi-50
    for _ in range(80):
        mid=(lo+hi)/2; K,_=bs(L,a,m,w,j,mid)
        if g*jacobi_max(K)>1: hi=mid
        else: lo=mid
    return (lo+hi)/2
out={'pair':[],'renorm':[]}
for L in (24,72,216,648):
    a=.2;m=1;g=1
    E=bound(L,a,m,0,0,g); EP=bound(L,a,m,0,2,g); P=2*math.pi*2/(L*a)
    out['pair'].append(dict(L=L,E=E,gap=2-E,P=P,EP=EP,threshold=thresh(L,a,m,0,2),delta=EP-math.sqrt(E*E+P*P),c2=(EP*EP-E*E)/P**2))
for w in (0,1):
    for L in (648,1944,5832):
        a=129.6/L; K,_=bs(L,a,1,w,0,1.96); g=1/jacobi_max(K)
        for j in (2,10,20):
            EP=bound(L,a,1,w,j,g); P=2*math.pi*j/129.6
            out['renorm'].append(dict(wilson=w,L=L,g=g,lam=g*a,j=j,EP=EP,c2=(EP*EP-1.96**2)/P**2))
print(json.dumps(out))
