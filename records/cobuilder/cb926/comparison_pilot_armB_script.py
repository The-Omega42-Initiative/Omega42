import sys, itertools, math
sys.path.insert(0, sys.argv[1])
from omegacompletion import Frame
from omegacompletion_ext import plan, design_distance
from omegageometria import symmetry
import numpy as np
M=9
def seq(p,q,x0,x1,n=12):
    x=[x0,x1]
    while len(x)<n: x.append((p*x[-1]+q*x[-2])%M)
    return x
H=[(p,q,a,b) for p in range(M) for q in range(M) for a in range(M) for b in range(M)]
for t,obs,miss in [(1,{0:2,1:7,2:0,4:4,5:2,7:5,8:8,9:7},[3,6]),(2,{0:5,1:8,2:0,3:5,4:1,7:4,8:2,9:2},[5,6])]:
    F=Frame('rec',H,lambda h,i:seq(*h)[i],lambda h:tuple(seq(*h)[k] for k in miss+[11]))
    fib=F.fibre(list(obs.items()))
    print('Task',t,F.profile(list(obs.items())),{F.predict(h) for h in fib},{h[:2] for h in fib})
for t,obs in [(3,{0:5,1:6,2:5}),(4,{0:6,1:5,2:8})]:
    F=Frame('rec',H,lambda h,i:seq(*h)[i],lambda h:seq(*h)[7])
    fib=F.fibre(list(obs.items()))
    print('Task',t,F.profile(list(obs.items())),sorted({F.predict(h) for h in fib}))
for t,obs in [(5,{(0,1):3,(1,0):0,(1,1):3,(1,2):6,(2,1):3,(2,2):6}),(6,{(0,1):1,(1,0):2,(1,1):0,(1,2):7,(2,1):2,(2,2):6})]:
    sols=[]
    for p,q,r in itertools.product(range(9),repeat=3):
        bad=[k for k,v in obs.items() if (p*k[1]+q*k[0]+r*k[0]*k[1])%9!=v]
        if len(bad)<=1: sols.append(((p,q,r),bad))
    print('Task',t,sols)
basis=[lambda x:x[1],lambda x:x[0],lambda x:x[0]*x[1]]
pts=[(a,b) for a in range(3) for b in range(3) if (a,b)!=(0,0)]
pl=plan(basis,pts,3,errors=1); print('Task 7',pl['minimum_observations'],len(pl['optimal_designs']),pl['optimal_designs'])
print('Task 7 dist full',design_distance(basis,pts,3))
b4=basis+[lambda x:x[0]**2]
d=design_distance(b4,pts,3); print('Task 8',d,(d-1)//2)
for t,P in [(9,[(0.696,-0.68),(-0.32,0.969),(0.57,0.846),(-0.875,-0.51),(-0.116,-0.978),(0.962,0.082),(-0.912,0.374)]),
 (10,[(-1.017,-0.151),(0.696,0.686),(0.886,-0.458),(-0.44,0.875),(-0.157,-0.988),(0.181,0.977),(0.486,-0.893),(-0.902,0.446),(-0.71,-0.714),(0.979,0.13)])]:
    A=np.array(P); c=A-A.mean(0); ang=sorted(np.degrees(np.arctan2(c[:,1],c[:,0]))%360)
    print('Task',t,symmetry(P),'radii',np.round(np.linalg.norm(c,axis=1),3),'gaps',np.round(np.diff(ang+[ang[0]+360]),1))
