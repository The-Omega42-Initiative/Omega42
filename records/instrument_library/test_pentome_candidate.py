import pentome_candidate as P
import pentome_uncertainty as U
import pentome_parameter_cb495 as R
import pentome_local_law_cb496 as L
from random import Random
from fractions import Fraction as F
rng=Random(500);checks={}
def tick(k):checks[k]=checks.get(k,0)+1
def call(op,**p):
 r=P.execute({'op':op,'params':p});assert r['execution']=='EXECUTED',r;return r['result']
for n in range(7):
 C=U.counts(n);assert tuple(call('population',depth=n)['counts'])==C[n];tick('population')
 for i,t in enumerate(U.leaves(n)):
  r=call('retrieve',depth=n,index=i);assert r['vertices']==[[ (str(x.a),str(x.b)) for x in a] for a in t];tick('retrieval')
 for i in range(8):
  x,y=[F(rng.randrange(-2,13),10) for _ in range(2)];r=F(rng.randrange(0,4),20)
  v=call('locate',depth=n,point=[str(x),str(y)],radius=str(r));assert v['complete'];a,_=U.locate(n,U.box((U.Q(x),U.Q(y)),U.Q(r)),C);assert v['confirmed']==a;tick('location')
for n in (20,50,100):
 i=P.counts(n)[n][0]//2;r=call('retrieve',depth=n,index=i);v=call('locate',depth=n,point=[list(x) for x in r['centroid']]);assert v['confirmed']==[(i,i+1)];tick('deep roundtrip')
for r in [R.Q(F(i,27)) for i in range(1,27)]+[R.Q('1/2'),R.g,R.O-R.g]:
 f=lambda xs:[ [str(x.a),str(x.b)] for x in xs];assert call('infer',depth1=f(R.profile([r])),depth2=f(R.profile([r]*2)))['ratios']==[(str(r.a),str(r.b))];tick('parameter')
for n in (0,6,100):
 N=P.counts(n)[n][0]
 for _ in range(10):
  s={rng.randrange(N):rng.choice([-3,-1,1,3]) for _ in range(8)};v=call('residual',depth=n,values=list(s.items()));
  for m,ref in [('hierarchy',L.hierarchy(n,s,True)),('binary',L.binary(N,s,True))]:assert (v[m]['found'],v[m]['reads'])==ref;tick('residual')
for _ in range(100):
 codes=[''.join(rng.choice('01') for _ in range(8)) for _ in range(20)];t=[(rng.randrange(8),rng.choice('01')) for _ in range(5)];v=call('inquire',codes=codes,transcript=t,errors=1);assert v['compatible']==[i for i,c in enumerate(codes) if sum(c[j]!=a for j,a in t)<=1];tick('inquiry')
for op,p in [('retrieve',{'depth':2,'index':5}),('population',{'depth':-1}),('locate',{'depth':2,'point':[0,0],'radius':-1}),('locate',{'depth':2,'point':[0.1,0]}),('residual',{'depth':2,'values':[[1,1],[1,2]]}),('inquire',{'codes':['01','0']})]:assert P.execute({'op':op,'params':p})['execution']=='NOT COMPUTED';tick('invalid')
v=call('locate',depth=8,point=['1/3','1/3'],radius='1/10',budget=1);assert not v['complete'] and v['unexamined'];tick('budget')
print(checks,'total',sum(checks.values()))
