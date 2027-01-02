from verify import *
import random
r=random.Random(745)
def solve(E,I,T,j):
 S=[z for z in range(48) if sum(digit(z,k)!=v for k,v in E)<=1 and (not j or digit(z,I[0])==I[1])]
 W=set()
 for f in [0,1]:
  def mask(k,v):return rotate(masks[v],(-1)**f*k)
  a,b,c=[mask(*e) for e in E]
  m=((a&b)|(a&c)|(b&c))&(mask(*I) if j else ring)
  W.update(24*f+x for x in range(24) if m>>x&1)
 assert W==set(S)
 return label(S,T),S
def digit(z,k):return w[(z%24+(-1)**(z//24)*k)%24]
def label(S,T):
 D={digit(z,T) for z in S}
 return 'N' if not D else 'O' if len(D)>1 else str(D.pop())
bank=[]
for pair in ['OF','ON','OO','FF','FN','NN']*2:
 while True:
  z=r.randrange(48);a,b,c,i,t=r.sample(range(24),5)
  def mark(k):return k,digit(z,k)
  row=([mark(a),mark(b) if pair!='NN' else (b,r.randrange(9)),(c,r.randrange(9))],r.choice([mark(i),(i,r.randrange(9))]),t)
  ans=[solve(*row,j) for j in [0,1]]
  if ''.join('F' if k.isdigit() else k for k,S in ans)==pair and len(ans[0][1])<=8:break
 bank.append(row)
r.shuffle(bank)
if __name__=='__main__':
 for p,tip in zip('pqr',['Use your preferred approach.','Direct arithmetic. Check indices individually by modular indexing for each sign, counting mismatches, then rechecking survivors against extra.','Circular geometry. For each sign rotate the positions of each reported digit back by signed tick. Take the union of all pairwise intersections. Intersect that with the extra reading’s rotated set for the second stage.']):
  with open('h'+p,'w') as f:
   print(tip,'Clock indices 0..23 have digits:',*w,file=f)
   print('Each independent row has an unknown code z from 0 to 47. Codes 0..23 read digit at index (z+k) mod 24 on tick k. Codes 24..47 read index (z-k) mod 24. First THREE tick=digit reports have at most ONE error total. Fourth report is extra and trusted. Last number is target tick. For BEFORE extra and AFTER including extra report target DIGIT if fixed, O if multiple target digits possible, N if impossible. Include ALL consistent codes z in ascending order and percent confidence for each. Format one line per case like 01 O:1,2,28:90 4:1:95 or 02 N:-:85 N:-:90. Return only 12 lines.',file=f)
   for n,(E,I,T) in enumerate(bank,1):print('%02d'%n,*['%s=%s'%z for z in E+[I]],T,file=f)
