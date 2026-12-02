import numpy as np
from osl_individuality import I,J
def field(z,rho,alpha=.1,p=1):
 X=z.reshape(27,3);X=X-X.mean(0);n=np.linalg.norm(X);X=X/n
 d=X[I]-X[J];s=np.sum(d*d,1);a=s**(-p/2);w=27*a/(2*a.sum());W=(1-alpha)*w+alpha/26
 L=np.zeros((27,27));L[I,J]=-W;L[J,I]=-W;L-=np.diag(L.sum(1));psi=np.linalg.solve(L+np.ones((27,27))/27,rho)
 t=(psi[I]-psi[J])**2;mean=np.dot(w,t)/w.sum();v=(-(1-alpha)*p/2*w*(t-mean)/s)[:,None]*d
 g=np.zeros_like(X);np.add.at(g,I,v);np.add.at(g,J,-v);g=(g-X*np.sum(g*X))/n;g-=g.mean(0)
 return -.5*rho@psi,g.ravel(),np.linalg.eigvalsh(L)[1]
