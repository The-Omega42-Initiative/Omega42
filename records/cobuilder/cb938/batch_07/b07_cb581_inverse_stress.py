"""CB581 independent check: x_{t+2}=u x_t + d x_{t+1} mod 27, hypotheses (a,b,u,d), u unit."""
q=27
obs=[2,None,4,24,26,16,None,20,5,17,19,11,20,None,13,20,7,16,25,None,23,7,1,8,11,7,22,None,8,16,7,26,14,7,None,11]  # data as deposited in the record's instrument
def seq(a,b,u,d,n):
    x=[a,b]
    while len(x)<n: x.append((u*x[-2]+d*x[-1])%q)
    return x
tr=seq(2,5,7,4,80); ev=tr[0:71:2]
print("readings",len(ev),"erased idx",[i for i,o in enumerate(obs) if o is None],"corrupt idx",[i for i,o in enumerate(obs) if o is not None and o!=ev[i]],
      "increments",[(obs[i]-ev[i])%q for i,o in enumerate(obs) if o is not None and o!=ev[i]],"expected i%26+1",[i%26+1 for i in (3,9,16,23,31)])
units=[u for u in range(q) if u%3]
O=[(i,o) for i,o in enumerate(obs) if o is not None]
hits=[];H=0;tup=set()
for u in units:
  for d in range(q):
    p=(2*u+d*d)%q; v=(-u*u)%q
    for a in range(q):
      for b in range(q):
        H+=1; tup.add((p,v,a,(u*a+d*b)%q))
        # even subsequence w_i = x_{2i}: w0=a, w1=ua+db, w_{i+2}=p w_{i+1}+v w_i
        w0,w1=a,(u*a+d*b)%q; dist=0; i=0
        ws=[w0,w1]
        for k in range(34): ws.append((p*ws[-1]+v*ws[-2])%q)
        dist=sum(1 for i,o in O if ws[i]!=o)
        if dist<=5: hits.append(((a,b,u,d),dist))
print("hypotheses",H,"distinct quotient tuples",len(tup),"reduction %.4f%%"%(100*(H-len(tup))/H))
print("candidates within 5",hits)
odd=[t for t in range(1,72,2)]; print("odd phases 1..71",len(odd),"distinguishing (x_t nonzero)",sum(1 for t in odd if tr[t]%q))
print("phase1 reading",tr[1],"held-out 72..79",tr[72:80])
tw=seq(2,22,7,23,80); print("twin even phases equal",tw[0:72:2]==tr[0:72:2],"twin odd = -truth",all((tw[t]+tr[t])%q==0 for t in odd))
