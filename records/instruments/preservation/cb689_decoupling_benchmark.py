"""CB689 real quadratic benchmark."""
from math import sin,sqrt
for k in (.025,.05,.1,.2,.4):
 s=4*sin(k/2)**2
 lo=s+(1-sqrt(1+4*s*s))/2
 hi=s+(1+sqrt(1+4*s*s))/2
 assert lo>0 and hi>1
 assert abs(lo*hi-s)<1e-12
 ratio=s/(1+s-lo)
 assert abs((s-lo)/s-ratio)<1e-10
 print(k,lo,(s-lo)/s,ratio)
