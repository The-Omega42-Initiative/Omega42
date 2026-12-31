# Independent: antipodal matrix element of Hermitian logs of the n-cycle shift.
import cmath, math, itertools
def coef(n,h):  # H_{x,y} with x-y=n/2: (1/n) sum h_j (-1)^j
    return sum(h[j]*(-1)**j for j in range(n))/n
for n in (8,24):
    # principal log: h_j = 2*pi*j/n mapped into (-pi,pi]
    h=[]
    for j in range(n):
        t=2*math.pi*j/n
        if t>math.pi: t-=2*math.pi
        h.append(t)
    # check exp(-i h_j) equals eigenvalue omega^{-j} of the shift U|x>=|x+1>
    w=cmath.exp(2j*math.pi/n)
    err=max(abs(cmath.exp(-1j*h[j])-w**(-j)) for j in range(n))
    # check shift reconstruction: U = sum e^{-ih_j}|f_j><f_j|, entries (1/n) sum e^{-ih_j} w^{j(x-y)}
    U=[[sum(cmath.exp(-1j*h[j])*w**(j*(x-y)) for j in range(n))/n for y in range(n)] for x in range(n)]
    shift_err=max(abs(U[x][y]-(1 if x==(y+1)%n else 0)) for x in range(n) for y in range(n))
    c=coef(n,h)
    rng=(max(h)-min(h))/(2*math.pi/n)
    print("n",n,"eig err",err,"shift err",shift_err,"antipodal coef",c,"pi/n",math.pi/n,"range in units 2pi/n",round(rng,9))
# all branch choices k_j in {-1,0,1} for n=8: min |coef| and coef values (pi/n)(2m-1)
n=8; base=[2*math.pi*j/n for j in range(n)]; vals=set(); mn=9
for ks in itertools.product((-1,0,1),repeat=n):
    c=coef(n,[base[j]+2*math.pi*ks[j] for j in range(n)])
    q=c/(math.pi/n); assert abs((q+1)/2-round((q+1)/2))<1e-9
    vals.add(round(q)); mn=min(mn,abs(c))
print("n8 branch choices 3^8: coef/(pi/n) odd integers", sorted(vals)[:5],"...", "min |coef|",mn,"pi/8",math.pi/8)
