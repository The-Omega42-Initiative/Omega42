from harder import *
def score(name):
 rows=Path(name).read_text().splitlines()
 assert len(rows)==len(bank)
 c=Counter()
 for n,(line,q) in enumerate(zip(rows,bank),1):
  idx,*answers=line.split()
  assert int(idx)==n and len(answers)==2
  ok=[];keys=[]
  for j,item in enumerate(answers):
   ans,x,p=item.split(':')
   X=[] if x=='-' else list(map(int,x.split(',')))
   key,S=solve(*q,j);keys.append(key)
   valid=ans==key and set(X)<=set(S) and label(X,q[-1])==key
   ok.append(valid)
   c['verdict']+=ans==key
   c['supported']+=valid
   c['exact']+=ans==key and X==S
   c['confident_errors']+=not valid and int(p)>=80
   c['false_none']+=ans=='N' and key!='N'
   if ans!=key or X!=S:print(name,n,j,item,'correct',key,S)
  c['both']+=all(ok)
  c['changed_both']+=all(ok) and keys[0]!=keys[1]
 print(name,dict(c))
for a in ['hordinary','hscalar','hgeometry']:score(a)
