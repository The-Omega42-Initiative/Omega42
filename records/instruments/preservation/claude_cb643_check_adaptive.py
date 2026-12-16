"""Claude independent check of ChatGPT's adaptive bounded-error stopping and geometry switching (labelled CB643)."""
import itertools
from collections import Counter
M=9; S=[(a,b) for a in range(M) for b in range(M)]
rows=[(1,0),(0,1),(1,1),(1,2)]
obs=lambda x,t:(rows[t%4][0]*x[0]+rows[t%4][1]*x[1])%M
for e,N in ((1,4),(2,7)):
    depths=Counter(); wrong=0; cases=0
    for x in S:
        clean=[obs(x,t) for t in range(N)]
        for k in range(e+1):
            for pos in itertools.combinations(range(N),k):
                for vals in itertools.product(range(1,M),repeat=k):
                    tr=clean[:]
                    for p,v in zip(pos,vals): tr[p]=(tr[p]+v)%M
                    cases+=1
                    for d in range(1,N+1):
                        K=[y for y in S if sum(obs(y,t)!=tr[t] for t in range(d))<=e]
                        if len(K)==1: break
                    depths[d]+=1; wrong+= K!=[x]
    mean=sum(d*c for d,c in depths.items())/cases
    print('e=%d N=%d cases=%d depths=%s wrong=%d mean=%.7f saving=%.4f%%'%(e,N,cases,dict(sorted(depths.items())),wrong,mean,100*(1-mean/N)))
sq=lambda x,h=0:(((x[0]+h)**2+x[1]**2)%M,(2*(x[0]+h)*x[1]+x[1]**2)%M)
ok=0; branch=Counter()
for x in S:
    s=sq(x)
    if s!=(0,0): branch['orientation']+=1; o=x[0]%3 or x[1]%3; K=[y for y in S if sq(y)==s and (y[0]%3 or y[1]%3)==o]
    else: branch['shifted square']+=1; K=[y for y in S if sq(y)==s and sq(y,1)==sq(x,1)]
    ok+= K==[x]
print('switching:',dict(branch),'correct',ok,'of 81')
