"""P0117. Run with Python, NumPy and the Omega42 checkout root as argument.
This exercises the repository runner. No navigation submissions are required.
"""
import importlib.util,sys,tempfile
from pathlib import Path
import numpy as np
root=Path(sys.argv[1]).resolve()
spec=importlib.util.spec_from_file_location('runner',root/'tools/srcas_run.py')
runner=importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)
q='Which record survives the test?'
h=runner.CR.domain_sha256(q)
with tempfile.TemporaryDirectory() as d:
 def profile(label,digest):
  f=Path(d)/(label+'.txt')
  f.write_text('DOMAIN VERBATIM: '+q+'\nDOMAIN SHA-256: '+digest+'\n',encoding='utf8')
  return runner.profile(str(f))
 a=profile('a',h)
 for k,v in [('same',h),('stale',runner.CR.domain_sha256(q+' Extra.'))]:
  txt,_=runner.srcas(a,profile(k,v),'a',k)
  print(k,'observed',next(l.split('VERDICT:')[-1].strip() for l in txt.splitlines() if 'VERDICT:' in l),'expected under L-414','PROCEED' if k=='same' else 'HALT')
 print('direct pointer parsed as',runner.domain_of('QUESTION VERBATIM: '+q+'\nDOMAIN VERBATIM: as printed above (L-512)\n'))
# For finite maps, a conclusion transfers iff it is constant on each later fibre.
def recoverable(f,g):
 seen={}
 return all(seen.setdefault(g(x),f(x))==f(x) for x in S)
S=[(a,b)for a in range(9)for b in range(9)]
f=lambda x:x[0]
g=lambda x:sum(x)%9
assert not recoverable(f,g)
assert all((f(x),(g(x)-f(x))%9)==x for x in S)
print('two Fibonacci readings recover 81/81, second alone loses the first')
# A channel is given by Kraus matrices K. Check trace preservation and the
# Heisenberg criterion for every vector in the input projector's range.
def check(name,K,P,Q,expected):
 assert np.allclose(sum(k.conj().T@k for k in K),np.eye(len(P)))
 D=sum(k.conj().T@Q@k for k in K)
 tests=(np.allclose(P@D@P,P),np.allclose(D,P))
 assert tests==expected
 print(name,'one-way, all-state statistics',tests)
a,b,c,d=np.eye(4)
outer=lambda v:np.outer(v,v.conj())
B=[outer(v)/2 for v in (a+d,a-d,b+c,b-c)]
R=np.diag([1,0,1,0])
A=np.diag([1,0,0,1])
check('Bell agreement',B,A,A,(True,True))
check('Bell zero',B,R,R,(False,False))
check('reset', [np.array([[1.,0],[0,0]]),np.array([[0.,1],[0,0]])],np.diag([1,0]),np.diag([1,0]),(True,False))
