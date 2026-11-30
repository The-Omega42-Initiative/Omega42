import sympy as S
q,r,p,k,s,t,b=S.symbols('q r p k s t beta',real=True)
def pb(f,g):
 return S.expand(sum(S.diff(f,x)*S.diff(g,y)-S.diff(f,y)*S.diff(g,x) for x,y in [(q,p),(r,k)]))
V=b*(q-r)**2/2
K=(p*p+k*k)/2
Hs=V
Ht=K.subs({p:p+s*b*(q-r),k:k-s*b*(q-r)},simultaneous=True)
assert S.expand(-S.diff(Ht,s)+pb(Hs,Ht))==0
assert S.expand(Ht.subs(s,0)-K)==0
assert pb(V,K).subs({q:1,r:0,p:1,k:0,b:1})==1
print('PASS: exact flatness, initial kinetic generator, noncommuting seed generators')
print('Ht =',S.factor(Ht))
