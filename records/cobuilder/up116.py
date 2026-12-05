import sympy as s
x,y,p,q=s.symbols('x y p q',real=True)
J=x*p-y*q; r=x*y; t=p*q; h=(x*p+y*q)/2
def pb(a,b): return s.expand(s.diff(a,x)*s.diff(b,p)-s.diff(a,p)*s.diff(b,x)+s.diff(a,y)*s.diff(b,q)-s.diff(a,q)*s.diff(b,y))
assert all(pb(J,a)==0 for a in [r,t,h])
assert s.expand(r*t-h*h+J*J/4)==0
assert pb(r,t)==2*h and pb(r,h)==r and pb(h,t)==t
# Smooth invariant energy, bounded below, on invariant cone.
H=(r*r+t*t)/2
assert pb(J,H)==0
assert s.expand(pb(r,H)-2*h*t)==0 and s.expand(pb(t,H)+2*h*r)==0
assert s.expand(pb(h,H)-t*t+r*r)==0
print('PASS: invariant cone identity, Poisson algebra, smooth energy and evolution')
