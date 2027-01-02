import random,json
from itertools import product
from plan import plan
def digit(h,t,reset=False):
 a,b,u,c=h
 if reset:a,b=0,1
 for j in range(t):
  v=u if j<c else -u
  a,b=v*b%9,v*(a+b)%9
 return a
def bank(seed):
 r=random.Random(seed);out=[]
 for need in 'PIN'*4:
  for attempt in range(50000):
   n=r.randrange(9,14)
   S=r.sample(list(product(range(9),range(9),[1,2,4,5,7,8],[2,4,6,8,10])),n)
   ts=r.sample(range(10),5)
   e=r.randrange(1,10)
   target=r.choice(['u','c','x'])
   y=''.join(str(h[2] if target=='u' else h[3]//2 if target=='c' else digit(h,ts[4])) for h in S)
   cols=[''.join(str(digit(h,t,i==4)%3) for h in S) for i,t in enumerate(ts[:4]+[e])]
   if len(set(y))<2 or any(len(set(z))<2 for z in cols):continue
   if any(all(x!=z or a==b for x,a in zip(col,y) for z,b in zip(col,y)) for col in cols):continue
   k,m=plan(y,*cols)
   if k!=need or len(m)>2:continue
   out.append([S,ts,e,target,y,*cols]);break
  else:raise ValueError(need)
 r.shuffle(out);return out
tips=['Use your preferred method.','Group positions by the first reading. In each group check whether all target digits agree or ONE second column separates every pair with different targets. The second choice can vary by group. Test all passive first choices before allowing E.']
for block,order in [('a',[0,1,2]),('b',[2,0,1])]:
 B=bank(32779+ord(block))
 json.dump(B,open(block+'.json','w'))
 for i,arm in enumerate(order):
  path=block+str(i)
  with open(path,'w') as f:
   print('Each row is an independent task. Columns are ID, target Y, A, B, C, D, E. Each character position across strings represents a possible world. You may observe up to TWO distinct columns from A-E in sequence, learning the digit in the hidden world. You can choose the second column after seeing the first digit. Goal: guarantee the exact Y digit for EVERY possible world. Prefer P if achievable with A-D alone. Otherwise I if achievable when intervention E is also allowed. Else N. Return class plus any winning FIRST column for that class, or N-. Examples of format: 01 PB or 02 IE or 03 N-. Return only twelve numbered lines.',file=f)
   print(tips[min(arm,1)],file=f)
   if arm==2:print('Use the provided decision tool via one additional exec_command: python agency/plan.py agency/'+path,file=f)
   for k,row in enumerate(B):print('%02d'%(k+1),*row[4:],file=f)
