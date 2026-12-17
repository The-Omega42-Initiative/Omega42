from itertools import combinations
from random import Random
from statistics import mean
# Synthetic fixture: six groups, four items each. Not independent semantic labels.
labels=['oscillation','resonance','frequency','vibration','banking','credit','liquidity','contagion','gene','protein','ribosome','translation','proof','theorem','lemma','axiom','syntax','phoneme','grammar','semantics','climate','rainfall','drought','temperature']
paths=[(g,i) for g in range(6) for i in range(4)]
def encode(p): return tuple(sum((d%3 if j==0 else d//3)*3**i for i,d in enumerate(p)) for j in range(2))
def orbit(p):
 x=encode(p); y=x; a=[]
 while y not in a:
  a.append(y); y=(y[1],sum(y)%9)
 return min(a)
pairs=list(combinations(range(24),2)); truth=[i//4==j//4 for i,j in pairs]
def metrics(pred):
 tp=sum(a and b for a,b in zip(truth,pred)); fp=sum(not a and b for a,b in zip(truth,pred)); fn=sum(a and not b for a,b in zip(truth,pred)); return tp,fp,fn,2*tp/(2*tp+fp+fn)
def run():
 h=[paths[i][0]==paths[j][0] for i,j in pairs]; o=[orbit(paths[i])==orbit(paths[j]) for i,j in pairs]
 print('pairs',len(pairs),'positive',sum(truth)); print('hierarchy',metrics(h)); print('orbit',metrics(o)); print('union',metrics([a or b for a,b in zip(h,o)])); print('intersection',metrics([a and b for a,b in zip(h,o)]))
 rng=Random(42); scores=[]
 for _ in range(1000):
  p=paths.copy();rng.shuffle(p);scores.append(metrics([orbit(p[i])==orbit(p[j]) for i,j in pairs])[-1])
 print('permuted orbit mean F1',mean(scores)); assert metrics(h)==(36,0,0,1.0)
if __name__=='__main__':run()
