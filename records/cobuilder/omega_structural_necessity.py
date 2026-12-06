def norm(a,b): return a*a+a*b-b*b
def candidates(m):
    return [c for c in range(m) if all((norm(b,c*a+b)+norm(a,b))%m==0 for a in range(m) for b in range(m))]
def selftest():
    for m in (3,9,27,81):
        if candidates(m)!=[1]: raise RuntimeError(m)
    print("4/4 PASS")
if __name__=="__main__": selftest()
