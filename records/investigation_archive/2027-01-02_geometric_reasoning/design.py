import random
r=random.Random(20270102)
w=[2,5]
while len(w)<24:w.append((w[-1]+w[-2])%9)
def scan(rows,j):
 d,e,a,b,i,v,t=rows
 return [x for x in range(24) if sum(w[(x+d*k)%24]!=m for k,m in e)<=b and w[(x+d*a[0])%24]==a[1] and (not j or w[(x+d*i)%24]==v)]
def verdict(q,S):
 z={w[(x+q[0]*q[-1])%24] for x in S}
 return 'N' if not z else 'O' if len(z)>1 else str(z.pop())
def generate():
 out=[]
 for pair in ['OF','ON','OO','FF','FN','NN']*2:
  while True:
   x=r.randrange(24);d=r.choice([-1,1]);A,B,C,I,T=r.sample(range(1,24),5)
   def read(k):return w[(x+d*k)%24]
   q=(d,[(B,read(B)),(C,r.randrange(9))],(A,r.randrange(9) if pair=='NN' else read(A)),1,I,r.choice([read(I),r.randrange(9)]),T)
   s=[scan(q,j) for j in range(2)]
   if ''.join('F' if verdict(q,u).isdigit() else verdict(q,u) for u in s)==pair and (pair!='OO' or len(s[0])>len(s[1])):break
  out.append(q)
 r.shuffle(out);return out
cases=generate()
if __name__=='__main__':
 for name,tip in zip(['p','q','r'],['Use the approach you think best.','Use direct arithmetic. Scan starting indices individually, calculate each predicted digit by modular indexing, tally errors, then retest the retained indices with the extra reading.','Use circular geometry. Each digit occupies a set of points on the ring. Rotate each set back by d times its tick. Intersect the trusted set with the union of the two fallible sets, then intersect with the extra trusted set.']):
  with open(name,'w') as f:
   print(tip, 'Clock digits indexed 0..23:',*w,file=f)
   print('Each independent row has unknown start x=0..23. Tick k reads index (x+d*k) mod 24. Given signed d, one trusted tick=digit, two fallible tick=digit of which at most ONE is wrong, then extra trusted tick=digit, and target tick. For BEFORE extra and AFTER including extra report target DIGIT if fixed, O if multiple target digits possible, N if impossible. Include ALL consistent x in ascending order and percent confidence for each. Format one line per case like 01 O:1,2,8:90 4:1:95 or 02 N:-:85 N:-:90. Return only 12 lines.',file=f)
   for n,(d,e,a,b,i,v,t) in enumerate(cases,1):print('%02d'%n,d,*['%s=%s'%z for z in [a]+e+[(i,v)]],t,file=f)
