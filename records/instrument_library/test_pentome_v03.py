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
