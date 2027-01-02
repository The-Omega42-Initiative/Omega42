"""Research companion to PT-27. One trusted even track, one odd clock of unknown fixed offset."""
from itertools import product
from functools import lru_cache
@lru_cache(None)
def histories(k):
 m=3**k
 H={}
 for u,a,b in product(range(m),repeat=3):
    if u%3==0:continue
    state=u,a,b
    x=[]
    for t in range(8*m//3):
        x.append(a)
        a,b=u*b%m,u*(a+b)%m
    H.setdefault(tuple(x),state)
 return H

def diagnose(k,even,odd,offsets,errors=0):
 if type(k)!=int or k not in (1,2,3) or type(errors)!=int or errors<0:raise ValueError('depth 1..3 and nonnegative error bound required')
 if not all(isinstance(r,(list,tuple)) and len(r)<=100 and all(x is None or type(x)==int and 0<=x<3**k for x in r) for r in (even,odd)):raise ValueError('use residues or None for erasures')
 if not isinstance(offsets,(list,tuple)) or not offsets or not all(type(x)==int for x in offsets):raise ValueError('supply integer private offsets')
 S=sorted({x%(4*3**(k-1)) for x in offsets})
 fits={};phases=set()
 for h,case in histories(k).items():
    P=len(h)
    e=sum(x is not None and h[2*i%P]!=x for i,x in enumerate(even))
    if e>errors:continue
    for s in S:
        if e+sum(x is not None and h[(2*(i+s)+1)%P]!=x for i,x in enumerate(odd))<=errors:
            fits.setdefault(h,(case,s));phases.add(s)
 out=dict(histories=len(fits),offsets=sorted(phases),examples=list(fits.values())[:2])
 if len(fits)>1:
    out['first_distinguishing_trusted_tick']=next(t for t,w in enumerate(zip(*fits)) if len(set(w))>1)
 return out

if __name__=='__main__':
 E=[2,7,1,5];O=[5,3,4,0];M=[4,6,5,0]
 for args,n in [((E,O,[0]),1),((E,M,[0]),1),((E,M,[0,6]),2),((E,[8]+O[1:],[0]),0),((E,[None]+O[1:],[0]),1),((E,[8]+O[1:],[0],1),1)]:
    r=diagnose(2,*args);print(r);assert r['histories']==n
