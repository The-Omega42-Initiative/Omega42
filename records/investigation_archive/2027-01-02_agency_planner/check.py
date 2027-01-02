import json
from itertools import product
from pathlib import Path
from plan import plan
def brute(y,*cols):
 answers=[]
 for n in [4,5]:
  good=''
  for j in range(n):
   for rule in product([k for k in range(n) if k!=j],repeat=3):
    observations=[(d,cols[rule[int(d)]][i]) for i,d in enumerate(cols[j])]
    if len(set(observations))==len(set(zip(observations,y))):
     good+='ABCDE'[j];break
  answers.append(good)
 return ('P',answers[0]) if answers[0] else ('I',answers[1]) if answers[1] else ('N','-')
def val(h,t,reset=False):
 a,b,u,c=h
 if reset:a,b=0,1
 f=[a,b]
 for i in range(8):f.append(f[-2]+f[-1])
 return (f[t]*u**t*(-1)**max(t-c,0))%9
def certificate(y,cols,moves):
 for first,groups in moves.items():
  for i,v in enumerate(y):
   o=groups[cols[ord(first)-65][i]]
   if isinstance(o,str):assert o==v
   else:
    for j,z in o.items():assert j!=first and z[cols[ord(j)-65][i]]==v
results={}
for b in 'ab':
 rows=json.load(open(b+'.json'));results[b]=[]
 for n,(S,t,e,target,y,*cols) in enumerate(rows,1):
  for i,h in enumerate(S):
   assert int(y[i])=={'c':h[3]//2,'u':h[2],'x':val(h,t[-1])}[target]
   assert [int(col[i]) for col in cols]==[val(h,j)%3 for j in t[:4]]+[val(h,e,True)%3]
  for a in range(3):assert Path(b+str(a)).read_text().splitlines()[-13+n].split()[1:]==[y]+cols
  k,m=plan(y,*cols);K,M=brute(y,*cols)
  assert k==K and (''.join(m) or '-')==M
  certificate(y,cols,m)
  results[b].append([k,M,m])
 print(b,' '.join(k+M for k,M,m in results[b]))
Path('proofs.json').write_text(json.dumps(results,indent=1)+'\n')
for name in ['a0','a1','a2','b1','b2','b0']:
 path=Path('reply'+name)
 if not path.exists():continue
 lines=path.read_text().splitlines();assert len(lines)==12
 stats=[0]*4;losses=[]
 for i,(row,(k,M,m)) in enumerate(zip(lines,results[name[0]]),1):
  num,ans=row.split();assert int(num)==i and len(ans)==2
  ok=ans[0]==k and ans[1] in M
  if not ok:losses.append((i,ans,k+M))
  for j,v in enumerate([ok,ans[0]==k,k=='N' and ans[0]!='N',k!='N' and ans[0]=='N']):stats[j]+=v
 print(name,stats,losses)
