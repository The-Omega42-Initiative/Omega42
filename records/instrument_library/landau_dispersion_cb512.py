"""CB512 numerical Maxwellian dispersion and Volterra comparison (NumPy/SciPy).
Normalized plasma frequency, thermal velocity and Debye length = 1.
Linearized self-consistent problem, not a nonlinear theorem.
"""
import numpy as np
from scipy.special import wofz
from scipy.optimize import root,least_squares
for k in [.3,.5,.7]:
    def D(w):
        z=w/(np.sqrt(2)*k)
        return 1+(1+z*1j*np.sqrt(np.pi)*wofz(z))/k**2
    sol=root(lambda x:[D(complex(*x)).real,D(complex(*x)).imag],[1.3,-.15])
    w=complex(*sol.x)
    assert sol.success and abs(D(w))<1e-9
    print("ROOT",k,w,abs(D(w)))
for dt in [.02,.01,.005]:
    k=.5;t=np.arange(0,50+dt/2,dt);free=np.exp(-.5*(k*t)**2)
    K=t*free;rho=np.zeros_like(t);rho[0]=1
    for i in range(1,len(t)):
        rho[i]=free[i]-dt*(.5*K[i]*rho[0]+np.dot(K[1:i],rho[i-1:0:-1]))
    mask=(t>=10)&(t<=40);x=t[mask];y=rho[mask]
    def fun(p):
        a,b,w,g=p
        return np.exp(-g*x)*(a*np.cos(w*x)+b*np.sin(w*x))-y
    fit=least_squares(fun,[1,.1,1.41566,.15336],xtol=1e-13,ftol=1e-13,gtol=1e-13)
    print("VOLTERRA",dt,fit.x,np.sqrt(np.mean(fun(fit.x)**2)))
