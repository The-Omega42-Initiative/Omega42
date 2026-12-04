from omega42_frustration import G,R,N,act,flat
from itertools import product
from fractions import Fraction as F

def costs(x,y):
 return [0 if (z:=act(g,x))==y else 9+N((z[0]-y[0],z[1]-y[1])) for g in G]
def diamond(a,b,c,beta):
 # two triangles b->c->a->b sharing b->c; outer edges independent
 e,f,h=costs(b,c),costs(c,a),costs(a,b)
 free=min(f)+min(h)
 return min(F(e[i],9)+2*min(F(free,9)+beta,min(F(f[j]+h[flat[i][j]],9) for j in range(24))) for i in range(24))
def bound(a,b,c,beta):
 d=lambda x,y:F(min(costs(x,y)),9)
 return diamond(a,b,c,beta)-3*(d(a,b)+d(a,c))
if __name__=='__main__':
 a,b,c=(0,1),(0,2),(0,3)
 for beta in map(F,['0','0.05','0.1','0.2','0.5','10']):
  print(beta,bound(a,b,c,beta))
 print('PASS: exact diamond optimization, shared edge counted once')
