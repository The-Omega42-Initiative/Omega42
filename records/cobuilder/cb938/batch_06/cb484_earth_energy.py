"""Independent arithmetic check for CB484 (Earth energy imbalance accounting)."""
import math
from fractions import Fraction as Fr
asr, olr, sol = Fr(9,10), Fr(4,10), Fr(2,100)
r = asr - sol; net = sol + r - olr
area = 4*math.pi*(6371e3)**2
P = float(net)*area
print('reflection', r, 'net', net)
print('power W', P, 'ZJ/yr', P*365.25*86400/1e21)
rmin = (asr-Fr(3,10)) - (sol+Fr(9,100)); rmax = (asr+Fr(3,10)) - (sol-Fr(9,100))
print('reflection interval', float(rmin), float(rmax))
print('partitions of 0.88 in hundredths', sum(1 for c in range(89)))
# observation matrices on x=(s,r,l): net=(1,1,-1); solar=(1,0,0); OLR=(0,0,1)
M=[[1,1,-1],[1,0,0],[0,0,1]]
det=M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])
print('det', det, 'net-only rank 1 nullity 2')
