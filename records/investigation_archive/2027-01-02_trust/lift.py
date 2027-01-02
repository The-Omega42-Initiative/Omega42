from collections import Counter
def cycle(m,u):
 a,b=1,0
 while True:
    yield a,b
    a,b=u*b%m,u*(a+b)%m
    if (a,b)==(1,0):break
for k in range(1,9):
 m=3**k
 x,y=[list(cycle(m,u)) for u in (1,4)]
 assert len(x)==len(y)==8*m//3
 common=set(x)&set(y)
 assert len(common)==8
 for t in range(len(x)):
    assert (x[t] in common)==(y[t] in common)==(t%(m//3)==0)
 print(m,len(x),len(common))
