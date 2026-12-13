from pentome_uncertainty import Q,F,root,add,sub,scale,center,g
from collections import Counter,defaultdict
from itertools import combinations

def patch(n,r,k=0,t=root):
 if not n: yield t; return
 a,b,c=t
 def L(a,b):return add(a,scale(sub(b,a),r))
 if k==0:
  p=L(a,b); kids=[(0,(c,p,b)),(1,(p,c,a))]
 else:
  q,s=L(b,a),L(b,c); kids=[(1,(s,c,a)),(1,(q,s,b)),(0,(s,q,a))]
 for j,u in kids:yield from patch(n-1,r,j,u)

def run():
 models=[('golden',g),('half',Q(F(1,2))),('two_thirds',Q(F(2,3)))]
 states=[]
 for name,r in models:
  for i,t in enumerate(patch(4,r)):
   x,y=center(t); states.append((name,i,(x,y,x+y,x-y)))
 bank=[(a,Q(F(k,32))) for a in range(4) for k in range(-31 if a==3 else 1,32)]
 codes=[]
 for name,i,v in states:
  codes.append(sum(1<<j for j,(a,t) in enumerate(bank) if (v[a]-t).sign()>0))
 m=len(bank); masks=[0]+[1<<j for j in range(m)]
 table=defaultdict(set)
 for i,c in enumerate(codes):
  for e in masks:table[c^e].add(i)
 hist=Counter(); unique=0; checks=0; false_gold=0; rejected_gold=0; alias_gold=0
 for i,c in enumerate(codes):
  for e in masks:
   z=c^e; S=table[z]; ref={j for j,w in enumerate(codes) if (z^w).bit_count()<=1};assert S==ref and i in S
   names={states[j][0] for j in S};hist[len(names)]+=1;unique+=len(S)==1;checks+=1
   if states[i][0]!='golden':
    rejected_gold+='golden' not in names;alias_gold+='golden' in names
   else:false_gold+='golden' not in names
 cross=Counter((codes[i]^codes[j]).bit_count() for i,j in combinations(range(len(states)),2) if states[i][0]!=states[j][0])
 invalid=sum(1<<j for j in range(0,m,2)); assert not table.get(invalid)
 print('states',len(states),'sensors',m,'checks',checks,'unique_state',unique,'model_hist',dict(hist),'wrong_golden_rejected',rejected_gold,'wrong_golden_retained',alias_gold,'false_golden_rejection',false_gold,'cross_distance_min',min(cross),'cross_distance_0_1_2',[cross[k] for k in range(3)],'outside_control_rejected',True)
 for i,j in combinations(range(len(states)),2):
  if states[i][0]!=states[j][0] and (codes[i]^codes[j]).bit_count()==min(cross):
   print('closest',states[i][:2],states[j][:2], 'distance',min(cross));break

def active(depth=4, multi=True, h=11):
 from functools import cmp_to_key,lru_cache
 models=[('golden',g),('half',Q(F(1,2))),('two_thirds',Q(F(2,3)))] if multi else [('golden',g)]
 S=[]
 for name,r in models:
  for i,t in enumerate(patch(depth,r)):
   x,y=center(t);S.append((name,i,(x,y,x+y,x-y)))
 N=len(S); full=(1<<N)-1;queries=[]
 for a in range(4):
  order=sorted(range(N),key=cmp_to_key(lambda i,j:(S[i][2][a]-S[j][2][a]).sign()))
  mask=0
  for k,i in enumerate(order):
   mask|=1<<i
   if k+1<N and (S[order[k+1]][2][a]-S[i][2][a]).sign():queries.append(mask)
 queries=list(dict.fromkeys(queries))
 @lru_cache(None)
 def policy(A,B,q):
  if (A|B).bit_count()<=1:return None
  def cost(M):
   X=A&M;Y=(B&M)|(A&~M);U=A&~M;V=(B&~M)|(A&M)
   return max(q*X.bit_count()+Y.bit_count(),q*U.bit_count()+V.bit_count()),max((X|Y).bit_count(),(U|V).bit_count())
  return min(queries,key=cost)
 def solve(i,lie):
  A,B=full,0
  for k in range(1,h+1):
   if (A|B).bit_count()==1:return (A|B).bit_length()-1,k-1
   M=policy(A,B,h-k+1); yes=bool(M&(1<<i))^(k==lie); M=M if yes else full^M
   A,B=A&M,(B&M)|(A&~M)
  return ((A|B).bit_length()-1 if (A|B).bit_count()==1 else None,h)
 hist=Counter();failed=0
 for i in range(N):
  for lie in range(h+1):
   j,k=solve(i,lie);failed+=j!=i;hist[k]+=1
 print('active horizon',h,'queries',len(queries),'tests',N*(h+1),'failed',failed,'reads',dict(sorted(hist.items())))
 assert not failed
 assert N*h>2**(h-1)
 aliases=[(a[:2],b[:2]) for a,b in combinations(S,2) if a[0]!=b[0] and all((x-y).sign()==0 for x,y in zip(a[2][:2],b[2][:2]))]
 print('exact cross-model aliases',len(aliases))
if __name__=='__main__':
 run();active();active(6,False,12)
