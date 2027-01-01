"""Independent check of the full boundary. Python 3, NumPy, SciPy."""
import numpy as np
from scipy.optimize import linprog
from itertools import product
d=list(product([0,1],repeat=4))
m=np.array([[int(t[i]==a and t[j+2]==b) for t in d] for i,j,a,b in d])
bases=[np.eye(2),np.array([[1,1],[1,-1]])/np.sqrt(2)]
b=np.array([np.kron(bases[i][a],bases[j][c]) for i,j,a,c in d])
v=np.array([1,0,1,1])
count=0
for r,s in product(np.linspace(0,1,11),repeat=2):
 rho=np.outer(v,v)*np.kron([[1,r],[r,1]],[[1,s],[s,1]])/3
 events=np.diag(b@rho@b.T)
 # Maximize the surviving fraction of the dephased state among joint tables.
 eq=np.column_stack((m,.25-events))
 sol=linprog([0]*16+[-1],A_eq=eq,b_eq=np.full(16,.25),bounds=(0,1),method='highs')
 bound=min(1,6/(1+2*r+2*s+2*r*s))
 assert sol.success and abs(-sol.fun-bound)<1e-9
 count+=1
print(count,'joint-distribution optima agree with the analytic boundary')
