from fractions import Fraction as F
class Q:
 def __init__(self,a=0,b=0): self.a,self.b=F(a),F(b)
 def __add__(s,t): return Q(s.a+t.a,s.b+t.b)
 def __neg__(s): return Q(-s.a,-s.b)
 def __sub__(s,t): return s+-t
 def __mul__(s,t): return Q(s.a*t.a+5*s.b*t.b,s.a*t.b+s.b*t.a)
 def sign(s):
  a,b=s.a,s.b
  if not a:return (b>0)-(b<0)
  if not b or (a>0)==(b>0):return (a>0)-(a<0)
  return ((a>0)-(a<0)) if a*a>5*b*b else ((b>0)-(b<0))
 def __repr__(s):return f'({s.a},{s.b})'
Z=Q(); O=Q(1); g=Q(-F(1,2),F(1,2))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,k):return tuple(x*k for x in a)
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def lerp(a,b):return add(a,scale(sub(b,a),g))
root=((Z,Z),(O,Z),(Z,O))
def children(k,t):
 a,b,c=t
 if k==0:
  p=lerp(a,b);return [(0,(c,p,b)),(1,(p,c,a))]
 q,r=lerp(b,a),lerp(b,c);return [(1,(r,c,a)),(1,(q,r,b)),(0,(r,q,a))]
def counts(n):
 C=[(1,1)]
 for _ in range(n):a,b=C[-1];C.append((a+b,a+2*b))
 return C
def inside(t,p):
 s=cross(sub(t[1],t[0]),sub(t[2],t[0])).sign()
 if not s:return all((p[i]-t[0][i]).sign()==0 for i in (0,1))
 return all(s*cross(sub(t[(i+1)%len(t)],a),sub(p,a)).sign()>=0 for i,a in enumerate(t))
def box(p,r):
 x,y=p;return ((x-r,y-r),(x+r,y-r),(x+r,y+r),(x-r,y+r))
def intersects(t,b):
 for poly in (t,b):
  for i,a in enumerate(poly):
   e=sub(poly[(i+1)%len(poly)],a)
   A=[cross(e,sub(x,a)) for x in t];B=[cross(e,sub(x,a)) for x in b]
   if all((x-y).sign()>0 for x in A for y in B) or all((y-x).sign()>0 for x in A for y in B):return False
 return True
def locate(n,b,C):
 out=[];tests=0
 def visit(k,t,d,i):
  nonlocal tests;tests+=1
  if not intersects(t,b):return
  if all(inside(b,p) for p in t):out.append((i,i+C[d][k]));return
  if not d:out.append((i,i+1));return
  for j,u in children(k,t):visit(j,u,d-1,i);i+=C[d-1][j]
 visit(0,root,n,0);return out,tests
def leaves(n,k=0,t=root):
 if not n:yield t;return
 for j,u in children(k,t):yield from leaves(n-1,j,u)
def retrieve(n,i,C):
 k,t=0,root
 for d in range(n,0,-1):
  for j,u in children(k,t):
   if i<C[d-1][j]:k,t=j,u;break
   i-=C[d-1][j]
 return t
def center(t):return scale(add(add(*t[:2]),t[2]),Q(F(1,3)))
def run():
 import random
 rng=random.Random(42);checks=0
 for n in range(5):
  C=counts(n);L=list(leaves(n))
  for _ in range(12):
   b=box((Q(F(rng.randrange(-2,13),10)),Q(F(rng.randrange(-2,13),10))),Q(F(rng.randrange(1,5),20)))
   out,_=locate(n,b,C);assert [i for a,z in out for i in range(a,z)]==[i for i,t in enumerate(L) if intersects(t,b)];checks+=1
 print('reference',checks)
 for n in (20,50,100):
  C=counts(n);i=C[n][0]//2;p=center(retrieve(n,i,C));r=Q(1)
  for _ in range(n+8):r=r*g
  for label,rr in [('fine',r),('broad',Q(2))]:
   out,w=locate(n,box(p,rr),C);print(n,label,C[n][0],sum(z-a for a,z in out),len(out),w,any(a<=i<z for a,z in out))
if __name__=='__main__':run()
def independent(t,b):
 def orient(a,b,c):return cross(sub(b,a),sub(c,a)).sign()
 def between(a,b,p):return all((p[i]-a[i]).sign()*(p[i]-b[i]).sign()<=0 for i in (0,1))
 def segment(a,b,c,d):
  x,y,z,w=orient(a,b,c),orient(a,b,d),orient(c,d,a),orient(c,d,b)
  return (x*y<0 and z*w<0) or (x==0 and between(a,b,c)) or (y==0 and between(a,b,d)) or (z==0 and between(c,d,a)) or (w==0 and between(c,d,b))
 return any(inside(t,p) for p in b) or any(inside(b,p) for p in t) or any(segment(a,t[(i+1)%3],c,b[(j+1)%4]) for i,a in enumerate(t) for j,c in enumerate(b))
def extra():
 import random
 rng=random.Random(491); C=counts(4);L=list(leaves(4));checks=0
 for _ in range(15):
  b=box((Q(F(rng.randrange(-2,13),10)),Q(F(rng.randrange(-2,13),10))),Q(F(rng.randrange(1,5),20)))
  for t in L:assert independent(t,b)==intersects(t,b);checks+=1
 print('independent predicates',checks)
 n=8;C=counts(n);i=C[n][0]//2;p=center(retrieve(n,i,C));old=None
 for den in [4,8,16,32,64,128,256,512]:
  out,w=locate(n,box(p,Q(F(1,den))),C);s={i for a,z in out for i in range(a,z)};assert old is None or s<=old;assert i in s;old=s;print('refine',den,len(s),w)
 n=5;C=counts(n);p=retrieve(n,20,C)[0];out,w=locate(n,box(p,Z),C);s={i for a,z in out for i in range(a,z)};ref={i for i,t in enumerate(leaves(n)) if inside(t,p)};assert s==ref;print('boundary',len(s),w)
if __name__=='__main__':extra()
