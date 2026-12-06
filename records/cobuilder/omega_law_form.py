def forms(m):
    return [(u,v,w) for u in range(m) for v in range(m) for w in range(m)
            if (u+w)%m==0 and (u+v+2*w)%m==0 and (2*v+2*w)%m==0]
def selftest():
    for m in (2,3,9,27,81):
        if forms(m)!=[(u,u,(-u)%m) for u in range(m)]: raise RuntimeError(m)
    print("5/5 PASS")
if __name__=="__main__": selftest()
