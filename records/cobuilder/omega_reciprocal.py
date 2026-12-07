import numpy as np

def run(g, seed=1):
    rng=np.random.default_rng(seed)
    x=rng.normal(0,.001,27); x-=x.mean()
    def energy(x): return .5*x@x+.25*np.sum(x**4)-.5*g*g*x@x
    start=energy(x)
    for _ in range(10000):
        grad=(1-g*g)*x+x**3; grad-=grad.mean()
        x-=.05*grad
    return start,energy(x),np.linalg.norm(x),np.linalg.norm(grad),x.mean()

def test():
    for g in (.5,1.2,1.5):
        a,b,n,r,m=run(g)
        if not (b<=a and r<1e-7 and abs(m)<1e-12 and (n<1e-6 if g<1 else n>1)): raise RuntimeError((g,a,b,n,r,m))
        print(g,a,b,n,r,m)
    print('3/3 PASS')
if __name__=='__main__': test()
