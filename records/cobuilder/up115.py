import sympy as s
x,y,px,py,u,v,pu,pv,g=s.symbols('x y px py u v pu pv g', real=True)
q=[x,y,u,v]; p=[px,py,pu,pv]
def pb(a,b): return s.simplify(sum(s.diff(a,i)*s.diff(b,j)-s.diff(a,j)*s.diff(b,i) for i,j in zip(q,p)))
r=x*y; P=py/x; J=x*px-y*py
assert pb(r,P)==1
assert pb(r,J)==pb(P,J)==0
h=(P**2+r**2)/2; k=(pu**2+pv**2+u**2+v**2)/2; U=g*r**2*(u**2+v**2); H=h+k+U
assert pb(J,H)==0
w={x:1,y:1,px:1,py:1,u:1,v:0,pu:-1,pv:0,g:1}
rates=[pb(a,H).subs(w) for a in [h,k,U,H]]
assert J.subs(w)==0 and rates==[-2,2,0,0]
print('PASS canonical reduced pair, gauge invariance, energy transfer',rates)
