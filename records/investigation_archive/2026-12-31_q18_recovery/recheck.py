"""Run from snapshot root with Python 3, NumPy, SciPy. No optimisation flag."""
from pathlib import Path
from itertools import product
from collections import defaultdict
import json,re,numpy as np
from scipy.optimize import brentq
from math import sin,pi,sqrt,cos
d=Path('records/cobuilder')
def data(s,key):
 text=next(d.glob('*chatgpt_'+s+'.md')).read_text()
 return json.JSONDecoder().raw_decode(text[text.index('[{"'+key+'"'):])[0]
# Q17 first
for a,r,prime in [([[0,1],[1,1]],8,2),([[0,1,0],[0,0,1],[1,1,1]],13,13)]:
 for k in range(1,13):
  def powm(n):
   b=np.array(a,dtype=object); z=np.eye(len(a),dtype=object)
   while n:
    if n%2:z=z@b%3**k
    b=b@b%3**k;n//=2
   return np.array_equal(z,np.eye(len(a)))
  m=r*3**(k-1)
  assert powm(m) and not powm(m//prime) and (k==1 or not powm(m//3))
print('Q17 orders passed k=1..12 for A,T3')
for k in range(2,5):
 m=3**k;h=m//3;L=8*3**(k-2)
 T=lambda z:(z[1],sum(z)%m)
 N=lambda z:(z[0]**2+z[0]*z[1]-z[1]**2)%m
 red=lambda z:(z[0]%h,z[1]%h)
 rem={z for z in product(range(m),repeat=2) if any(i%3 for i in z)}
 orbs=defaultdict(list)
 while rem:
  x=min(rem);o=[]
  while x in rem:o.append(x);rem.remove(x);x=T(x)
  assert len(o)==3*L
  i=min(range(len(o)),key=lambda j:(red(o[j]),o[j]))
  orbs[red(o[i])].append(o[i:]+o[:i])
 C={};D={}
 for block in orbs.values():
  assert len(block)==3
  for t,o in enumerate(sorted(block)):
   for j,x in enumerate(o):
    s,r=divmod(j,L)
    C[x]=o[s*L+(r+2*s)%L];D[x]=o[s*L+(r+2*t)%L]
 for f in [C,D]:
  assert set(f.values())==set(f) and all(N(f[x])==N(x) for x in f)
 sig=lambda x:(red(x),red(C[x]))
 result=[len(C),len(set(map(sig,C))),len({(sig(x),red(D[x])) for x in C}),*[sum(T(f[x])!=f[T(x)] for x in f) for f in (C,D)]]
 print('dimension III',k,result)
 assert result==[72*9**(k-2),24*9**(k-2),72*9**(k-2),15*3**(k-2),12*3**(k-2)]
Z=list(product(range(3),repeat=2))
for u,v in product(Z,repeat=2):
 z=tuple((i+j)%3 for i,j in zip(u,v))
 assert tuple((i-j)%3 for i,j in zip(z,u))==v
 swap=lambda x:x[::-1]
 assert swap(swap((u,v)))==(u,v)
 if v==(0,0):assert z==swap((u,v))[1] and ((u,z)==(v,u))==(u==v)
print('continuum 81 inverse pairs, 9/9 receiver collisions, one full collision')
for row in data('cb328_low_cost_influence','k'):
 k,n=row['k'],row['n']
 F=lambda p,x,b:((p+2*b*(x==0))%4,(x+1)%n,b)
 hit=0
 for p,x,b in product(range(4),range(n),range(2)):
  a,y,c=F(p,x,b)
  assert ((a-2*c*((y-1)%n==0))%4,(y-1)%n,c)==(p,x,b)
  assert F(-p,x,b)==((-a)%4,y,c)
  hit+=a!=p
  w=(p,x,b)
  for j in range(n):w=F(*w)
  assert w==((p+2*b)%4,x,b)
 assert hit==row['active']==4 and row['occupiedReturnTime']==2*n and row['halfRingProbability']==(n//2)/n and row['uniformOneStepProbability']==1/n and abs(3**-k-row['cost'])<1e-15
print('CB328 k=1..12 passed')
for x in data('antipodal_dispersion','g'):
 g=x['g']
 def E(p):
  a=16*cos(p/2)**2
  return 4-sqrt((a+4+sqrt((a-4)**2+4*g**4))/2)
 h=.001;curve=2*(E(h)-E(0))/h**2
 assert abs(E(0)+x['binding'])<1e-13 and abs(curve-x['curvature'])<1e-6 and abs(1/curve-x['ratio'])<3e-6
 print('dispersion',g,-E(0),curve)
for x in data('projected_dirac_scaling','wilson'):
 L=x['L'];a=129.6/L;r=x['wilson']
 def energy(j):
  def spin(t):
   u=np.sin(t)/a;v=1+r*(1-np.cos(t))/a
   b=np.arctan2(u,v)/2
   return np.hypot(u,v),np.array([np.cos(b),np.sin(b)])
  n=np.arange(L);e,u=spin(2*pi*n/L);f,v=spin(2*pi*(j-n)/L)
  V=np.einsum('ik,jk->ijk',u,v).reshape(4,L)
  def root(z):return np.linalg.eigvalsh((V/(e+f-z))@V.T*.2/(a*L))[-1]-1
  return brentq(root,0,min(e+f)-1e-10,xtol=1e-14)
 z,w=energy(0),energy(2);c=(w*w-z*z)/(4*pi/129.6)**2
 assert max(abs(z-x['E']),abs(w-x['EP']),abs(c-x['c2']))<1e-9
 print('Dirac',L,r,z,w,c)
for x in data('resonantia_iv_binding','n'):
 n=x['n'];g=np.array([r['g'] for r in x['results']])[:,None,None]
 u=np.stack((np.ones(n),np.eye(n)[0],1+.1*np.cos(2*pi*np.arange(n)/n)))
 norm=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
 u=norm(u)
 for t in range(12000):
  u=norm(u-.025*(2*u-np.roll(u,1,-1)-np.roll(u,-1,-1)-g*u**3))
 e=((np.roll(u,1,-1)-u)**2-g*u**4/2).sum(-1).min(-1)
 err=e-np.array([z['e'] for z in x['results']])
 print('binding',n,'max absolute energy difference',abs(err).max(),e)
 assert abs(x['local']-2*n*sin(pi/n)**2)<1e-12 and abs(x['delta']-4*n/(n-1))<1e-12
