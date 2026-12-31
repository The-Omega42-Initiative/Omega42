"""Prototype based on Q17 collision.md. Binary inputs, fixed Fibonacci law, both coordinates."""
from math import isqrt
def value(digits):
 a=b=0
 for d in reversed(digits):
  a,b=b+d,a+b
 return a,b
def limit(depth):
 if type(depth)!=int or not 1<=depth<=1000:raise ValueError('prototype depth 1..1000')
 M=3**depth
 if depth==1:d=[-1,1,0,1]
 else:
  L=[2,1];F=[0,1]
  while L[-1]+isqrt(5*F[-1]**2)<2*M:
   L.append(sum(L[-2:]));F.append(sum(F[-2:]))
  j=len(L)-3
  d=[0]*(2*j+1);r=M
  for i in range(j,0,-1):
   if r>=L[i]:
    d[j-i]=(-1)**i;d[j+i]=1;r-=L[i]
  if r not in (0,1):raise ArithmeticError('Lucas coverage failed')
  d[j]=r
 left=[int(x==1) for x in d];right=[int(x==-1) for x in d]
 a,b=value(left),value(right)
 if a==b or any((x-y)%M for x,y in zip(a,b)):raise ArithmeticError('bad witness')
 return dict(depth=depth,first_possible_length=len(d),left=left,right=right,
             exact=[a,b],residue=[z%M for z in a],
             scope='binary sums of powers of phi, low to high, excluding exact coincidences')
def diagnose(depth,history):
 if not isinstance(history,list) or any(type(d)!=int or d not in (0,1) for d in history):
  raise ValueError('binary list required')
 w=limit(depth)
 return dict(length=len(history),threshold=w['first_possible_length'],
             modular_alias_possible_at_this_length=len(history)>=w['first_possible_length'],
             specific_history_ambiguous='not determined')
if __name__=='__main__':
 # Independent forward enumeration of exact endpoints with early deduplication.
 for k in range(1,6):
  M=3**k;E={(0,0)};n=0
  while True:
   E={(b+d,a+b) for a,b in E for d in (0,1)};n+=1
   if len({(a%M,b%M) for a,b in E})<len(E):break
  assert n==limit(k)['first_possible_length']
  print('depth',k,'first modular collision',n)
 for k in range(1,1001):limit(k)
 for bad in (True,0,-1,1.1,1001):
  try:limit(bad)
  except ValueError:continue
  raise AssertionError(bad)
 assert value([1,1,0])==value([0,0,1])
 assert not diagnose(2,[1]*6)['modular_alias_possible_at_this_length']
 assert diagnose(2,[1]*7)['modular_alias_possible_at_this_length']
 print(limit(2))
