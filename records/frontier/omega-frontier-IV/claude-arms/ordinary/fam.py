# structured beta families for a prime p (unlisted p or guard-permitted), j, K
import sys
from explore import first_diff, forbidden
p=int(sys.argv[1]); j=int(sys.argv[2]); K=int(sys.argv[3])
M=p**K
fams={}
for base in (-1,1,0,2,-2):
    for m in range(1,K):
        for u in (1,2):
            fams["%+d+%d*p^%d"%(base,u,m)]=(base+u*p**m)%M
    fams["%+d exact"%base]=base%M
for name,b in fams.items():
    if forbidden(p,b,p**j): print(name,"SKIP"); continue
    print("p=%d j=%d K=%d %-14s beta=%d first_diff=%s"%(p,j,K,name,b,first_diff(p,b,j,K)),flush=True)
