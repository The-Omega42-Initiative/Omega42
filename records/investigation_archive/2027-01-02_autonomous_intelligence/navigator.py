"""Bounded Fibonacci investigator. Tick j refers to the jth transition's output."""
from itertools import accumulate
from math import prod
from functools import lru_cache
U=(1,2,4,5,7,8)
def mul(x,y):return x*y%9
def prefix(law):return tuple(accumulate(law,mul))
def invert(p):return tuple(b*pow(a,-1,9)%9 for a,b in zip((1,)+p,p))
def native(seed,n):
 a,b=seed
 for j in range(n):
  a,b=b,(a+b)%9
  yield a
def reference(j):
 a,b=2,5
 for phase in range(24):
  val=list(native((a,b),j))[-1]
  if val==1:return (a,b)
  a,b=b,(a+b)%9
 raise ValueError('reference unavailable')
@lru_cache(None)
def ref(j):return reference(j)
def pool(seed,readings):
 return [tuple(p for p in U if mul(x,p)==y) for x,y in zip(native(seed,len(readings)),readings)]
def restricted(n):
 return tuple(prefix(tuple(u if i<c else -u%9 for i in range(n))) for c in [n]+list(range(2,n,2)) for u in U)
@lru_cache(None)
def split(S):
 if len(S)==1:return 0,None
 choices=[]
 for i,col in enumerate(zip(*S)):
  if len(set(col))<2:continue
  cost=1+max(split(tuple(p for p in S if p[i]==v))[0] for v in sorted(set(col)))
  choices.append((cost,i))
 return min(choices)
def investigate(seed,readings,ask=None,budget=9,scope='units',faults=0):
 if len(seed)!=2 or not readings or scope not in ('switch','units') or not all(type(x)==int and 0<=x<=8 for x in [*seed,*readings]) or type(budget)!=int or budget<0 or faults not in (0,1):raise ValueError('invalid input')
 cells=pool(seed,readings);n=len(cells)
 log=dict(scope=scope,seed=seed,passive=readings,queries=[],faults=faults)
 def end(status,**extras):return dict(log,status=status,**extras)
 if not all(cells):return end('inconsistent',tick=cells.index(())+1)
 S=tuple(p for p in restricted(n) if all(x in c for x,c in zip(p,cells)))
 def update():
  layer=('constant' if any(len(set(invert(p)))==1 for p in S) else 'switch' if S else 'other')
  if log.get('layers',[])[-1:]!=[layer]:log.setdefault('layers',[]).append(layer)
 update()
 log.update(switch_fits=len(S),unit_fits=prod(map(len,cells)))
 if scope=='switch' and not S:return end('outside switch family')
 while True:
  if scope=='switch':
   if len(S)==1:return end('identified',law=invert(S[0]))
   _,i=split(S);pair=S[:2]
  else:
   if all(len(c)==1 for c in cells):return end('identified',law=invert(tuple(c[0] for c in cells)))
   i=next(i for i,c in enumerate(cells) if len(c)>1)
   p=tuple(c[0] for c in cells);pair=(p,p[:i]+(cells[i][1],)+p[i+1:])
  rivals=list(map(invert,pair))
  if ask is None:return end('passive ambiguity',rivals=rivals)
  t=i+1;seed2=ref(t);answers=[]
  while True:
   if len(log['queries'])>=budget:return end('budget exhausted',next_tick=t)
   y=ask(seed2,t)
   if type(y)!=int or not 0<=y<9:raise ValueError('bad response')
   log['queries'].append([t,seed2,y]);answers.append(y)
   if not faults:break
   if len(answers)==2:
    if answers[0]==answers[1]:break
    faults=0
  if len(answers)==3:
   if answers[2] not in answers[:2]:return end('inconsistent',tick=t)
  if y not in cells[i]:return end('inconsistent',tick=t)
  cells[i]=(y,)
  S=tuple(p for p in S if p[i]==y)
  update()
  if scope=='switch' and not S:return end('outside switch family')
