"""Use independently computed full sets to validate or correct the two clock formats."""
from harder import *
def validate(row,hard,j,answer):
 if hard:
  key,S=solve(*row,j)
 else:
  key,S=geom(row,j)
  assert scan(row,j)==S and verdict(row,S)==key
 expected=key+':'+(','.join(map(str,S)) or '-')
 return ('accept' if answer==expected else 'revise',expected)
if __name__=='__main__':
 count=0
 for hard,rows in enumerate([cases,bank]):
  for q in rows:
   for j in (0,1):
    _,a=validate(q,hard,j,'')
    assert validate(q,hard,j,a)[0]=='accept'
    k,X=a.split(':')
    for error in [('N' if k!='N' else 'O')+':'+X,k+':'+('0' if X=='-' else '-'),'']:
     assert validate(q,hard,j,error)==('revise',a)
     count+=1
 print(count,'deliberate errors detected and repaired')
