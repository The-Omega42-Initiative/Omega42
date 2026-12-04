from itertools import product
from collections import Counter
S=list(product(range(9),repeat=2))
I=(1,0,0,1); A=(0,1,1,1)
def mul(m,n):
 a,b,c,d=m;e,f,g,h=n
 return ((a*e+b*g)%9,(a*f+b*h)%9,(c*e+d*g)%9,(c*f+d*h)%9)
def act(m,x):
 a,b,c,d=m;u,v=x;return ((a*u+b*v)%9,(c*u+d*v)%9)
def norm(x):
 a,b=x;return (a*a+a*b-b*b)%9
def inv(m):
 a,b,c,d=m;k=pow((a*d-b*c)%9,-1,9);return (d*k%9,-b*k%9,-c*k%9,a*k%9)
def group():
 return [m for m in product(range(9),repeat=4) if (m[0]*m[3]-m[1]*m[2])%3 and all(norm(act(m,x))==norm(x) for x in S)]
def orbit(mats,x):return {act(m,x) for m in mats}
def comm(m,n):return mul(mul(mul(m,n),inv(m)),inv(n))
def selftest():
 G=group(); H=[m for m in G if all(norm(act(m,x))==norm(x) for x in S)]
 print('norm group',len(G),'orbit sizes',Counter(len(orbit(G,x)) for x in S))
 K=[m for m in product(range(9),repeat=4) if (m[0]*m[3]-m[1]*m[2])%3 and all(norm(act(m,x))**2%9==norm(x)**2%9 for x in S)]
 print('squared norm group',len(K),'orbit sizes',Counter(len(orbit(K,x)) for x in S))
 assert A in K and A not in G
 assert all(mul(m,n) in G for m in G for n in G)
 assert all(mul(m,n) in K for m in K for n in K)
 R=next(m for m in G if comm(A,m)!=I)
 C=comm(A,R);print('R',R,'commutator',C,'fixed',sum(act(C,x)==x for x in S))
 assert all(norm(act(C,x))==norm(x) for x in S)
 print('PASS')
if __name__=='__main__':selftest()
