"""CB681 exact modular recoil."""
from itertools import product
for m in (3,9,27):
 for x,y,p,q in product(range(m),repeat=4):
  f=(x-y)%m; P=(p-f)%m; Q=(q+f)%m
  X=(x+P)%m; Y=(y+Q)%m
  xx=(X-P)%m; yy=(Y-Q)%m
  assert (xx,yy,(P+xx-yy)%m,(Q-xx+yy)%m)==(x,y,p,q)
  assert (P+Q-p-q)%m==0
 print(m,m**4)
assert 3*6%9==0 and 3%9!=0
