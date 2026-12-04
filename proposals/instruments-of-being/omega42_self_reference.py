"""Forward/reverse baseline, mod 9. Run python3 omega42_self_reference.py."""
def T(x): a,b=x; return b,(a+b)%9
def R(x): a,b=x; return (b-a)%9,a
def power(f,x,n):
    for _ in range(n): x=f(x)
    return x
def profile(reverse=R):
    out=[]
    for n in range(25):
        same=anti=roundtrip=0
        for a in range(9):
            for b in range(9):
                x=(a,b); p=power(T,x,n); q=power(reverse,x,n)
                same+=p==q
                anti+=p==tuple(-z%9 for z in q)
                roundtrip+=power(reverse,p,n)==x
        out.append((n,same,anti,roundtrip))
    return out
def selftest():
    expected=[(n,81 if n%12==0 else 9 if n%4==0 else 1,81 if n%12==6 else 9 if n%4==2 else 1,81) for n in range(25)]
    assert profile()==expected
    assert profile(T)!=expected
    print("PASS",profile())
if __name__=="__main__": selftest()
