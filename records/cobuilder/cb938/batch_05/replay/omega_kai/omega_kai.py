"""Omega KAI: explicit curated paths, not automatic semantic inference."""
from itertools import product
def encode(path):
    assert all(isinstance(d,int) and 0<=d<9 for d in path)
    return (sum((d%3)*3**i for i,d in enumerate(path)),sum((d//3)*3**i for i,d in enumerate(path)),len(path))
def decode(address):
    a,b,k=address
    return tuple((a//3**i)%3+3*((b//3**i)%3) for i in range(k))
def T(address):
    a,b,k=address; return b,(a+b)%3**k,k
def prefix(address,k):
    a,b,n=address; assert 0<=k<=n
    return a%3**k,b%3**k,k
def common(a,b):
    return next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b)))
DATA={'resonance':(0,0,0),'resonant response':(0,0,0),'oscillation':(0,0,1),'vibration':(0,0,2),'frequency':(0,1,0),'financial bank':(1,0,0),'river bank':(2,0,0)}
def run():
    for k in range(1,5):
        paths=list(product(range(9),repeat=k)); addresses={encode(p) for p in paths}
        assert len(addresses)==9**k
        for p in paths:
            a=encode(p); assert decode(a)==p
            for j in range(k):
                assert prefix(a,j)==encode(p[:j])
                assert prefix(T(a),j)==T(prefix(a,j))
        print(k,len(addresses),'roundtrip and projection checks passed')
    assert encode(DATA['resonance'])==encode(DATA['resonant response'])
    assert common(DATA['resonance'],DATA['oscillation'])==2
    assert common(DATA['financial bank'],DATA['river bank'])==0
    for label,p in DATA.items(): print(label,p,encode(p))
    print('Curated fixture only; no semantic benchmark or independent annotation.')
if __name__=='__main__': run()
