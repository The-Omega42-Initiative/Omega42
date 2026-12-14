"""PenTOME 0.1: exact bounded operational candidate. Python 3.10+, stdlib."""
from fractions import Fraction as F
from functools import cmp_to_key
from collections import Counter
import json, sys
VERSION='0.1-candidate'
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
 def key(s):return (str(s.a),str(s.b))
Z,O,G=Q(),Q(1),Q('-1/2','1/2')
ROOT=((Z,Z),(O,Z),(Z,O))
def q(x):
 if isinstance(x,(str,int)) and not isinstance(x,bool):return Q(x)
 if isinstance(x,list) and len(x)==2 and all(isinstance(v,(str,int)) and not isinstance(v,bool) for v in x):return Q(*x)
 raise ValueError('exact scalar required: integer, rational string, or [a,b] for a+b sqrt(5)')
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,k):return tuple(x*k for x in a)
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def children(k,t,r=G):
 a,b,c=t
 def L(a,b):return add(a,scale(sub(b,a),r))
 if k==0:
  p=L(a,b);return [(0,(c,p,b)),(1,(p,c,a))]
 p,s=L(b,a),L(b,c);return [(1,(s,c,a)),(1,(p,s,b)),(0,(s,p,a))]
def counts(n):
 C=[(1,1)]
 for _ in range(n):a,b=C[-1];C.append((a+b,a+2*b))
 return C
def integer(x,lo,hi):
 if type(x) is not int or not lo<=x<=hi:raise ValueError('integer out of range')
 return x
def retrieve(n,i,C):
 k,t=0,ROOT
 for d in range(n,0,-1):
  for j,u in children(k,t):
   if i<C[d-1][j]:k,t=j,u;break
   i-=C[d-1][j]
 return k,t
def center(t):return scale(add(add(*t[:2]),t[2]),Q('1/3'))
def inside(t,p):
 s=cross(sub(t[1],t[0]),sub(t[2],t[0])).sign()
 if not s:return all((p[i]-t[0][i]).sign()==0 for i in (0,1))
 return all(s*cross(sub(t[(i+1)%len(t)],a),sub(p,a)).sign()>=0 for i,a in enumerate(t))
def intersects(t,b):
 for poly in (t,b):
  for i,a in enumerate(poly):
   e=sub(poly[(i+1)%len(poly)],a); A=[cross(e,sub(x,a)) for x in t];B=[cross(e,sub(x,a)) for x in b]
   if all((x-y).sign()>0 for x in A for y in B) or all((y-x).sign()>0 for x in A for y in B):return False
 return True
def locate(n,p,r,C,budget):
 x,y=p;b=((x-r,y-r),(x+r,y-r),(x+r,y+r),(x-r,y+r));out=[];pending=[];tests=0
 def visit(k,t,d,i):
  nonlocal tests
  if tests>=budget:pending.append((i,i+C[d][k]));return
  tests+=1
  if not intersects(t,b):return
  if all(inside(b,v) for v in t) or not d:out.append((i,i+C[d][k]));return
  for j,u in children(k,t):visit(j,u,d-1,i);i+=C[d-1][j]
 visit(0,ROOT,n,0);return {'confirmed':out,'unexamined':pending,'tests':tests,'complete':not pending}
def area(t):
 a,b,c=t;v=cross(sub(b,a),sub(c,a));return -v if v.sign()<0 else v
def bag(xs):return Counter(x.key() for x in xs)
def infer(p1,p2):
 if len(p1)!=2 or len(p2)!=5 or any(x.sign()<=0 for x in p1+p2) or any((sum(p,Z)-O).sign() for p in (p1,p2)):return []
 return [r.key() for r in {x.key():x for x in p1}.values() if bag([(O-r)*(O-r),r*(O-r),r*(O-r),r*r*r,r*r*(O-r)])==bag(p2)]
def inquiry(codes,transcript,budget):
 if not codes or len(set(map(len,codes)))!=1 or any(set(c)-set('01') for c in codes):raise ValueError('equal length binary codewords required')
 m=len(codes[0]);seen=set();cost=[0]*len(codes)
 for j,v in transcript:
  integer(j,0,m-1)
  if v not in ('0','1'):raise ValueError('binary answer required')
  for i,c in enumerate(codes):cost[i]+=c[j]!=v
  seen.add(j)
 S=[i for i,c in enumerate(cost) if c<=budget]
 def score(j):
  return max(sum(cost[i]+(codes[i][j]!=v)<=budget for i in S) for v in '01')
 return {'compatible':S,'next_query':min(range(m),key=score) if len(S)>1 and m else None,'status':'incompatible' if not S else 'unique' if len(S)==1 else 'ambiguous','mismatches':{i:cost[i] for i in S}}
def residual(n,values,method):
 C=counts(n);N=C[n][0];reads=0;found={}
 def read(a,b):
  nonlocal reads;reads+=1;return sum(v*v for i,v in values.items() if a<=i<b)
 def walk(a,b,v,k=0,d=n):
  nonlocal reads
  if not v:return
  if b-a==1:reads+=1;found[a]=values[a];return
  if method=='binary':
   m=(a+b)//2;w=read(a,m);walk(a,m,w);walk(m,b,v-w);return
  kids=((0,1),(1,1,0))[k]
  for j in kids[:-1]:
   end=a+C[d-1][j];w=read(a,end);walk(a,end,w,j,d-1);v-=w;a=end
  walk(a,b,v,kids[-1],d-1)
 walk(0,N,read(0,N));return {'found':found,'reads':reads,'oracle':'synthetic exact squared interval sums and signed leaf reads'}
def dispatch(op,p):
 if op=='inquire':return inquiry(p['codes'],p.get('transcript',[]),integer(p.get('errors',0),0,10))
 if op=='infer':return {'ratios':infer([q(x) for x in p['depth1']],[q(x) for x in p['depth2']]),'contract':'stationary ratio, fixed ordered topology, exact normalized area bags'}
 n=integer(p['depth'],0,100);C=counts(n);N=C[n][0]
 if op=='population':return {'counts':C[n],'digital_roots':[x%9 or 9 for x in C[n]]}
 if op=='retrieve':
  i=integer(p['index'],0,N-1);k,t=retrieve(n,i,C);return {'kind':k,'vertices':[[v.key() for v in a] for a in t],'centroid':[v.key() for v in center(t)]}
 if op=='locate':
  point=tuple(q(x) for x in p['point']);r=q(p.get('radius',0))
  if len(point)!=2 or r.sign()<0:raise ValueError('two coordinates and nonnegative radius required')
  return locate(n,point,r,C,integer(p.get('budget',10000),1,100000))
 if op=='residual':
  if len(p['values'])>100:raise ValueError('at most 100 sparse entries')
  values={}
  for i,v in p['values']:
   integer(i,0,N-1);integer(v,-10**12,10**12)
   if i in values or not v:raise ValueError('unique nonzero residuals required')
   values[i]=v
  return {m:residual(n,values,m) for m in ('hierarchy','binary')}
 raise ValueError('unsupported operation')
def execute(request):
 try:
  op=request['op'];result=dispatch(op,request['params']);return {'version':VERSION,'operation':op,'execution':'EXECUTED','result':result}
 except (ValueError,TypeError,KeyError,ZeroDivisionError,IndexError,AttributeError,OverflowError) as e:return {'version':VERSION,'execution':'NOT COMPUTED','error':str(e)}
if __name__=='__main__':
 try:print(json.dumps(execute(json.load(sys.stdin))))
 except (ValueError,TypeError) as e:print(json.dumps({'execution':'NOT COMPUTED','error':str(e)}))
