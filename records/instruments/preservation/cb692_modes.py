import numpy as np
# Independent momentum quadrature, symmetry-reduced grid; q along axis 3.
def coeff(n,m,xi,ends):
 x=2*np.pi*(np.arange(n)+.5)/n-np.pi
 u=list(np.meshgrid(x[n//2:],x[n//2:],x[n//2:],x,indexing='ij',sparse=True))
 d=[4*np.sin(a/2)**2 for a in u]; G=1/(sum(d)+m); F=G.mean(); L=np.array([(a*G).mean() for a in d])
 es=[np.array([[0,1,0,0],[1,0,0,0],[0,0,0,0],[0,0,0,0]]),np.diag([1,-1,0,0]),np.diag([1,1,1,0]),np.array([[0,0,0,1],[0,0,0,0],[0,0,0,0],[1,0,0,0]]),np.diag([0,0,0,1])]; E=np.array([1,1,-3,1,1]); vals=[]
 for q in [0,.25*np.sqrt(m),.5*np.sqrt(m)]:
  a=u.copy();b=u.copy();a[3]=a[3]-q/2;b[3]=b[3]+q/2; GG=1/((sum(4*np.sin(v/2)**2 for v in a)+m)*(sum(4*np.sin(v/2)**2 for v in b)+m)); w=np.array([1,1,1,np.cos(q/2) if ends else 1]); Q=4*np.sin(q/2)**2; row=[]
  for i,e in enumerate(es):
   t=np.trace(e); s=t*t/8-np.sum(e*e)/4; g=t/2*np.eye(4)-e; g2=s*np.eye(4)-t/2*e+e@e; v=t*m/2+xi*Q*(t-e[3,3])
   for j in range(4):
    if g[j,j]:v=v+g[j,j]*w[j]*4*np.sin(a[j]/2)*np.sin(b[j]/2)
    for k in range(j):
     if g[j,k]:v=v+g[j,k]*(np.sin(a[j])*np.sin(b[k])+np.sin(a[k])*np.sin(b[j]))
   row.append(-(v*v*GG).mean()/8+(np.dot(np.diag(g2),L*w*w)+s*m*F)/4-xi*F*Q*(E[i] if i<3 else 0)/8)
  vals.append(np.array(row))
 h=.25*np.sqrt(m);return vals[0],4*(4*(vals[1]-vals[0])-(vals[2]-vals[0])/4)/(3*h*h*E)
if __name__=='__main__':
 for ends in [False,True]:
  for xi in [0,.25]:print('modes',ends,xi,coeff(32,.25,xi,ends),flush=True)
 for ends,xi in [(False,0),(True,0),(False,.25)]:
  for m,n in [(.1,52),(.05,72),(.025,96)]:
   h=m/4; a,b,c=[coeff(n,v,xi,ends)[1] for v in [m-h,m,m+h]]; f=lambda x:x*np.log(x)/(32*np.pi**2); print('light',ends,xi,m,(a-2*b+c)/(f(m-h)-2*f(m)+f(m+h)),flush=True)
