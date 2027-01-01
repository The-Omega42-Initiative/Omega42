"""Python 3, NumPy, SciPy. Basis hd hu td tu. No private inputs."""
from itertools import product
from collections import Counter
from math import log2,sqrt,gcd
import numpy as np
from scipy.optimize import linprog
def entropy(probs):return -sum(p*log2(p) for p in probs if p>0)
def h(p):return entropy((p,1-p))
H = [[3,2,1,1,1,0,5,4,3],[3,2,0,2,1,1,1,4,5],[3,3,1,1,5,3,1,6,0],[2,0,1,3,0,4,2,5,3],[3,6,3,5,3,5,0,0,3],
         [6,4,4,3,0,6,2,0,2],[6,2,5,2,4,5,5,6,0],[6,4,5,1,2,4,4,0,2],[5,3,4,5,1,3,3,3,6]]
S=list(product(range(9),repeat=2))
def T(a,b):return b,(a+b)%9
def orbit(x):
 for i in range(25):
  yield x
  x=T(*x)
def trace(x):return tuple(H[a][b] for a,b in list(orbit(x))[:3])
for i in (1,2,3):
 c=Counter(trace(x)[:i] for x in S)
 info=entropy(n/81 for n in c.values())
 print(i,len(c),sorted(Counter(c.values()).items()),info,log2(81)-info)
 assert len(c)==[7,49,81][i-1]
def norm(a,b):return (a*a+a*b-b*b)%9
for a,b in S:
 u=list(orbit((a,b)))
 assert u[12]==(-a%9,-b%9) and u[24]==(a,b)
 assert (norm(*u[1])+norm(a,b))%9==0
 if gcd(a,b,9)==1:
  assert [gcd(a*u[i][1]-b*u[i][0],9) for i in (5,18,8,12)]==[1,1,3,9]
print('antipode classes shared by h',sum(trace(x)[0]==trace(list(orbit(x))[12])[0] for x in S))
print('survivors',[(b,list(orbit((2,b)))[5][0])for b in range(9) if list(orbit((2,b)))[4][0]==1])
z,o=np.eye(2)
plus,minus=(z+o)/sqrt(2),(z-o)/sqrt(2)
k=np.kron
P=lambda x:np.outer(x,x.conj())
for g in (0,1,1j,.5,-1):
 rho=np.array([[1,g],[np.conj(g),1]])/2
 assert np.isclose(plus@rho@plus,(1+np.real(g))/2)
D=list(product(range(2),repeat=4))
M=np.array([[int(d[i]==a and d[2+j]==b) for d in D]for i,j,a,b in D])
def test(r,s,y=1/3):
 x=(1-y)/2
 v=np.sqrt([x,0,y,x])
 rho=P(v)*k([[1,r],[r,1]],[[1,s],[s,1]])
 A=np.sqrt(y)*z-np.sqrt(x)*o
 B=np.sqrt(x)*z-np.sqrt(y)*o
 def basis(q):return [np.array([-q[1],q[0]])/np.linalg.norm(q),q/np.linalg.norm(q)]
 L=[[z,o],basis(A)]
 R=[[z,o],basis(B)]
 p=np.array([q@rho@q for i,j,a,b in D for q in [k(L[i][a],R[j][b])]]).reshape(2,2,2,2)
 w=p[1,1,1,1]-p[1,0,1,0]-p[0,0,0,1]-p[0,1,1,1]
 E=p[:,:,0,0]+p[:,:,1,1]-p[:,:,0,1]-p[:,:,1,0]
 ch=E[0,0]-E[0,1]+E[1,0]+E[1,1]
 assert abs(ch-2-4*w)<1e-12
 if y==1/3:assert abs(w-(-5+2*r+2*s+2*r*s)/12)<1e-12
 sol=linprog(-np.ones(16),A_ub=M,b_ub=np.maximum(p.flatten(),0),bounds=(0,None))
 assert sol.success and abs(1+sol.fun-max(0,2*w))<1e-8
 return tuple(map(float,(p[1,1,1,1],w,ch,1+sol.fun)))
for r,s in product(np.linspace(0,1,11),repeat=2):test(r,s)
v=sqrt(3.5)-1
chi=h((1+sqrt(1-8*(1-v*v)/9))/2)
print('V, chi, fraction',v,chi,chi/h(1/3))
for r,s in [(1,1),(.9,.9),(v,v),(0,0)]+[(.99**a,.99**b)for a,b in [(13,13),(14,14),(28,0),(29,0)]]:
 print(r,s,test(r,s))
phi=(1+sqrt(5))/2
print('Hardy',test(1,1,phi**-3))
