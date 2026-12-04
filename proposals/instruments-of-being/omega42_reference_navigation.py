from itertools import product
S=list(product(range(9),repeat=2))
def T(x): return x[1],sum(x)%9
def move(x,t):
    for _ in range(t%24): x=T(x)
    return x
def fixed(t): return [x for x in S if move(x,t)==x]
def affine_transport(x,c,t):
    y=move(((x[0]-c[0])%9,(x[1]-c[1])%9),t)
    return ((y[0]+c[0])%9,(y[1]+c[1])%9)
def selftest():
    assert [len(fixed(t)) for t in range(24)]==[81]+[9 if t%8==0 else 1 for t in range(1,24)]
    for c in S:
        assert [x for x in S if affine_transport(x,c,1)==x]==[c]
        assert all(affine_transport(x,c,24)==x for x in S)
    assert all(move(x,12)==((-x[0])%9,(-x[1])%9) for x in S)
    p=(0,1,2,0,3,4,0,5,6)
    assert [x for x in S if all(p[move(x,t)[0]]==0 for t in range(24))]==list(product((0,3,6),repeat=2))
    print("PASS")
if __name__=="__main__": selftest()
