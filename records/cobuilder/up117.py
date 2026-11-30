import sympy as s
q,r,p,k,b,pi,pj=s.symbols('q r p k beta pi pj', real=True)
def pb(f,g):
 return s.expand(sum(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x) for x,y in [(q,p),(r,k)]))
U=b*(q-r)**2/2
Hi=(p*p+q*q)/2+U/2
Hj=(k*k+r*r)/2+U/2
B=pb(Hi,Hj)
assert s.expand(B+b*(q-r)*(p+k)/2)==0
w={q:1,r:0,p:1,k:0,b:1,pi:-s.Rational(5,4),pj:-s.Rational(1,4)}
assert (pi+Hi).subs(w)==(pj+Hj).subs(w)==0
assert B.subs(w)==-s.Rational(1,2)
# Arbitrary constant allocation of edge energy
f=s.symbols('f'); A=(p*p+q*q)/2+f*U; D=(k*k+r*r)/2+(1-f)*U
assert s.expand(pb(A,D)+b*(q-r)*((1-f)*p+f*k))==0
print('PASS: symmetric split bracket',s.factor(B),'joint-shell witness',B.subs(w),'general split',s.factor(pb(A,D)))
