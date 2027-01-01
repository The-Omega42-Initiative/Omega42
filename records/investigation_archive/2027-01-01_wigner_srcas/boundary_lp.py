"""Is p*(V) the full boundary for a joint account? Linear feasibility over 16 joint assignments (NumPy, SciPy)."""
import numpy as np, itertools
from scipy.optimize import linprog
psi=np.array([1,0,1,1])/3**.5;rho0=np.outer(psi,psi);r2=2**.5
Z=[np.array([1,0.]),np.array([0,1.])];X=[np.array([1,-1])/r2,np.array([1,1])/r2]
B=[(Z,Z,0,2),(Z,X,0,3),(X,Z,1,2),(X,X,1,3)];cols=list(itertools.product((0,1),repeat=4))
def feas(V,p):
    r=rho0.copy()
    for i in range(4):
        for j in range(4): r[i,j]*=(V if i//2!=j//2 else 1)*(V if i%2!=j%2 else 1)
    r=(1-p)*r+p*np.eye(4)/4;A=[];b=[]
    for a,c,i,j in B:
        for x in (0,1):
            for y in (0,1):
                v=np.kron(a[x],c[y]);A.append([g[i]==x and g[j]==y for g in cols]);b.append(v@r@v)
    return linprog(np.zeros(16),A_eq=np.array(A,float),b_eq=b,bounds=(0,None),method='highs').status==0
ps=lambda V:(2*V*V+4*V-5)/(2*V*V+4*V+1)
t=[(V,ps(V)+d,d>0) for V in np.linspace(.8709,1,60) for d in (-1e-3,1e-3) if ps(V)+d>=0]
print("tests",len(t),"disagreements with p*(V)",sum(feas(V,p)!=w for V,p,w in t))
