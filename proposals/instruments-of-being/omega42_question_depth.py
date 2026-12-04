from itertools import product
import argparse
def properties(k):
    m=3**k
    def valuation(a,b):
        r=0
        while r<k and a%3==b%3==0:
            a//=3; b//=3; r+=1
        return r
    return {"sector":lambda a,b:a%3==b%3==0,
            "norm9":lambda a,b:(a*a+a*b-b*b)%9,
            "norm":lambda a,b:(a*a+a*b-b*b)%m,
            "still":lambda a,b:a==b==0,
            "valuation":valuation}
def minimum(k,f):
    m=3**k
    failures={}
    for d in range(k+1):
        q=3**d; seen={}; witness=None
        for a,b in product(range(m),repeat=2):
            key=(a%q,b%q); v=f(a,b)
            if key in seen and seen[key][0]!=v:
                witness=(seen[key][1],(a,b)); break
            seen[key]=(v,(a,b))
        if witness is None: return d,failures
        failures[d]=witness
def selftest():
    for k in range(2,6):
        assert [minimum(k,f)[0] for f in properties(k).values()]==[1,2,k,k,k]
    print("PASS")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--selftest",action="store_true")
    p.add_argument("--depth",type=int,choices=range(2,6),default=3)
    a=p.parse_args()
    if a.selftest: selftest()
    else:
        for n,f in properties(a.depth).items(): print(n,minimum(a.depth,f))
