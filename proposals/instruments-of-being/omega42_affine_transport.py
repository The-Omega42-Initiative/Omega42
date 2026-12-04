from itertools import product
S=list(product(range(9),repeat=2))
def add(x,y): return tuple((a+b)%9 for a,b in zip(x,y))
def neg(x): return tuple(-a%9 for a in x)
def move(x,t):
    for _ in range(t%24): x=(x[1],sum(x)%9)
    return x
def defect(v,t): return add(move(v,t),neg(v))
def commutator(x,v,t):
    return move(add(move(add(x,neg(v)),-t),v),t)
def selftest():
    for t in range(24):
        image={defect(v,t) for v in S}
        assert len(image)==(1 if t==0 else 9 if t%8==0 else 81)
        for v in S:
            assert all(commutator(x,v,t)==add(x,defect(v,t)) for x in S)
    assert defect((1,0),1)==(8,1)
    assert defect((0,1),1)==(1,0)
    assert all(defect(v,12)==v for v in S) is False
    assert all(defect(v,12)==add(neg(v),neg(v)) for v in S)
    print("PASS")
if __name__=="__main__": selftest()
