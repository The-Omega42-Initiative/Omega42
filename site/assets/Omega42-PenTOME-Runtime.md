# Ω42 PenTOME runtime — candidate for testing

> **Status: PenTOME candidate for testing.** Published for public testing with the Originator's approval
> (16 December 2026). It is not a qualification of the Navigator Set: the evaluated release remains v1.2, and the
> five-arm comparative trial (CB-619) has not yet reported. Website publication and PenTOME qualification are separate.
> Within the Ω42 thought experiment, results follow from its stipulated premises and are explored as true. Claims about
> the performance of AI systems are tested separately, in the comparative trial.

## What this is

The PenTOME dispatcher (`pentome_unified_cb524.py`, 19 operations: 10 native, 5 shared, 4 assimilation), the
modules it calls, the CB-400 shared Node modules and four test suites. Python 3 standard library and Node.js only.

## Unpack and run

Save this file as `Omega42-PenTOME-Runtime.md`, then in an empty folder run:

```
python3 -c "import re,sys;t=open(sys.argv[1],encoding='utf-8').read();[open(n,'w',encoding='utf-8').write(b+'\n') for n,b in re.findall(r'\n### FILE (\S+)\n[^\n]*\n\x60{4}[a-z]*\n(.*?)\n\x60{4}\n',t,re.S)]" Omega42-PenTOME-Runtime.md
sha256sum *.py *.js
python3 test_pentome_v03.py && python3 test_pentome_assimilation_cb524.py && python3 test_pentome_trace_cb525.py && python3 test_pentome_runtime_cb619.py && python3 pentome_guard_cb643.py --selftest
echo '{"operation":"pentome.population","input":{"depth":8}}' | python3 pentome_guard_cb643.py
python3 -c "import pentome_unified_cb524 as U, json; print(json.dumps(U.execute({'operation':'registry','input':{}})['result'], indent=1))"
```

Each file below is listed with the SHA-256 of its exact bytes and its repository path.
Send requests through the guard entry point `pentome_guard_cb643.py` (CB-643). It closes the contract gaps found in
CB-619: strict JSON (duplicate keys and non-finite numbers refused), per-operation field allowlists, and boolean flags
for `pentome.graph` `repair` and `pentome.weighted_inquire` `multi`. Accepted requests pass unchanged to the original
dispatcher, so results and receipts are the dispatcher's own. Report any other failures you find.

## Files

### FILE pentome_unified_cb524.py
Repository: `records/instrument_library/pentome_unified_cb524.py` · SHA-256 `afd0609903893f94ce0895c33f57bad81b33b43511f6f304937b6d4709ead7a8`
````python
"""CB-508: provisional common interface over CB400 and PenTOME 0.3.
No arbitrary code execution or automatic natural-language mapping.
Run with JSON stdin, from a directory containing both pinned runtimes.
"""
import hashlib, json, pathlib, subprocess, sys
import pentome_candidate_v03 as P
import pentome_assimilation_cb524 as A
ROOT=pathlib.Path(__file__).resolve().parent
VERSION="0.2-assimilation-candidate"
SHARED={
 "observe.channelCensus":"Finite first-coordinate observation partition",
 "inquire.oneBitOptimum":"Native one-bit inquiry optimum",
 "code.analyse":"Finite modular code distance and corruption census",
 "realize.recurrence":"Minimal recurrence over a supported prime field",
 "realize.traceClasses":"Finite determinant and trace classes"
}
def digest(x):
    return hashlib.sha256(P.canonical(x).encode()).hexdigest()
def execute(req):
    try:
        if not isinstance(req,dict) or set(req)!={"operation","input"}:
            raise ValueError("exactly operation and input required")
        op,p=req["operation"],req["input"]
        if not isinstance(op,str) or not isinstance(p,dict):
            raise ValueError("operation string and input object required")
        if len(P.canonical(req))>100000: raise ValueError("request too large")
        if op=="registry":
            if p: raise ValueError("registry input must be empty")
            data={"pentome."+k:{"purpose":v[0],"required":v[1],"contract":v[2],"engine":"python"} for k,v in P.REGISTRY.items()}
            data.update({k:{"purpose":v,"engine":"node","contract":"CB400 dispatcher; finite computation"} for k,v in SHARED.items()})
            data.update({k:{"purpose":v[0],"required":v[1].split(","),"engine":"python","contract":"bounded explicit finite model; no implicit completeness"} for k,v in A.REGISTRY.items()})
            return {"version":VERSION,"execution":"EXECUTED","result":data}
        if op.startswith("pentome.") and op[8:] in P.REGISTRY:
            native={"op":op[8:],"params":p}
            out=P.execute(native)
            if out.get("execution")=="EXECUTED":
                t=out.get("trace",{})
                bare={k:v for k,v in out.items() if k!="trace"}
                if t.get("request_sha256")!=digest(native) or t.get("response_sha256")!=digest(bare):
                    raise ValueError("native receipt mismatch")
            status=out.get("execution","NOT COMPUTED")
        elif op in A.REGISTRY:
            out=A.execute(op,p)
            status="EXECUTED"
        elif op in SHARED:
            if op=="realize.recurrence" and (type(p.get("p")) is not int or p["p"] not in (2,3,5,7)):
                raise ValueError("recurrence requires a prime field")
            proc=subprocess.run(["node",str(ROOT/"omega_dispatch_cb400.js"),op,P.canonical(p)],capture_output=True,text=True,timeout=20,check=True)
            out=json.loads(proc.stdout)
            if out.get("operation")!=op or out.get("input")!=p:
                if out.get("status")=="COMPUTED": raise ValueError("shared response mismatch")
            status="EXECUTED" if out.get("status")=="COMPUTED" else "NOT COMPUTED"
        else: raise ValueError("unknown operation")
        result={"version":VERSION,"operation":op,"execution":status,"native_response":out}
        result["receipt"]={"request_sha256":digest(req),"response_sha256":digest(result),"scope":"integrity only; not proof or independent verification"}
        return result
    except (ValueError,TypeError,KeyError,OSError,subprocess.SubprocessError,RecursionError) as e:
        return {"version":VERSION,"execution":"NOT COMPUTED","error":str(e)}
if __name__=="__main__":
    try:
        raw=sys.stdin.buffer.read(100001)
        if len(raw)>100000: raise ValueError("input too large")
        print(json.dumps(execute(json.loads(raw)),allow_nan=False))
    except (ValueError,TypeError,RecursionError) as e:
        print(json.dumps({"execution":"NOT COMPUTED","error":str(e)}))
````

### FILE pentome_candidate_v03.py
Repository: `records/instrument_library/pentome_candidate_v03.py` · SHA-256 `273e3b558e42f4fe70551cd288eaa883ad4111a669a9411adea95c299665e361`
````python
"""PenTOME 0.3 candidate: discoverable bounded execution and receipts."""
import hashlib,json,sys
import pentome_candidate_v02 as V
import pentome_cyclotomic as C
from pentome_candidate import integer
VERSION='0.3-candidate'
REGISTRY={
 'population':('Fibonacci counts and signatures',['depth'],'depth 0..100; type-0/type-1 counts'),
 'retrieve':('Exact affine geometry',['depth','index'],'depth 0..100; zero-based valid index'),
 'locate':('Compatible geometric addresses',['depth','point'],'closed box; optional radius and budget; incomplete results retain unexamined intervals'),
 'infer':('Stationary ratio reconstruction',['depth1','depth2'],'exact normalized area bags of size 2 and 5; fixed topology'),
 'inquire':('Finite codebook inquiry',['codes'],'binary strings; optional transcript and errors; global mismatch budget'),
 'residual':('Sparse anomaly reconstruction',['depth','values'],'known baseline; synthetic exact squared sums and signed leaf reads'),
 'weighted_inquire':('One-lie threshold inquiry',['depth','horizon'],'golden depth <=6; multi depth <=4; boolean transcript'),
 'graph':('Additive graph coherence',['vertices','modulus','edges'],'modular differences; optional single-edge repair'),
 'cyclotomic_retrieve':('Exact cyclotomic geometry',['depth','index'],'depth 0..100; integer coefficients in fifth-root ring'),
 'cyclotomic_orders':('Modular order witnesses',['depth'],'3-adic depth 1..100; prime-divisor witnesses'),
}
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)
def digest(x):return hashlib.sha256(canonical(x).encode()).hexdigest()
def execute(request):
    try:
        if not isinstance(request,dict):raise ValueError('request object required')
        op=request['op'];p=request.get('params',{})
        if not isinstance(p,dict):raise ValueError('params object required')
        if len(canonical(request))>100000:raise ValueError('request exceeds 100000 encoded characters')
        if op=='registry':return {'version':VERSION,'execution':'EXECUTED','result':{k:{'purpose':v[0],'required':v[1],'contract':v[2]} for k,v in REGISTRY.items()}}
        if op not in REGISTRY:raise ValueError('unknown operation')
        if any(k not in p for k in REGISTRY[op][1]):raise ValueError('required parameter missing')
        if op=='cyclotomic_retrieve':r={'execution':'EXECUTED','result':C.retrieve(integer(p['depth'],0,100),p['index'])}
        elif op=='cyclotomic_orders':r={'execution':'EXECUTED','result':C.orders(integer(p['depth'],1,100))}
        else:r=V.execute(request)
        r['version']=VERSION;r['operation']=op
        # Hash JSON roundtrip to normalize integer object keys and tuples.
        r=json.loads(json.dumps(r));r['trace']={'request_sha256':digest(request),'response_sha256':digest(r),'contract':REGISTRY[op][2],'scope':'execution receipt, not independent proof'}
        return r
    except (ValueError,TypeError,KeyError,IndexError,AttributeError,OverflowError,RecursionError) as e:return {'version':VERSION,'execution':'NOT COMPUTED','error':str(e)}
if __name__=='__main__':
    try:print(json.dumps(execute(json.load(sys.stdin))))
    except (ValueError,TypeError) as e:print(json.dumps({'execution':'NOT COMPUTED','error':str(e)}))
````

### FILE pentome_candidate_v02.py
Repository: `records/instrument_library/pentome_candidate_v02.py` · SHA-256 `3c47749a649e920acfdcc75636787d3eaa7a60b669c6c3f9466e7adbda1049d8`
````python
"""PenTOME 0.2 candidate extension; requires pentome_candidate.py (0.1)."""
import json, sys
from functools import cmp_to_key, lru_cache
from collections import deque
import pentome_candidate as P
VERSION = '0.2-candidate'

def menu(depth, multi):
    states=[]
    def walk(d,k,t,r):
        if not d:
            yield P.center(t); return
        for j,u in P.children(k,t,r): yield from walk(d-1,j,u,r)
    models=[('golden',P.G)]
    if multi: models += [('half',P.Q('1/2')),('two_thirds',P.Q('2/3'))]
    for name,r in models:
        for i,(x,y) in enumerate(walk(depth,0,P.ROOT,r)):
            states.append((name,i,(x,y,x+y,x-y)))
    masks={}
    for a in range(4):
        order=sorted(range(len(states)),key=cmp_to_key(lambda i,j:(states[i][2][a]-states[j][2][a]).sign()))
        m=0
        for k,i in enumerate(order[:-1]):
            m |= 1<<i
            if (states[order[k+1]][2][a]-states[i][2][a]).sign():
                masks.setdefault(m,(a,states[i][2][a].key()))
    return states,masks

def transition(A,B,M): return A&M,(B&M)|(A&~M)
def choose(A,B,remaining,masks,full):
    def cost(M):
        X,Y=transition(A,B,M); U,V=transition(A,B,full^M)
        return max(remaining*X.bit_count()+Y.bit_count(),remaining*U.bit_count()+V.bit_count()),max((X|Y).bit_count(),(U|V).bit_count())
    return min(masks,key=cost)

def weighted(p):
    n=P.integer(p['depth'],0,6); multi=p.get('multi',False)
    if type(multi) is not bool or (multi and n>4): raise ValueError('multi must be boolean; multi depth <=4')
    h=P.integer(p['horizon'],1,32); t=p.get('transcript',[])
    if not isinstance(t,list) or len(t)>h or any(type(v) is not bool for v in t): raise ValueError('boolean answers within horizon required')
    states,masks=menu(n,multi); full=(1<<len(states))-1; A,B=full,0
    for k,v in enumerate(t):
        if (A|B).bit_count()<=1: raise ValueError('transcript continues after termination')
        M=choose(A,B,h-k,masks,full); A,B=transition(A,B,M if v else full^M)
    S=[list(s[:2]) for i,s in enumerate(states) if (A|B)&(1<<i)]
    nxt=None
    if len(S)>1 and len(t)<h:
        M=choose(A,B,h-len(t),masks,full); a,x=masks[M]; nxt={'projection':['x','y','x+y','x-y'][a],'threshold':x,'relation':'<=','question_id':list(masks).index(M)}
    return {'compatible':S,'next_question':nxt,'remaining':h-len(t),'status':'unique' if len(S)==1 else 'incompatible' if not S else 'ambiguous','hypotheses':len(states),'menu_size':len(masks),'error_budget':1}

def graph(p):
    n=P.integer(p['vertices'],1,128); m=P.integer(p['modulus'],2,10**9); edges=p['edges']
    if not isinstance(edges,list) or len(edges)>512: raise ValueError('at most 512 edges')
    E=[]
    for u,v,d in edges:
        P.integer(u,0,n-1); P.integer(v,0,n-1); P.integer(d,0,m-1)
        if u==v: raise ValueError('self edges not supported')
        E.append((u,v,d))
    def solve(skip=None):
        adj=[[] for _ in range(n)]; z=[None]*n; comp=[None]*n; c=0
        for i,(u,v,d) in enumerate(E):
            if i!=skip: adj[u].append((v,d));adj[v].append((u,-d))
        for root in range(n):
            if z[root] is not None: continue
            z[root]=0;comp[root]=c;c+=1;q=deque([root])
            while q:
                u=q.popleft()
                for v,d in adj[u]:
                    if z[v] is None: z[v]=(z[u]+d)%m;comp[v]=comp[u];q.append(v)
        bad=[{'edge':i,'residual':(z[v]-z[u]-d)%m} for i,(u,v,d) in enumerate(E) if i!=skip and (z[v]-z[u]-d)%m]
        return z,comp,c,bad
    z,comp,c,bad=solve(); repairs=[]
    if p.get('repair',False) is True and bad:
        for i,(u,v,d) in enumerate(E):
            a,b,_,err=solve(i)
            if not err and b[u]==b[v]: repairs.append({'edge':i,'replacement':(a[v]-a[u])%m})
    return {'consistent':not bad,'potential':z,'components':comp,'component_count':c,'violations':bad,'solution_count':str(m**c) if not bad else '0','single_edge_repairs':repairs,'repair_scope':'one changed observed edge; only enumerated for inconsistent graph when requested; consistent does not imply fault-free'}

def execute(request):
    try:
        op=request['op']; p=request['params']
        if op not in ('weighted_inquire','graph'):
            r=P.execute(request); r['version']=VERSION; return r
        result=weighted(p) if op=='weighted_inquire' else graph(p)
        return {'version':VERSION,'operation':op,'execution':'EXECUTED','result':result}
    except (ValueError,TypeError,KeyError,ZeroDivisionError,IndexError,AttributeError,OverflowError) as e:
        return {'version':VERSION,'execution':'NOT COMPUTED','error':str(e)}
if __name__=='__main__':
    try: print(json.dumps(execute(json.load(sys.stdin))))
    except (ValueError,TypeError) as e: print(json.dumps({'execution':'NOT COMPUTED','error':str(e)}))
````

### FILE pentome_candidate.py
Repository: `records/instrument_library/pentome_candidate.py` · SHA-256 `ae48c021d63acaf1bb72ce875ac404816a6a10bfb8f859876523d458c55377c0`
````python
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
````

### FILE pentome_cyclotomic.py
Repository: `records/instrument_library/pentome_cyclotomic.py` · SHA-256 `e4a108ecfb27fa51cc2950ea6e21bc221b2c9d55e56d8c0426d210de0ecae6d8`
````python
"""CB-502 exact fifth-root ring, indexed geometry and modular order."""
from math import prod
from pentome_candidate import counts, integer
ZERO=(0,0,0,0); ONE=(1,0,0,0); Z=(0,1,0,0); PHI=(0,0,-1,-1)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,k):return tuple(x*k for x in a)
def mul(a,b,m=None):
    c=[0]*7
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for i in range(6,3,-1):
        for j in range(1,5):c[i-j]-=c[i]
    return tuple(x if m is None else x%m for x in c[:4])
def power(a,n,m=None):
    b=ONE
    while n:
        if n&1:b=mul(b,a,m)
        a=mul(a,a,m);n//=2
    return b
G=sub(PHI,ONE); E=scale(power(Z,3),-1); ROOT=(ZERO,ONE,E)
def children(k,t):
    a,b,c=t
    def L(x,y):return add(x,mul(sub(y,x),G))
    if k==0:
        p=L(a,b);return [(0,(c,p,b)),(1,(p,c,a))]
    q,r=L(b,a),L(b,c);return [(1,(r,c,a)),(1,(q,r,b)),(0,(r,q,a))]
def retrieve(n,i):
    C=counts(n);integer(i,0,C[n][0]-1);k,t=0,ROOT
    for d in range(n,0,-1):
        for j,u in children(k,t):
            if i<C[d-1][j]:k,t=j,u;break
            i-=C[d-1][j]
    return {'kind':k,'vertices':t,'centroid_numerator':add(add(t[0],t[1]),t[2]),'centroid_denominator':3,'basis':'1,z,z^2,z^3; z=exp(2*pi*i/5)'}
def orders(k):
    m=3**k;L=8*3**(k-1);gen=mul(PHI,Z,m)
    result={}
    for name,a,n,primes in [('phi',PHI,L,[2]+([3] if k>1 else [])),('rotation',Z,5,[5]),('combined',gen,5*L,[2,5]+([3] if k>1 else []))]:
        closure=power(a,n,m)==ONE; proper={str(p):power(a,n//p,m)!=ONE for p in primes}
        result[name]={'order':n,'closure':closure,'prime_divisor_checks':proper,'verified':closure and all(proper.values())}
    return {'modulus':m,'states':str(m**4),'orders':result}
````

### FILE pentome_assimilation_cb524.py
Repository: `records/instrument_library/pentome_assimilation_cb524.py` · SHA-256 `fad94f5060acc1ba370a1a1237e635388922cff6928a93aa34fb255c8211b313`
````python
"""CB524 bounded explicit finite-model operations. Candidate, not canonical."""
import json
from collections import deque
REGISTRY={
 "observe.historyPartition":("Partition explicit histories","histories"),
 "inquire.minimaxExperiment":("Minimize worst surviving model count","predictions"),
 "code.compatibleHistories":("Filter histories by Hamming budget","histories,observed,errors"),
 "realize.shortestFinitePath":("Shortest path in explicit directed graph","transitions,start,target")
}
def rows(x):
    if not isinstance(x,list) or not x or len(x)>10000 or any(not isinstance(r,list) for r in x):
        raise ValueError("nonempty bounded row array required")
    if any(len(r)!=len(x[0]) for r in x) or len(x)*len(x[0])>100000:
        raise ValueError("rectangular bounded matrix required")
    if any(type(v) is not int for r in x for v in r):
        raise ValueError("integer symbols required")
    return x
def execute(op,p):
    if op not in REGISTRY: raise ValueError("unknown operation")
    if not isinstance(p,dict) or set(p)!=set(REGISTRY[op][1].split(",")):
        raise ValueError("incorrect input fields")
    if op=="observe.historyPartition":
        h=rows(p["histories"]);g={}
        for i,r in enumerate(h):g.setdefault(tuple(r),[]).append(i)
        return {"groups":list(g.values()),"largest_fiber":max(map(len,g.values()))}
    if op=="inquire.minimaxExperiment":
        h=rows(p["predictions"])
        if not h[0]:raise ValueError("no experiments")
        scores=[]
        for col in zip(*h):
            g={}
            for v in col:g[v]=g.get(v,0)+1
            scores.append(max(g.values()))
        return {"scores":scores,"optimal_experiments":[i for i,v in enumerate(scores) if v==min(scores)]}
    if op=="code.compatibleHistories":
        h=rows(p["histories"]);y=p["observed"];e=p["errors"]
        if not isinstance(y,list) or len(y)!=len(h[0]) or any(type(v) is not int for v in y) or type(e) is not int or not 0<=e<=len(y):
            raise ValueError("invalid observation or budget")
        d=[sum(a!=b for a,b in zip(r,y)) for r in h]
        c=[i for i,v in enumerate(d) if v<=e]
        return {"compatible":c,"distances":d,"status":"UNIQUE" if len(c)==1 else "AMBIGUOUS" if c else "INCONSISTENT"}
    h=rows(p["transitions"]);s=p["start"];t=p["target"];n=len(h)
    if any(not 0<=v<n for r in h for v in r) or any(type(v) is not int or not 0<=v<n for v in (s,t)):
        raise ValueError("invalid state index")
    parent={s:None};q=deque([s])
    while q:
        x=q.popleft()
        if x==t:
            path=[]
            while parent[x] is not None:
                x,u=parent[x];path.append(u)
            return {"status":"FOUND","actions":path[::-1],"distance":len(path)}
        for u,v in enumerate(h[x]):
            if v not in parent:parent[v]=(x,u);q.append(v)
    return {"status":"UNREACHABLE","reachable":sorted(parent)}
if __name__=="__main__":
    import sys
    try:
        raw=sys.stdin.buffer.read(100001)
        if len(raw)>100000:raise ValueError("request too large")
        req=json.loads(raw)
        if set(req)!={"operation","input"}:raise ValueError("invalid request")
        print(json.dumps({"execution":"EXECUTED","result":execute(req["operation"],req["input"])}))
    except (ValueError,TypeError,KeyError,RecursionError) as e:
        print(json.dumps({"execution":"NOT COMPUTED","error":str(e)}))
````

### FILE pentome_trace_cb525.py
Repository: `records/instrument_library/pentome_trace_cb525.py` · SHA-256 `79b14e42e5b7fdb1c03c43d1ee9f5ddecea27d051673b5b72a0400842fd3cad6`
````python
"""CB-509: provisional trace record and deterministic replay verifier.
Integrity is not origin authentication, independent verification, or proof.
Only replay trusted installed code; never execute source supplied by a trace.
"""
import hashlib,json,pathlib,sys
import pentome_unified_cb524 as U
ROOT=pathlib.Path(__file__).resolve().parent
SCHEMA="omega42.pentome.trace/0.2"
NAMES=("pentome_candidate.py","pentome_candidate_v02.py","pentome_candidate_v03.py","pentome_cyclotomic.py","pentome_unified_cb524.py","pentome_assimilation_cb524.py","pentome_trace_cb525.py","omega_dispatch_cb400.js","omega_observe_cb400.js","omega_inquire_cb400.js","omega_code_cb400.js","omega_realize_cb400.js")
FIELDS={"schema","sources","request","response","interpretation","trace_sha256"}
def sources():
    return {n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in NAMES}
def interpretation(x):
    if not isinstance(x,dict) or set(x)!={"subproblem","assumptions","alternatives","limitations"}:
        raise ValueError("interpretation fields required")
    if not isinstance(x["subproblem"],str) or not x["subproblem"].strip():
        raise ValueError("nonempty subproblem required")
    for k in ("assumptions","alternatives","limitations"):
        if not isinstance(x[k],list) or any(not isinstance(v,str) or not v.strip() for v in x[k]):
            raise ValueError(k+" must be a list of nonempty strings")
    if len(U.P.canonical(x))>20000: raise ValueError("interpretation too large")
    return x
def create(req,notes):
    notes=interpretation(notes)
    pins=sources()
    response=U.execute(req)
    if sources()!=pins: raise ValueError("runtime files changed during execution")
    record={"schema":SCHEMA,"sources":pins,"request":req,"response":response,"interpretation":notes}
    record["trace_sha256"]=U.digest(record)
    return json.loads(U.P.canonical(record))
def verify(record,replay=False):
    result={"integrity":"FAIL","source_match":"NOT CHECKED","replay":"NOT REQUESTED","mathematical_proof":"NOT ESTABLISHED","origin_authentication":"NOT ESTABLISHED","interpretation_verified":False}
    try:
        if not isinstance(record,dict) or set(record)!=FIELDS or record["schema"]!=SCHEMA: raise ValueError("trace schema mismatch")
        if len(U.P.canonical(record))>5000000: raise ValueError("trace too large")
        interpretation(record["interpretation"])
        bare={k:v for k,v in record.items() if k!="trace_sha256"}
        if U.digest(bare)!=record["trace_sha256"]: raise ValueError("trace digest mismatch")
        q,r=record["request"],record["response"]
        if not isinstance(r,dict) or r.get("execution") not in ("EXECUTED","NOT COMPUTED"): raise ValueError("invalid execution status")
        if r.get("execution")=="EXECUTED" and isinstance(q,dict) and q.get("operation")!="registry":
            t=r.get("receipt")
            if not isinstance(t,dict) or r.get("operation")!=q.get("operation"): raise ValueError("missing or inconsistent receipt")
            if t.get("request_sha256")!=U.digest(q) or t.get("response_sha256")!=U.digest({k:v for k,v in r.items() if k!="receipt"}): raise ValueError("dispatcher receipt mismatch")
        result["integrity"]="PASS"
        result["source_match"]="MATCH" if record["sources"]==sources() else "MISMATCH"
        if replay:
            result["replay"]="NOT RUN"
            if result["source_match"]!="MATCH": return result
            if r["execution"]!="EXECUTED": return result
            fresh=U.execute(q)
            if record["sources"]!=sources(): raise ValueError("runtime files changed during replay")
            result["replay"]="MATCH" if U.P.canonical(fresh)==U.P.canonical(r) else "MISMATCH"
        return result
    except (ValueError,TypeError,KeyError,OSError,RecursionError) as e:
        result["error"]=str(e)
        return result
if __name__=="__main__":
    try:
        raw=sys.stdin.buffer.read(5000001)
        if len(raw)>5000000: raise ValueError("input too large")
        q=json.loads(raw)
        if not isinstance(q,dict): raise ValueError("object required")
        if q.get("action")=="create": out=create(q["request"],q["interpretation"])
        elif q.get("action")=="verify": out=verify(q["record"],q.get("replay") is True)
        else: raise ValueError("unknown action")
        print(json.dumps(out,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError,RecursionError) as e:
        print(json.dumps({"error":str(e)}))
````

### FILE omega_dispatch_cb400.js
Repository: `records/instrument_library/omega_dispatch_cb400.js` · SHA-256 `81939c1cb33228f81a262d8a78c3c661419bdbc944268466f39136baf015cf91`
````javascript
// CB-400 — Claude. Allowlisted dispatcher for the Stage IV shared modules (UNIVERSAL_INSTRUMENT.md, migration step 4).
// A request names one allowlisted operation and gives JSON inputs; the answer is the CB-306 adapter envelope.
// Unknown operations and malformed inputs fail closed. No evaluation of code, no I/O, no network.
// Use: const { dispatch } = require("./omega_dispatch_cb400.js"); dispatch({operation: "observe.channelCensus", input: {...}})
"use strict";
const O = require("./omega_observe_cb400.js"), I = require("./omega_inquire_cb400.js");
const C = require("./omega_code_cb400.js"), R = require("./omega_realize_cb400.js");

const int = (x, lo, hi, name) => { if (!Number.isInteger(x) || x < lo || x > hi) throw Error("input " + name + " must be an integer in [" + lo + ", " + hi + "]"); return x; };
const intList = (x, lo, hi, name, maxLen) => { if (!Array.isArray(x) || x.length > maxLen) throw Error("input " + name + " must be a list of at most " + maxLen); x.forEach(v => int(v, lo, hi, name)); return x; };
function channel(sys, input) {
  if (input.mask !== undefined) return O.firstCoord(sys, O.maskRule(int(input.mask, 0, 255, "mask")));
  if (input.set !== undefined) return O.firstCoord(sys, O.setRule(intList(input.set, 0, sys.m - 1, "set", sys.m)));
  if (input.residue !== undefined) return O.firstCoord(sys, a => a % int(input.residue, 2, sys.m, "residue"));
  throw Error("input needs one of mask, set, residue");
}
const OPS = {
  // the partition of (Z/m)^2 under T(a,b) = (b, c a + d b) read through a first-coordinate channel over the full period
  "observe.channelCensus": input => {
    const sys = O.linear2(int(input.m, 2, 243, "m"), int(input.c ?? 1, 0, 242, "c"), int(input.d ?? 1, 0, 242, "d"));
    if (sys.n > 59049) throw Error("state space too large");
    const L = O.period(sys), h = O.history(sys, channel(sys, input), O.range(L)), p = O.partition(h);
    const depths = O.identificationDepths(h);
    return { states: sys.n, period: L, classes: p.count, complete: p.count === sys.n, residualBits: O.conditionalEntropy(p),
      fiberHistogram: O.histogram(p.sizes), identificationDepthHistogram: p.count === sys.n ? O.histogram(depths) : null };
  },
  // adaptive and fixed query optimum for a one-bit first-coordinate channel on the native (Z/9)^2
  "inquire.oneBitOptimum": input => {
    const sys = O.linear2(9), h = O.history(sys, channel(sys, input), O.range(24));
    if (O.partition(h).count !== 81) return { complete: false };
    const pl = I.planner(I.testsFromHistory(h)), S = I.full(81);
    return { complete: true, adaptiveWorst: pl.worst(S), minimumTotalDepth: pl.total(S), optimalRootPhases: pl.optimalRoots(S),
      informationBound: I.infoBound(81), consecutiveWorst: Math.max(...O.identificationDepths(h)) };
  },
  // distance, census and certificates of the linear code given by rows over Z/q
  "code.analyse": input => {
    const q = int(input.q, 2, 9, "q"); if (!Array.isArray(input.rows) || input.rows.length < 1 || input.rows.length > 8) throw Error("rows: 1 to 8");
    input.rows.forEach(r => intList(r, 0, q - 1, "row", 3));
    const code = C.linearCode(input.rows, q);
    return { length: code.n, messages: code.words.length, minDistance: C.minDistance(code), weights: C.weightHistogram(code),
      single: code.n >= 1 ? C.corruptionCensus(code, 1) : null, double: code.n >= 2 ? C.corruptionCensus(code, 2) : null };
  },
  // Hankel rank and minimal recurrence of a sequence over F_p
  "realize.recurrence": input => {
    const p = int(input.p, 2, 7, "p"), y = intList(input.sequence, 0, p - 1, "sequence", 64), n = int(input.maxOrder, 0, 6, "maxOrder");
    const f = R.minimalFits(y, n, p);
    return { order: f.order, fits: f.fits, unique: f.fits.length === 1, linearComplexity: R.berlekampMassey(y, p) };
  },
  // trace classes of 2x2 matrices mod m of order n with X^(n/2) = -I (det -1), by Cayley-Hamilton
  "realize.traceClasses": input => {
    const m = int(input.m, 2, 81, "m"), n = int(input.n, 2, 200, "n"); if (n % 2) throw Error("n must be even");
    const ts = R.traceClassesCH(m, n);
    return { traces: ts, perTrace: ts.map(t => R.countDetTrace(m, -1, t)) };
  }
};
function dispatch(req) {
  const base = { schema: "omega42.envelope/0.1", instrument_id: "omega_shared_modules_cb400", version: "1.0", source_ref: "records/instrument_library (CB-400)" };
  if (!req || typeof req.operation !== "string" || !Object.prototype.hasOwnProperty.call(OPS, req.operation))
    return { ...base, status: "REFUSED", exact_result: null, limitations: ["unknown operation; allowlist: " + Object.keys(OPS).join(", ")] };
  try {
    const result = OPS[req.operation](req.input || {});
    return { ...base, operation: req.operation, input: req.input, status: "COMPUTED", exact_result: result,
      assumptions: ["noiseless deterministic observation unless stated", "uniform prior for entropy and means"],
      limitations: ["finite exact computation; no physical or empirical claim"], provenance: { modules: [O.VERSION, I.VERSION, C.VERSION, R.VERSION] } };
  } catch (e) {
    return { ...base, operation: req.operation, status: "REFUSED", exact_result: null, limitations: [String(e.message)] };
  }
}
module.exports = { dispatch, OPERATIONS: Object.keys(OPS) };
if (require.main === module) {
  const op = process.argv[2], input = process.argv[3] ? JSON.parse(process.argv[3]) : {};
  console.log(JSON.stringify(dispatch({ operation: op, input }), null, 2));
}
````

### FILE omega_observe_cb400.js
Repository: `records/instrument_library/omega_observe_cb400.js` · SHA-256 `a1e39505a21c295d020ee6edcab34b81aad7a9c4e57f1f169b0e381d711d4576`
````javascript
// CB-400 — Claude. Shared module "observe" (Stage IV of UNIVERSAL_INSTRUMENT.md; CB-399 overlap audit).
// Observation of a finite deterministic system: histories, partitions, fibers, collision sets, joint refinement,
// completeness certificates and conditional entropy under a uniform prior.
// Consolidates the observation routines of F-21 (CB-098), CB-340, CB-316, CB-379, CB-381, CB-383 to CB-387.
// Pure functions, no I/O. Use: const O = require("./omega_observe_cb400.js").
"use strict";

// A system: states 0..n-1 with a successor map. linear2(m, c, d) is T(a,b) = (b, c a + d b) mod m on (Z/m)^2,
// state index a*m + b; the native law is c = d = 1.
function linear2(m, c = 1, d = 1) {
  if (!Number.isInteger(m) || m < 2) throw Error("observe.linear2: modulus");
  const n = m * m, next = new Int32Array(n), a = new Int32Array(n), b = new Int32Array(n);
  for (let s = 0; s < n; s++) {
    a[s] = Math.floor(s / m); b[s] = s % m;
    next[s] = b[s] * m + (((c * a[s] + d * b[s]) % m) + m) % m;
  }
  return { kind: "linear2", m, c, d, n, next, a, b, state: (x, y) => x * m + y, pair: s => [a[s], b[s]] };
}

// The period of the whole map (lcm of the cycle lengths), for a bijective successor map.
function period(sys) {
  const seen = new Uint8Array(sys.n); let L = 1;
  const g = (x, y) => (y ? g(y, x % y) : x);
  for (let s = 0; s < sys.n; s++) {
    if (seen[s]) continue;
    let t = s, len = 0;
    do { seen[t] = 1; t = sys.next[t]; len++; } while (t !== s);
    L = L / g(L, len) * len;
  }
  return L;
}

// history(sys, f, phases): for every state, the readings f(state at phase t) for t in phases (ascending, from 0).
// f maps a state index to an integer reading. Returns an array of arrays (states x phases).
function history(sys, f, phases) {
  const ph = Array.from(phases), maxT = ph.length ? Math.max(...ph) : -1, want = new Set(ph);
  const out = [];
  for (let s = 0; s < sys.n; s++) {
    const h = []; let t = s;
    for (let k = 0; k <= maxT; k++) { if (want.has(k)) h.push(f(t)); t = sys.next[t]; }
    out.push(h);
  }
  return out;
}
const range = n => Array.from({ length: n }, (_, i) => i);

// first-coordinate channels on linear2 systems
const firstCoord = (sys, g) => s => g(sys.a[s]);
// one-bit rule by mask: bit a-1 encodes O(a) = 1 for a = 1..8, O(0) = 0 (CB-381 convention)
const maskRule = mask => a => (a ? (mask >> (a - 1)) & 1 : 0);
const setRule = set => { const S = new Set(set); return a => +S.has(a); };

// partition from signatures: classes in order of first appearance; returns {label:Int32Array, sizes:[...], count}
function partition(signatures) {
  const map = new Map(), label = new Int32Array(signatures.length), sizes = [];
  signatures.forEach((h, s) => {
    const k = Array.isArray(h) ? h.join(",") : String(h);
    if (!map.has(k)) { map.set(k, sizes.length); sizes.push(0); }
    label[s] = map.get(k); sizes[label[s]]++;
  });
  return { label, sizes, count: sizes.length };
}
// common refinement of several partitions over the same states
function joint(parts) {
  const n = parts[0].label.length;
  return partition(range(n).map(s => parts.map(p => p.label[s]).join(":")));
}
// fiber sizes of one state along consecutive prefixes 0..depth of a history table
function fibersAlong(hist, seed, depth) {
  const out = [];
  for (let d = 0; d <= depth; d++) {
    const key = hist[seed].slice(0, d).join(",");
    out.push(hist.reduce((c, h) => c + (h.slice(0, d).join(",") === key ? 1 : 0), 0));
  }
  return out;
}
// least consecutive prefix length identifying each state (null if never within the table)
function identificationDepths(hist) {
  const n = hist.length, L = hist[0].length, out = new Array(n).fill(null);
  for (let d = 0; d <= L; d++) {
    const p = partition(hist.map(h => h.slice(0, d)));
    for (let s = 0; s < n; s++) if (out[s] === null && p.sizes[p.label[s]] === 1) out[s] = d;
  }
  return out;
}
// collision set: unordered pairs i<j with equal labels, encoded i*n+j, ascending
function collisions(part) {
  const n = part.label.length, c = [];
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (part.label[i] === part.label[j]) c.push(i * n + j);
  return c;
}
const intersect = (A, B) => { const S = new Set(B); return A.filter(x => S.has(x)); };
// completeness certificate for a coalition: complete iff the collision sets have empty intersection;
// otherwise a witness pair is returned.
function completeness(parts) {
  const common = parts.map(collisions).reduce((a, b) => intersect(a, b));
  const n = parts[0].label.length;
  return { complete: common.length === 0, witness: common.length ? [Math.floor(common[0] / n), common[0] % n] : null, common };
}
// conditional entropy H(X | partition) in bits, uniform prior over states
function conditionalEntropy(part) {
  const n = part.label.length;
  return part.sizes.reduce((h, k) => h + k / n * Math.log2(k), 0);
}
function histogram(values) {
  const h = {};
  for (const v of values) h[v] = (h[v] || 0) + 1;
  return h;
}

module.exports = { linear2, period, history, range, firstCoord, maskRule, setRule, partition, joint, fibersAlong,
  identificationDepths, collisions, intersect, completeness, conditionalEntropy, histogram, VERSION: "observe 1.0 (CB-400)" };
````

### FILE omega_inquire_cb400.js
Repository: `records/instrument_library/omega_inquire_cb400.js` · SHA-256 `22ab694038969ce6afe9706e337d9ec84dce6747a56bb16b26431eca77e20d4f`
````javascript
// CB-400 — Claude. Shared module "inquire" (Stage IV of UNIVERSAL_INSTRUMENT.md; CB-399 overlap audit).
// Query planning over a finite set of states: adaptive minimax depth, minimum total (mean) depth, and fixed schedules.
// Consolidates CB-245, CB-315, CB-380, CB-381 and the query parts of CB-389.
// A test is a list of outcome masks (BigInt bitsets over the states) that partition the state set.
// Pure functions, no I/O. Use: const I = require("./omega_inquire_cb400.js").
"use strict";

const popcount = x => { let c = 0; while (x) { x &= x - 1n; c++; } return c; };
const full = n => (1n << BigInt(n)) - 1n;

// tests from a history table (states x phases): one test per phase, one mask per reading value
function testsFromHistory(hist) {
  const n = hist.length, L = hist[0].length, tests = [];
  for (let j = 0; j < L; j++) {
    const by = new Map();
    for (let s = 0; s < n; s++) { const v = hist[s][j]; by.set(v, (by.get(v) || 0n) | (1n << BigInt(s))); }
    tests.push([...by.values()]);
  }
  return tests;
}
// the outcome classes of test t restricted to S (only nonempty ones)
const split = (t, S) => t.map(m => m & S).filter(x => x !== 0n);

// adaptive planner. worst(S): minimax depth, by the decision form "S can be resolved within d questions" with the capacity
// bound |S| <= arity^d and memoised bounds (as CB-381); total(S): minimum total leaf depth (mean depth x |S|).
function planner(tests) {
  const arity = Math.max(...tests.map(t => t.length));
  const lo = new Map(), hi = new Map(), A = new Map();   // lo: largest d known infeasible; hi: smallest d known feasible
  function feasible(S, d) {
    const n = popcount(S); if (n <= 1) return true; if (d <= 0 || n > arity ** d) return false;
    if ((hi.get(S) ?? Infinity) <= d) return true; if ((lo.get(S) ?? -1) >= d) return false;
    const cands = [];
    for (const t of tests) { const parts = split(t, S); if (parts.length < 2) continue;
      const sizes = parts.map(popcount); if (Math.max(...sizes) > arity ** (d - 1)) continue; cands.push([Math.max(...sizes), parts]); }
    cands.sort((x, y) => x[0] - y[0]);
    for (const [, parts] of cands) if (parts.every(p => feasible(p, d - 1))) { hi.set(S, Math.min(hi.get(S) ?? Infinity, d)); return true; }
    lo.set(S, Math.max(lo.get(S) ?? -1, d)); return false;
  }
  function worst(S) {
    const n = popcount(S); if (n <= 1) return 0;
    let d = Math.ceil(Math.log(n) / Math.log(arity) - 1e-12);
    while (!feasible(S, d)) { d++; if (d > tests.length + n) return Infinity; }
    return d;
  }
  function total(S) {
    const n = popcount(S); if (n <= 1) return 0;
    if (A.has(S)) return A.get(S);
    let best = Infinity;
    for (const t of tests) {
      const parts = split(t, S); if (parts.length < 2) continue;
      let v = n; for (const p of parts) { v += total(p); if (v >= best) break; }
      best = Math.min(best, v);
    }
    A.set(S, best); return best;
  }
  // root tests attaining the minimax optimum
  function optimalRoots(S) {
    const w = worst(S), out = [];
    tests.forEach((t, i) => { const parts = split(t, S); if (parts.length >= 2 && parts.every(p => feasible(p, w - 1))) out.push(i); });
    return out;
  }
  return { worst, total, feasible, optimalRoots, memoSize: () => lo.size + hi.size };
}

// does a fixed set of phases (indices into the history) separate every state?
function separates(hist, phases) {
  const seen = new Set();
  for (const h of hist) { const k = phases.map(p => h[p]).join(","); if (seen.has(k)) return false; seen.add(k); }
  return true;
}
// lexicographic combinations of {0..L-1} of size k
function* combinations(L, k) {
  const c = Array.from({ length: k }, (_, i) => i);
  if (k > L) return;
  while (true) {
    yield c.slice();
    let i = k - 1; while (i >= 0 && c[i] === L - k + i) i--;
    if (i < 0) return;
    c[i]++; for (let j = i + 1; j < k; j++) c[j] = c[j - 1] + 1;
  }
}
// smallest fixed schedule: for k = 1, 2, ... test all k-subsets in lexicographic order; return the first separating one
// with the number of subsets tested in total and at each size.
function minimumSchedule(hist, maxK) {
  const L = hist[0].length, tested = {}; let total = 0;
  for (let k = 1; k <= (maxK || L); k++) {
    tested[k] = 0;
    for (const c of combinations(L, k)) { tested[k]++; total++; if (separates(hist, c)) return { schedule: c, size: k, tested, total }; }
  }
  return { schedule: null, size: null, tested, total };
}
const binom = (n, k) => { let v = 1; for (let i = 1; i <= k; i++) v = v * (n - i + 1) / i; return v; };
const infoBound = (n, arity = 2) => Math.ceil(Math.log(n) / Math.log(arity) - 1e-12);

module.exports = { popcount, full, testsFromHistory, split, planner, separates, combinations, minimumSchedule, binom, infoBound,
  VERSION: "inquire 1.0 (CB-400)" };
````

### FILE omega_code_cb400.js
Repository: `records/instrument_library/omega_code_cb400.js` · SHA-256 `afb60bb294885bf38d7261c6c457a53d7cdd583259c8bb99688cc6348098c04d`
````javascript
// CB-400 — Claude. Shared module "code" (Stage IV of UNIVERSAL_INSTRUMENT.md; CB-399 overlap audit).
// Native linear codes and evidence under faults: codewords, distances, radius decoding, erasures, corruption censuses,
// rank over a prime field, fault-support certificates, candidate sets, group majority and exact policy probabilities.
// Consolidates CB-229, CB-253, CB-388, CB-389, CB-390 and CB-391.
// Pure functions, no I/O. Use: const C = require("./omega_code_cb400.js").
"use strict";

const mod = (x, q) => ((x % q) + q) % q;
const popc = x => { let c = 0; while (x) { x &= x - 1; c++; } return c; };   // bits of a small mask
// all messages of length k over Z/q, lexicographic (first coordinate slowest)
function messages(k, q) {
  const out = [], v = new Array(k).fill(0), total = q ** k;
  for (let i = 0; i < total; i++) { let r = i; for (let j = k - 1; j >= 0; j--) { v[j] = r % q; r = Math.floor(r / q); } out.push(v.slice()); }
  return out;
}
// linear code: rows are the coordinate functionals (each of length k); codeword of message x is (row . x mod q)
function linearCode(rows, q) {
  const k = rows[0].length, msgs = messages(k, q);
  const enc = x => rows.map(r => mod(r.reduce((s, c, i) => s + c * x[i], 0), q));
  return { rows, q, k, n: rows.length, msgs, words: msgs.map(enc), enc };
}
const distance = (x, y) => x.reduce((d, v, i) => d + (v !== y[i] ? 1 : 0), 0);
function minDistance(code) {
  let d = Infinity;
  for (let i = 0; i < code.words.length; i++) for (let j = i + 1; j < code.words.length; j++) d = Math.min(d, distance(code.words[i], code.words[j]));
  return d;
}
function weightHistogram(code) {
  const h = {};
  code.words.forEach(w => { const z = w.filter(v => v !== 0).length; if (z) h[z] = (h[z] || 0) + 1; });
  return h;
}
// unique decoding within radius r: index of the message, or null (rejected / ambiguous)
function decode(code, word, r = 1) {
  let hit = null;
  for (let i = 0; i < code.words.length; i++) if (distance(code.words[i], word) <= r) { if (hit !== null) return null; hit = i; }
  return hit;
}
// recovery from known erasures: the unique message agreeing on the other positions, or null
function eraseRecover(code, word, erased) {
  const E = new Set(erased); let hit = null;
  for (let i = 0; i < code.words.length; i++)
    if (code.words[i].every((v, j) => E.has(j) || v === word[j])) { if (hit !== null) return null; hit = i; }
  return hit;
}
// every pattern of exactly e symbol errors (each nonzero additive shift) on every codeword: corrected / rejected / miscorrected
function corruptionCensus(code, e, r = 1) {
  const res = { corrected: 0, rejected: 0, miscorrected: 0 };
  const shifts = messages(e, code.q - 1).map(v => v.map(x => x + 1));
  code.words.forEach((w, i) => {
    for (const pos of combos(code.n, e)) for (const sh of shifts) {
      const y = w.slice(); pos.forEach((p, k) => { y[p] = mod(y[p] + sh[k], code.q); });
      const d = decode(code, y, r);
      if (d === null) res.rejected++; else if (d === i) res.corrected++; else res.miscorrected++;
    }
  });
  return res;
}
function* combos(n, k) {
  const c = Array.from({ length: k }, (_, i) => i); if (k > n) return;
  while (true) { yield c.slice(); let i = k - 1; while (i >= 0 && c[i] === n - k + i) i--; if (i < 0) return; c[i]++; for (let j = i + 1; j < k; j++) c[j] = c[j - 1] + 1; }
}
// rank over the prime field F_p
function rankModP(rows, p) {
  const M = rows.map(r => r.map(v => mod(v, p))); let rk = 0;
  const inv = a => { for (let x = 1; x < p; x++) if ((a * x) % p === 1) return x; throw Error("code.rankModP: not invertible"); };
  for (let c = 0; c < (M[0] ? M[0].length : 0); c++) {
    const piv = M.findIndex((r, i) => i >= rk && r[c] !== 0); if (piv < 0) continue;
    [M[rk], M[piv]] = [M[piv], M[rk]]; const f = inv(M[rk][c]); M[rk] = M[rk].map(v => (v * f) % p);
    M.forEach((r, i) => { if (i !== rk && r[c]) { const g = r[c]; M[i] = r.map((v, j) => mod(v - g * M[rk][j], p)); } });
    rk++;
  }
  return rk;
}
// fault-support certificates (CB-391): selection S and fault masks are bitmasks over the rows; the empty fault is implicit.
// detection: every nonzero difference survives outside any single fault; correction: outside any union of two faults.
function surviving(rows, mask) { return rows.filter((_, i) => mask >> i & 1); }
function certify(rows, p, S, faults) {
  const k = rows[0].length, FF = [0, ...faults];
  const fullRank = m => m !== 0 && rankModP(surviving(rows, m), p) === k;
  return { detect: FF.every(F => fullRank(S & ~F)), correct: FF.every(F => FF.every(G => fullRank(S & ~(F | G)))) };
}
// candidate set K(y) of messages compatible with a received word under at most one admissible fault (or none)
function candidates(code, y, faults) {
  const FF = [0, ...faults], out = [];
  code.words.forEach((w, i) => { if (FF.some(F => w.every((v, j) => (F >> j & 1) || v === y[j]))) out.push(i); });
  return out;
}
// exact rationals with BigInt
const gcd = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
function Q(n, d = 1n) { n = BigInt(n); d = BigInt(d); if (d < 0n) { n = -n; d = -d; } const g = gcd(n, d) || 1n; return { n: n / g, d: d / g }; }
const qadd = (x, y) => Q(x.n * y.d + y.n * x.d, x.d * y.d), qmul = (x, y) => Q(x.n * y.n, x.d * y.d);
const qeq = (x, y) => x.n === y.n && x.d === y.d, qnum = x => Number(x.n) / Number(x.d), qstr = x => x.n + "/" + x.d;
// exact outcome probabilities of a decision policy under independent symmetric symbol noise: each symbol keeps its value
// with probability 1-p and moves to each other value with probability p/(q-1); messages uniform.
// policy(word) returns {decision: message index or null, used: symbols read}.
function policyProbabilities(code, p, policy) {
  const q = code.q, keep = qadd(Q(1), qmul(Q(-1), p)), move = qmul(p, Q(1, q - 1)), shifts = messages(code.n, q);
  let correct = Q(0), reject = Q(0), wrong = Q(0), used = Q(0); const wMsg = Q(1, code.words.length);
  code.words.forEach((w, i) => {
    for (const s of shifts) {
      let pr = wMsg; for (const v of s) pr = qmul(pr, v ? move : keep);
      const y = w.map((v, j) => mod(v + s[j], q)), r = policy(y);
      if (r.decision === null) reject = qadd(reject, pr); else if (r.decision === i) correct = qadd(correct, pr); else wrong = qadd(wrong, pr);
      used = qadd(used, qmul(pr, Q(r.used)));
    }
  });
  return { correct, reject, wrong, used };
}
// group majority (CB-390): groups return candidate states; majority of >= 2 agreeing, else reject
function majority(cands) {
  const c = new Map(); cands.forEach(x => c.set(x, (c.get(x) || 0) + 1));
  let best = null, n = 0; for (const [k, v] of c) if (v > n) { best = k; n = v; }
  return n >= 2 ? best : null;
}
// Plotkin pair count: the most distinct unordered pairs one q-ary coordinate can separate among M messages
function maxSeparatedPairs(M, q) {
  const base = Math.floor(M / q), extra = M % q, sizes = Array.from({ length: q }, (_, i) => base + (i < extra ? 1 : 0));
  let same = 0; sizes.forEach(s => { same += s * (s - 1) / 2; });
  return M * (M - 1) / 2 - same;
}

module.exports = { mod, popc, messages, linearCode, distance, minDistance, weightHistogram, decode, eraseRecover, corruptionCensus, combos,
  rankModP, surviving, certify, candidates, Q, qadd, qmul, qeq, qnum, qstr, policyProbabilities, majority, maxSeparatedPairs,
  VERSION: "code 1.0 (CB-400)" };
````

### FILE omega_realize_cb400.js
Repository: `records/instrument_library/omega_realize_cb400.js` · SHA-256 `288745d8942c140fd7eeb265cf0869a76e8563cced8d839a2fd11f8dfbfad229`
````javascript
// CB-400 — Claude. Shared module "realize" (Stage IV of UNIVERSAL_INSTRUMENT.md; CB-399 overlap audit).
// Identification and representation: Hankel rank and minimal recurrences over F_p (by enumeration and by Berlekamp-Massey),
// the reversible two-coordinate laws over F_3 with their polynomial form, orbit census and Pareto frontier,
// transition-query identification, and 2x2 matrices modulo m with orders and trace classes (Cayley-Hamilton).
// Consolidates CB-392 to CB-397 and the CB-399 trace-class proof. New to the library (CB-399 audit).
// Pure functions, no I/O. Use: const R = require("./omega_realize_cb400.js").
"use strict";
const { rankModP, mod } = require("./omega_code_cb400.js");

// Hankel matrices: finite n x n from y[0..2n-2], and cyclic L x L for a periodic sequence of period L
const hankelRank = (y, n, p) => rankModP(Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => y[i + j])), p);
const cyclicHankelRank = (y, p) => (y.some(v => v) ? rankModP(y.map((_, i) => y.map((_, j) => y[(i + j) % y.length])), p) : 0);

// recurrence y_t = c_1 y_(t-1) + ... + c_r y_(t-r) (mod p)
const satisfies = (y, c, p) => { for (let t = c.length; t < y.length; t++) { let s = 0; for (let i = 0; i < c.length; i++) s += c[i] * y[t - 1 - i]; if (mod(s, p) !== y[t]) return false; } return true; };
function* vectors(r, p) { const v = new Array(r).fill(0); const tot = p ** r; for (let i = 0; i < tot; i++) { let x = i; for (let j = r - 1; j >= 0; j--) { v[j] = x % p; x = Math.floor(x / p); } yield v.slice(); } }
// all minimal-order fits of a prefix, orders 0..maxOrder, coefficient vectors in lexicographic order
function minimalFits(y, maxOrder, p) {
  if (!y.some(v => v)) return { order: 0, fits: [[]] };
  for (let r = 1; r <= maxOrder; r++) { const fits = []; for (const c of vectors(r, p)) if (satisfies(y, c, p)) fits.push(c); if (fits.length) return { order: r, fits }; }
  return { order: null, fits: [] };
}
const extend = (init, c, L, p) => { const y = init.slice(); while (y.length < L) { let s = 0; for (let i = 0; i < c.length; i++) s += c[i] * y[y.length - 1 - i]; y.push(mod(s, p)); } return y; };
// Berlekamp-Massey over a prime field: the linear complexity of y
function berlekampMassey(y, p) {
  const inv = a => { for (let x = 1; x < p; x++) if ((a * x) % p === 1) return x; return 0; };
  let C = [1], B = [1], L = 0, m = 1, b = 1;
  for (let n = 0; n < y.length; n++) {
    let d = y[n]; for (let i = 1; i <= L; i++) d = mod(d + (C[i] || 0) * y[n - i], p);
    if (d === 0) { m++; continue; }
    const T = C.slice(), coef = mod(d * inv(b), p);
    while (C.length < B.length + m) C.push(0);
    for (let i = 0; i < B.length; i++) C[i + m] = mod(C[i + m] - coef * B[i], p);
    if (2 * L <= n) { L = n + 1 - L; B = T; b = d; m = 1; } else m++;
  }
  return L;
}

// reversible laws T_f(a,b) = (b, f(a,b)) over F_3: f(.,b) a permutation for each b; cols[b][a] = f(a,b)
function reversibleLaws(q = 3) {
  const perms = [], gen = (a, rest) => { if (!rest.length) { perms.push(a); return; } rest.forEach((x, i) => gen([...a, x], rest.filter((_, j) => j !== i))); };
  gen([], Array.from({ length: q }, (_, i) => i));
  const laws = []; const rec = (cols) => { if (cols.length === q) { laws.push(cols); return; } perms.forEach(pm => rec([...cols, pm])); };
  rec([]); return laws;
}
function lawOrbit(cols, s) { const o = []; let [a, b] = s; do { o.push([a, b]); [a, b] = [b, cols[b][a]]; } while (a !== s[0] || b !== s[1]); return o; }
function orbitCensus(cols, q = 3) {
  const seen = new Set(), lens = [];
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) { if (seen.has(a * q + b)) continue; const o = lawOrbit(cols, [a, b]); o.forEach(([x, y]) => seen.add(x * q + y)); lens.push(o.length); }
  return lens.sort((x, y) => x - y);
}
// f(a,b) = B(b) + a A(b) over F_3 with A, B of degree <= 2 in b: u = coefficients of a*b^i, v = of b^i
function lawPolynomial(cols) {
  const interp = vals => { for (const c of vectors(3, 3)) if ([0, 1, 2].every(b => mod(c[0] + c[1] * b + c[2] * b * b, 3) === vals[b])) return c; };
  const u = interp([0, 1, 2].map(b => mod(cols[b][1] - cols[b][0], 3))), v = interp([0, 1, 2].map(b => cols[b][0]));
  const terms = [...u, ...v].filter(x => x).length;
  const degree = Math.max(0, ...u.map((x, i) => (x ? i + 1 : 0)), ...v.map((x, i) => (x ? i : 0)));
  return { u, v, terms, degree };
}
// Pareto frontier: minimize each key of `low`, maximize each key of `high`
function pareto(items, low, high) {
  const dom = (x, y) => low.every(k => x[k] <= y[k]) && high.every(k => x[k] >= y[k]) && (low.some(k => x[k] < y[k]) || high.some(k => x[k] > y[k]));
  return items.filter(y => !items.some(x => dom(x, y)));
}
// direct transition queries: cells [a,b]; a set identifies the law within `laws` if their readings differ pairwise
function identifies(laws, cells) { const seen = new Set(); for (const c of laws) { const k = cells.map(([a, b]) => c[b][a]).join(","); if (seen.has(k)) return false; seen.add(k); } return true; }

// 2x2 matrices modulo m: [a,b,c,d] row-major
const mmul = (X, Y, m) => [mod(X[0] * Y[0] + X[1] * Y[2], m), mod(X[0] * Y[1] + X[1] * Y[3], m), mod(X[2] * Y[0] + X[3] * Y[2], m), mod(X[2] * Y[1] + X[3] * Y[3], m)];
const mpow = (X, e, m) => { let R = [1, 0, 0, 1], B = X; while (e) { if (e & 1) R = mmul(R, B, m); B = mmul(B, B, m); e >>= 1; } return R; };
const isI = (X, m) => X[0] === 1 % m && X[1] === 0 && X[2] === 0 && X[3] === 1 % m;
function order(X, m, cap = 10000) { let P = X; for (let t = 1; t <= cap; t++) { if (isI(P, m)) return t; P = mmul(P, X, m); } return null; }
// census of matrices with det in dets, order n and X^(n/2) = -I
function halfTurnCensus(m, n, dets) {
  const out = []; const negI = [mod(-1, m), 0, 0, mod(-1, m)];
  for (let a = 0; a < m; a++) for (let b = 0; b < m; b++) for (let c = 0; c < m; c++) for (let d = 0; d < m; d++) {
    const det = mod(a * d - b * c, m); if (!dets.includes(det)) continue;
    const X = [a, b, c, d]; if (order(X, m, n) !== n) continue;
    const H = mpow(X, n / 2, m); if (H.every((v, i) => v === negI[i])) out.push({ det, trace: mod(a + d, m) });
  }
  return out;
}
// Cayley-Hamilton for det -1: X^k = F_k(t) X + F_(k-1)(t) I with F_0 = 0, F_1 = 1, F_(k+1) = t F_k + F_(k-1)
const fibPoly = (k, t, m) => { let a = 0, b = 1; for (let i = 0; i < k; i++) [a, b] = [b, mod(t * b + a, m)]; return a; };
// traces t (det -1, X not scalar mod p) with X^(n/2) = -I and order exactly n (no proper divisor k of n gives X^k = I);
// the condition depends on the trace alone, by Cayley-Hamilton
function traceClassesCH(m, n) {
  const divs = []; for (let k = 1; k < n; k++) if (n % k === 0) divs.push(k);
  const isIdent = (k, t) => fibPoly(k, t, m) === 0 && fibPoly(k - 1, t, m) === 1 % m;
  const out = [];
  for (let t = 0; t < m; t++) {
    const half = fibPoly(n / 2, t, m) === 0 && fibPoly(n / 2 - 1, t, m) === mod(-1, m);
    if (half && !divs.some(k => isIdent(k, t))) out.push(t);
  }
  return out;
}
// number of matrices mod m with det delta and trace t
function countDetTrace(m, delta, t) { let n = 0; for (let a = 0; a < m; a++) for (let b = 0; b < m; b++) for (let c = 0; c < m; c++) if (mod(a * (t - a) - b * c, m) === mod(delta, m)) n++; return n; }

module.exports = { hankelRank, cyclicHankelRank, satisfies, vectors, minimalFits, extend, berlekampMassey, reversibleLaws, lawOrbit, orbitCensus,
  lawPolynomial, pareto, identifies, mmul, mpow, order, halfTurnCensus, fibPoly, traceClassesCH, countDetTrace, VERSION: "realize 1.0 (CB-400)" };
````

### FILE test_pentome_v03.py
Repository: `records/instrument_library/test_pentome_v03.py` · SHA-256 `691ab0dc7eaa0ba06cc5f887152d4cab199f2f583e3f2ac8d79927e200976f12`
````python
import pentome_candidate as P
import pentome_candidate_v03 as V
import pentome_cyclotomic as C
from fractions import Fraction as F
from itertools import product
from random import Random
# Independent affine embedding: sqrt(5)=2phi-1, second basis vector E.
def embed(p):
    def real(q):return C.add(C.scale(C.ONE,q.a-q.b),C.scale(C.PHI,2*q.b))
    return C.add(real(p[0]),C.mul(real(p[1]),C.E))
checks=0
for n in range(9):
    for i in range(P.counts(n)[n][0]):
        k,t=P.retrieve(n,i,P.counts(n));r=C.retrieve(n,i)
        assert r['kind']==k and r['vertices']==tuple(map(embed,t));checks+=1
for n in (20,50,100):
    N=P.counts(n)[n][0]
    for i in (0,N//2,N-1):
        k,t=P.retrieve(n,i,P.counts(n));assert C.retrieve(n,i)['vertices']==tuple(map(embed,t));checks+=1
print('geometry comparisons',checks)
for k in range(1,101):assert all(x['verified'] for x in C.orders(k)['orders'].values())
print('modular depth checks',100)
# Independent repeated multiplication at small depths.
for k in range(1,5):
    m=3**k
    for a,name in [(C.PHI,'phi'),(C.Z,'rotation'),(C.mul(C.PHI,C.Z,m),'combined')]:
        b=C.ONE;n=0
        while True:
            b=C.mul(b,a,m);n+=1
            if b==C.ONE:break
        assert n==C.orders(k)['orders'][name]['order']
print('direct order checks',12)
# Exhaustive orbit census at depths 1 and 2.
for k,expected in [(1,{1:1,40:2}),(2,{1:1,40:2,120:54})]:
    m=3**k;g=C.mul(C.PHI,C.Z,m);seen=set();hist={}
    for a in product(range(m),repeat=4):
        if a in seen:continue
        b=a;n=0
        while b not in seen:seen.add(b);n+=1;b=C.mul(b,g,m)
        assert b==a;hist[n]=hist.get(n,0)+1
    assert hist==expected,(k,hist)
print('orbit census',2)
reqs=[('population',{'depth':6}),('retrieve',{'depth':3,'index':1}),('locate',{'depth':1,'point':[0,0]}),('infer',{'depth1':['1/2','1/2'],'depth2':['1/4','1/4','1/4','1/8','1/8']}),('inquire',{'codes':['01','10']}),('residual',{'depth':2,'values':[[0,1],[4,-1]]}),('weighted_inquire',{'depth':4,'multi':True,'horizon':11}),('graph',{'vertices':3,'modulus':3,'edges':[[0,1,1],[1,2,1],[0,2,0]],'repair':True}),('cyclotomic_retrieve',{'depth':100,'index':0}),('cyclotomic_orders',{'depth':100})]
for op,p in reqs:
    q={'op':op,'params':p};r=V.execute(q);assert r['execution']=='EXECUTED',r;t=r.pop('trace');assert t['request_sha256']==V.digest(q) and t['response_sha256']==V.digest(r)
assert set(V.execute({'op':'registry'})['result'])=={op for op,p in reqs}
print('interface and trace',11)
for q in [None,{'op':'x'},{'op':'retrieve','params':{}},{'op':'cyclotomic_orders','params':{'depth':0}},{'op':'cyclotomic_retrieve','params':{'depth':0,'index':1}},{'op':'population','params':{'depth':True}},{'op':'population','params':[]},{'op':'inquire','params':{'codes':['0'*100001]}}]:assert V.execute(q)['execution']=='NOT COMPUTED'
print('invalid',8)
````

### FILE test_pentome_assimilation_cb524.py
Repository: `records/instrument_library/test_pentome_assimilation_cb524.py` · SHA-256 `a07f4fc3f25b720911213c574c7601e40511a89d404551d4b8553cc35fededb5`
````python
import unittest
import pentome_assimilation_cb524 as A
class Tests(unittest.TestCase):
    def test_partition(self):
        self.assertEqual(A.execute("observe.historyPartition",{"histories":[[1],[1],[2]]}),{"groups":[[0,1],[2]],"largest_fiber":2})
    def test_minimax(self):
        self.assertEqual(A.execute("inquire.minimaxExperiment",{"predictions":[[0,0,0],[0,1,1]]})["optimal_experiments"],[1,2])
    def test_code(self):
        for e,status in [(0,"INCONSISTENT"),(1,"AMBIGUOUS")]:
            self.assertEqual(A.execute("code.compatibleHistories",{"histories":[[0,0],[1,1]],"observed":[0,1],"errors":e})["status"],status)
    def test_path(self):
        for t,status in [(1,"FOUND"),(2,"UNREACHABLE")]:
            self.assertEqual(A.execute("realize.shortestFinitePath",{"transitions":[[1],[1],[2]],"start":0,"target":t})["status"],status)
    def test_invalid(self):
        with self.assertRaises(ValueError): A.execute("observe.historyPartition",{"histories":[[True]]})
if __name__=="__main__":unittest.main()
````

### FILE test_pentome_trace_cb525.py
Repository: `records/instrument_library/test_pentome_trace_cb525.py` · SHA-256 `d04609566fa4d626fca297ace4f3b79aeca4c42dce0f5e26009175c82be4753a`
````python
import unittest,copy
import pentome_trace_cb525 as T
class TraceTests(unittest.TestCase):
    def test_replay(self):
        cases={"observe.historyPartition":{"histories":[[1],[2]]},"inquire.minimaxExperiment":{"predictions":[[0,0],[0,1]]},"code.compatibleHistories":{"histories":[[0],[1]],"observed":[0],"errors":0},"realize.shortestFinitePath":{"transitions":[[1],[1]],"start":0,"target":1}}
        for op,p in cases.items():
            with self.subTest(op=op):
                r=T.create({"operation":op,"input":p},{"subproblem":"test","assumptions":[],"alternatives":[],"limitations":[]})
                v=T.verify(r,True)
                self.assertEqual((v["integrity"],v["source_match"],v["replay"]),("PASS","MATCH","MATCH"))
                self.assertEqual(v["mathematical_proof"],"NOT ESTABLISHED")
                bad=copy.deepcopy(r);bad["response"]["execution"]="NOT COMPUTED"
                self.assertEqual(T.verify(bad)["integrity"],"FAIL")
    def test_registry(self):
        r=T.U.execute({"operation":"registry","input":{}})
        self.assertTrue(set(T.U.A.REGISTRY)<=set(r["result"]))
````

### FILE test_pentome_runtime_cb619.py
Repository: `records/instrument_library/test_pentome_runtime_cb619.py` · SHA-256 `359e6cb44567aacc29dc5d482a2c1091f6efe74e9dccdb3d81e386906a169305`
````python
"""CB619 ChatGPT. Run from repository root: python records/instruments/preservation/test_pentome_runtime_cb619.py
Candidate integration tests, not yet executed by author. Reuses CB524/525.
"""
import pathlib,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/"instrument_library"))
# parents[2] is records
import pentome_unified_cb524 as U
class Runtime(unittest.TestCase):
    def test_registry(self):
        r=U.execute({"operation":"registry","input":{}})
        self.assertEqual(r["execution"],"EXECUTED")
        self.assertEqual(len(r["result"]),19)
    def test_native(self):
        for op,p in [("pentome.population",{"depth":8}),("pentome.graph",{"vertices":3,"modulus":9,"edges":[[0,1,2],[1,2,3],[2,0,3]]})]:
            q={"operation":op,"input":p};r=U.execute(q)
            self.assertEqual(r["execution"],"EXECUTED")
            self.assertEqual(r["receipt"]["request_sha256"],U.digest(q))
            self.assertEqual(r["receipt"]["response_sha256"],U.digest({k:v for k,v in r.items() if k!="receipt"}))
            if op.endswith("graph"):self.assertFalse(r["native_response"]["result"]["consistent"])
    def test_invalid(self):
        for q in [None,{},{"operation":"unknown","input":{}},{"operation":"registry","input":{"x":1}},{"operation":"pentome.population","input":{"depth":-1}},{"operation":"realize.recurrence","input":{"p":9}},{"operation":"observe.historyPartition","input":{"histories":[[True]]}}]:
            self.assertEqual(U.execute(q)["execution"],"NOT COMPUTED")
    def test_composition(self):
        histories=[[a,b] for a in range(9) for b in range(9)]
        p=U.execute({"operation":"inquire.minimaxExperiment","input":{"predictions":histories}})
        self.assertEqual(p["native_response"]["scores"],[9,9])
        h=U.execute({"operation":"observe.historyPartition","input":{"histories":histories}})
        self.assertEqual(h["native_response"]["largest_fiber"],1)
        c=U.execute({"operation":"code.compatibleHistories","input":{"histories":histories,"observed":[2,5],"errors":0}})
        self.assertEqual(c["native_response"]["compatible"],[23])
if __name__=="__main__":unittest.main()
````

### FILE pentome_guard_cb643.py
Repository: `records/instrument_library/pentome_guard_cb643.py` · SHA-256 `53ba5d1e396b9e3cd4d9921c7ac70921ea09d98c95289d6bb3409d97a800a230`
````python
"""CB-643 — Claude. Hardened successor entry point for the PenTOME testing runtime (CB-619 contract gaps).

Wraps pentome_unified_cb524.execute without editing it. Before dispatch it enforces:
  * strict JSON on the text boundary: duplicate object keys, NaN/Infinity and non-object requests are refused;
  * a per-operation allowlist of input fields (required plus documented optional fields); unknown fields are refused;
  * type checks for documented flags: pentome.graph "repair" and pentome.weighted_inquire "multi" must be booleans.
Every refusal returns {"execution": "NOT COMPUTED", "error": ...} with the guard version. Accepted requests are passed
unchanged, so results and receipts are those of the original dispatcher.

  python3 pentome_guard_cb643.py < request.json
  python3 pentome_guard_cb643.py --selftest
"""
import json, sys
import pentome_unified_cb524 as U

VERSION = "0.1-guard-cb643"
OPTIONAL = {  # documented optional fields of each operation (pentome_candidate*.py, assimilation and CB-400 dispatchers)
    "pentome.locate": {"radius", "budget"},
    "pentome.inquire": {"transcript", "errors"},
    "pentome.weighted_inquire": {"multi", "transcript"},
    "pentome.graph": {"repair"},
    "observe.channelCensus": {"m", "c", "d", "mask", "set", "residue"},
}
BOOLEAN = {("pentome.graph", "repair"), ("pentome.weighted_inquire", "multi")}


def _no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key in JSON object")
    return dict(pairs)


def _no_constants(name):
    raise ValueError("non-finite number %s not allowed" % name)


def parse(text):
    return json.loads(text, object_pairs_hook=_no_duplicates, parse_constant=_no_constants)


def allowed_fields(op):
    reg = U.execute({"operation": "registry", "input": {}})["result"]
    if op not in reg:
        return None
    req = set(reg[op].get("required") or [])
    return req | OPTIONAL.get(op, set())


def execute(req):
    try:
        if not isinstance(req, dict) or set(req) != {"operation", "input"}:
            raise ValueError("exactly operation and input required")
        op, p = req["operation"], req["input"]
        if not isinstance(op, str) or not isinstance(p, dict):
            raise ValueError("operation string and input object required")
        if op != "registry":
            allowed = allowed_fields(op)
            if allowed is None:
                raise ValueError("unknown operation")
            reg = U.execute({"operation": "registry", "input": {}})["result"][op]
            if reg.get("engine") == "node" and "required" not in reg:
                allowed = None  # shared CB-400 routes validate their own inputs (fail closed); only declared extras are listed
            if allowed is not None:
                extra = sorted(set(p) - allowed)
                if extra:
                    raise ValueError("unknown input field(s): " + ", ".join(extra))
            for o, f in BOOLEAN:
                if op == o and f in p and type(p[f]) is not bool:
                    raise ValueError("%s must be a boolean" % f)
        out = U.execute(req)
        out["guard"] = VERSION
        return out
    except (ValueError, TypeError, KeyError) as e:
        return {"version": U.VERSION, "guard": VERSION, "execution": "NOT COMPUTED", "error": str(e)}


def selftest():
    ok = lambda r: r["execution"] == "EXECUTED"
    bad = lambda r: r["execution"] == "NOT COMPUTED"
    g = {"vertices": 3, "modulus": 9, "edges": [[0, 1, 2]]}
    checks = [
        ("valid graph passes", ok(execute({"operation": "pentome.graph", "input": g}))),
        ("repair true passes", ok(execute({"operation": "pentome.graph", "input": dict(g, repair=True)}))),
        ("repair 'yes' refused (CB-619)", bad(execute({"operation": "pentome.graph", "input": dict(g, repair="yes")}))),
        ("unknown field refused (CB-619)", bad(execute({"operation": "pentome.population", "input": {"depth": 8, "zzz": 1}}))),
        ("valid population passes", ok(execute({"operation": "pentome.population", "input": {"depth": 8}}))),
        ("multi must be boolean", bad(execute({"operation": "pentome.weighted_inquire", "input": {"depth": 2, "horizon": 3, "multi": 1}}))),
        ("assimilation route passes", ok(execute({"operation": "code.compatibleHistories", "input": {"histories": [[0, 1], [1, 1]], "observed": [0, 1], "errors": 0}}))),
        ("assimilation unknown field refused", bad(execute({"operation": "code.compatibleHistories", "input": {"histories": [[0, 1]], "observed": [0, 1], "errors": 0, "x": 1}}))),
        ("unknown operation refused", bad(execute({"operation": "nope", "input": {}}))),
        ("registry passes", ok(execute({"operation": "registry", "input": {}}))),
        ("same result as original", execute({"operation": "pentome.population", "input": {"depth": 5}})["native_response"]
         == U.execute({"operation": "pentome.population", "input": {"depth": 5}})["native_response"]),
    ]
    for text, want in (('{"operation":"registry","input":{},"input":{}}', "duplicate"), ('{"operation":"x","input":{"a":NaN}}', "non-finite")):
        try:
            parse(text); checks.append(("refuse " + want, False))
        except ValueError as e:
            checks.append(("refuse " + want, want in str(e)))
    failed = [n for n, v in checks if not v]
    print("PENTOME GUARD SELFTEST: %s (%d checks)" % ("PASS" if not failed else "FAIL " + ", ".join(failed), len(checks)))
    return not failed


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    try:
        print(json.dumps(execute(parse(sys.stdin.read()))))
    except ValueError as e:
        print(json.dumps({"guard": VERSION, "execution": "NOT COMPUTED", "error": str(e)}))
````
