"""Wigner, two lab inference and finite T. Python 3 + NumPy. No sampling."""
import numpy as np
from math import sqrt,log2
from itertools import product
from fractions import Fraction as R
P=lambda v: np.outer(v,np.conj(v))
def eq(a,b):
    np.testing.assert_allclose(a,b,atol=2e-13,rtol=0)
I=np.eye(2);X=I[::-1];Z=np.diag([1,-1]);Y=np.array([[0,-1j],[1j,0]])
k=np.kron
z,o=I
p,m=(z+o)/sqrt(2),(z-o)/sqrt(2)
w=np.eye(4)
B=np.array([w[0]+w[3],w[0]-w[3],w[1]+w[2],w[1]-w[2]])/sqrt(2)
U=w[[0,1,3,2]]
eq(U@k(p,z),B[0]);eq(U@B[0],k(p,z));eq(B@B.T,w)
def bell(r):return (B@r@B.T).diagonal().real
def marginal(r):return np.trace(r.reshape(2,2,2,2),axis1=0,axis2=2)
mix=(P(w[0])+P(w[3]))/2
for label,r in [('plus',P(B[0])),('minus',P(B[1])),('mix',mix),('conditional 00',P(w[0]))]:
    print(label,'Bell',bell(r).round(6),'F',marginal(r).diagonal(),'XX',round(np.trace(k(X,X)@r),6))
    if label!='conditional 00':eq(marginal(r),I/2)
eq(bell(P(B[0])),[1,0,0,0]);eq(bell(mix),[.5,.5,0,0])
eq(sum(P(v)@P(w[0])@P(v) for v in B),mix)
eq(sum(P(v)@P(B[0])@P(v) for v in B),P(B[0]))
eq(np.linalg.norm(k(I,Z)@k(X,X)-k(X,X)@k(I,Z),2),2)
eq(k(Z,Z)@k(X,X),k(X,X)@k(Z,Z))
print('single-copy equal prior accuracy',.5+np.linalg.norm(P(B[0])-mix,ord='nuc')/4)
for g in [1,.8,.5,0,1j,-1]:
    e=np.array([g,sqrt(1-abs(g)**2)])
    psi=(k(w[0],z)+k(w[3],e))/sqrt(2)
    r=np.trace(P(psi).reshape(4,2,4,2),axis1=1,axis2=3)
    d=np.linalg.norm(P(z)-P(e),ord='nuc')/2
    eq(d*d+abs(g)**2,1);eq(bell(r)[0],(1+complex(g).real)/2)
    print('overlap',g,'P+',round(bell(r)[0],8),'D',round(d,8),'Y phase',round(np.trace(k(X,Y)@r).real,8))
print('20 plus outcomes under mixture',2**-20)
# FR in order hd,hu,td,tu. Two independent, real dephasing factors.
def E(r,a,b):return float(np.trace(r@P(k(a,b))).real)
v=np.array([1,0,1,1])/sqrt(3)
eq([E(P(v),a,b) for a,b in product((m,p),repeat=2)],[1/12,1/12,1/12,3/4])
print('FR joint (ok,fail)',[round(E(P(v),a,b),8) for a,b in product((m,p),repeat=2)])
for A,T,D,W in product((0,1),repeat=4):
    assert A*W <= A*D+(1-T)*(1-D)+T*W
for s,t in product(np.linspace(0,1,101),repeat=2):
    r=P(v)*k([[1,s],[s,1]],[[1,t],[t,1]])
    h=E(r,m,m)-E(r,m,z)-E(r,z,o)-E(r,o,m)
    assert abs(h-(-5+2*s+2*t+2*s*t)/12)<1.e-13
print('16 assignments and 10201 dephasing pairs passed, symmetric threshold',sqrt(14)/2-1)
for noise in (0,1/7,.2,1):
    r=(1-noise)*P(v)+noise*w/4
    h=E(r,m,m)-E(r,m,z)-E(r,z,o)-E(r,o,m)
    eq(h,(1-7*noise)/12);print('white fraction',noise,'witness',round(h,8))
phi=(1+sqrt(5))/2
for y in [1/3,phi**-3]:
    a,c=[sqrt((1-y)/2)]*2;b=sqrt(y);v=np.array([a,0,b,c])
    A=(b*z-a*o)/sqrt(a*a+b*b);W=(c*z-b*o)/sqrt(c*c+b*b)
    eq([E(P(v),A,z),E(P(v),z,o),E(P(v),o,W)],0)
    eq(E(P(v),A,W),y*((1-y)/(1+y))**2)
    print('middle weight',y,'success',E(P(v),A,W))
eq(E(P(v),A,W),phi**-5)
print('Hardy improvement percent',100*(12*phi**-5-1))
# Exact Fibonacci transduction and its ordinary probability limit
F=[0,1]
for _ in range(18):F.append(sum(F[-2:]))
orb=[];a,b=2,5
for j in range(24):orb.append((a,b));a,b=b,(a+b)%9
assert len(set(orb))==24 and (a,b)==(2,5)
for lag in (4,5):
    surv=[]
    for b in range(9):
        x,y=2,b
        for _ in range(lag):x,y=y,(x+y)%9
        if b in (2,5,8):surv.append(x)
    print('t',lag,'readings',surv)
for n in (3,5,8,12):
    q=R(F[n-1],F[n]);y=q**3
    print('n',n,'ratio',q,'normalized symmetric Hardy success',float(y*((1-y)/(1+y))**2))
for n in [2,3,9]:
    Bn=np.eye(n).reshape(n*n)/sqrt(n)
    eq(np.trace(P(Bn).reshape(n,n,n,n),axis1=0,axis2=2),np.eye(n)/n)
    print('dimension',n,'entropy',log2(n),'bits','coherent return',1,'mixture return',round(1/n,8))
f3=np.exp(2j*np.pi*np.outer(range(3),range(3))/3)/sqrt(3)
for v in (np.array([1,1,1])/sqrt(3),np.array([1,1,0])/sqrt(2),np.array([1,-1,0])/sqrt(2)):
    print('Fourier readout',np.round(abs(f3@v)**2,7))
# KCBS check and three-state / Hardy isometry
q=1/sqrt(5)
V=np.array([[sqrt(q),sqrt(1-q)*np.cos(4*np.pi*j/5),sqrt(1-q)*np.sin(4*np.pi*j/5)] for j in range(5)])
eq((V*np.roll(V,1,axis=0)).sum(axis=1),0)
classical=max(sum(w) for w in product([0,1],repeat=5) if all(w[j]*w[j-1]==0 for j in range(5)))
K=sum(V[:,0]**2)
eq(K-classical,phi**-3)
y=K-classical
eq(y*((1-y)/(1+y))**2,phi**-5)
print('KCBS classical, quantum, excess',classical,K,y)
# Decode mutually exclusive native labels into hd,td,tu
J=w[[0,2,3]].T
eq(J.T@J,np.eye(3))
eq(J@np.array([1,1,1])/sqrt(3),np.array([1,0,1,1])/sqrt(3))
for g in [0,.25,.5,.75,1]:
    K0=np.diag([1,g]);K1=np.diag([0,sqrt(1-g*g)])
    eq(K0.T@K0+K1.T@K1,I)
    eq(sum(l@P(p)@l.T for l in [K0,K1]),(I+g*X)/2)
print('isometry and five logical dephasing maps pass')
