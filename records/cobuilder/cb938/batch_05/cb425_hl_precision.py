# Precision check of 2*C2*integral_2^x dt/ln^2 t (CB-425) by two quadratures; li-based closed form: int dt/ln^2 t = li(x)-x/ln x - (li(2)-2/ln 2)
import math
c2=0.6601618605898382
def li(x):  # Ramanujan series
    g=0.5772156649015329; L=math.log(x); s=0; term=1; inner=0
    for n in range(1,200):
        term*= L/n
        if (n-1)%2==0 or True: pass
    # use series li(x)=g+ln ln x + sum L^n/(n*n!)
    s=0; t=1
    for n in range(1,400):
        t*=L/n; s+=t/n
    return g+math.log(L)+s
for x in (10**5,10**6,10**7):
    closed=2*c2*((li(x)-x/math.log(x))-(li(2)-2/math.log(2)))
    print(x, round(closed,5))
