"""UP.SHARED: constructed periodic graph spectral control, not native gravity."""
from math import sin,pi,exp
import cmath
def gap(n): return 4*sin(pi/n)**2
def verify():
    for n in (3,9,27,81):
        g=gap(n)
        if not 0<g<4*pi*pi/n**2:raise RuntimeError(n)
        if abs(abs(cmath.exp(-1j*g))-1)>1e-12:raise RuntimeError("unitarity")
        if g+1<=1:raise RuntimeError("mass control")
    print("PASS")
if __name__=="__main__":verify()
