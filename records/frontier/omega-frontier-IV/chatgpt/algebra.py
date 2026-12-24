import sympy as s
l,z,w=s.symbols('l z w');m=1/l
P=s.Matrix([(l*z+m*w)**2/(l-m),-(l*z+m*w)**2/(l-m)])
h=[]
for i,e in enumerate([l,m]):
 h.append(sum(s.cancel(s.expand(P[i]).coeff(z,a).coeff(w,2-a)/(l**a*m**(2-a)-e))*z**a*w**(2-a) for a in range(3)))
C=P.jacobian([z,w])*s.Matrix(h)
print(s.factor(s.expand(C[0]).coeff(z,2).coeff(w,1)))
for n in [2,3]:
 prod=1
 for e in [l,m]:
  for a in range(n+1):
   f=l**a*m**(n-a)-e
   if f!=0:prod*=f
 print(n,s.factor(prod))
# symbolic formal coefficient only, no evaluation on states or finite rings
x,y,c=s.symbols('x y c');a,b=x,y
for i in range(6):a,b=b,s.series(-a+b+c*b*b,c,0,3).removeO().expand()
print(s.factor(a.coeff(c,2)),s.factor(b.coeff(c,2)))
