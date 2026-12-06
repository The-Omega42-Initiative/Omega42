import sympy as S
s,t,G,K=S.symbols('s t G K', real=True)
H=-G*(1+s*s)/4-K*S.sqrt(1-s*s)*S.cos(t)
for phase in [0,S.pi]:
 B=S.hessian(H,(s,t)).subs({s:0,t:phase}); J=S.Matrix([[0,-2],[2,0]]); M=J*B
 print('phase',phase,'Hessian',B,'growth squared',S.simplify((M*M)[0,0]))
 assert S.simplify(M.trace())==0
assert S.hessian(H,(s,t)).subs({s:0,t:S.pi})==S.diag(-G/2-K,-K)
assert S.simplify((H.subs({s:0,t:S.pi})-H)-(G*s*s/4+K*(1+S.sqrt(1-s*s)*S.cos(t))))==0
print('PASS')
