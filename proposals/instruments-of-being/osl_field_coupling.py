import numpy as np
from osl_individuality import evaluate,I,J,P
def field(z,rho,p=1):
 X=z.reshape(27,3);X=X-X.mean(0);n=np.linalg.norm(X);X=X/n
 d=X[I]-X[J];s=np.sum(d*d,1);a=s**(-p/2);w=27*a/(2*a.sum());L=np.zeros((27,27));L[I,J]=-w;L[J,I]=-w;L-=np.diag(L.sum(1));psi=np.linalg.solve(L+np.ones((27,27))/27,rho)
 t=(psi[I]-psi[J])**2;mean=np.dot(w,t)/w.sum();v=(-p/2*w*(t-mean)/s)[:,None]*d
 g=np.zeros_like(X);np.add.at(g,I,v);np.add.at(g,J,-v);g=(g-X*np.sum(g*X))/n;g-=g.mean(0)
 return -.5*rho@psi,g.ravel(),np.linalg.norm(L@psi-rho)
def verify():
 rho=np.zeros(27);rho[0]=1;rho[26]=-1;rng=np.random.default_rng(42);z=rng.normal(size=81);v=rng.normal(size=81);h=1e-6
 e,g,err=field(z,rho);fd=(field(z+h*v,rho)[0]-field(z-h*v,rho)[0])/(2*h)
 if abs(fd-g@v)>1e-7 or err>1e-9 or np.linalg.norm(field(z,rho,0)[1])>1e-12:raise RuntimeError('gradient or control')
 X=np.array(P,float)-1
 for eps in [1e-2,1e-4,1e-6]:
  Y=X.copy();Y[2]=Y[1]+eps*np.array([1.,0,0]);z=Y.ravel();e,g,err=field(z,rho);print(eps,evaluate(z)[0],e,evaluate(z)[0]+.001*e)
 print('PASS')
if __name__=='__main__':verify()
