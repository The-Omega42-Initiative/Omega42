# Pure algebra on listed cases: order n of A mod p, m = v(A^n - I), and valuations of key factors
import json,sys; sys.path.insert(0,'/home/claude/arms/ordinary')
from mval import mval
from explore import vp
cases=json.load(open('/home/claude/arms/ordinary/cases.json'))
for cs in cases:
    p,b,j,K=cs['p'],cs['beta'],cs['j'],cs['K']
    n,m=mval(b,p,12)
    f={'b':vp(b,p),'b-1':vp(b-1,p),'b+1':vp(b+1,p),'b-2':vp(b-2,p),'b+2':vp(b+2,p),'2b+1':vp(2*b+1,p),'b2-2':vp(b*b-2,p),'b2-3':vp(b*b-3,p)}
    print(cs['id'],p,b,j,K,"n=%d m=%s"%(n,m),{k:v for k,v in f.items() if v>0})
