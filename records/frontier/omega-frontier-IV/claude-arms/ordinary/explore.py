# Guarded explorer: first depth where Census(H_{beta,p^j}) != Census(H_{beta,0}).
# GUARD: refuses any listed case, and (stricter self-rule) any beta congruent to a
# listed beta mod p^2 for a listed (p, v_p(c)).  c is always p^j here.
import json,subprocess,sys
cases=json.load(open('/home/claude/arms/ordinary/cases.json'))
def vp(n,p):
    if n==0: return 99
    v=0
    while n%p==0: n//=p; v+=1
    return v
def forbidden(p,beta,c):
    if c==0: return False
    for cs in cases:
        if cs['p']==p and vp(c,p)==cs['j']:
            if (beta-cs['beta'])%(p**cs['K'])==0: return True
            if (beta-cs['beta'])%(p**2)==0: return True
    return False
def census(p,k,beta,c):
    if forbidden(p,beta,c): raise SystemExit("REFUSED %s"%((p,k,beta,c),))
    return subprocess.run(['/home/claude/arms/ordinary/census',str(p),str(k),str(beta),str(c)],capture_output=True,text=True).stdout.strip()
def first_diff(p,beta,j,K):
    c=p**j
    for k in range(2,K+1):
        if census(p,k,beta,c)!=census(p,k,beta,0): return k
    return None
if __name__=="__main__":
    p=int(sys.argv[1]); j=int(sys.argv[2]); K=int(sys.argv[3])
    betas=[int(b) for b in sys.argv[4].split(',')]
    for b in betas:
        if forbidden(p,b,p**j): print(p,j,b,"SKIP(guard)"); continue
        print("p=%d j=%d beta=%d  first_diff=%s (K=%d)"%(p,j,b,first_diff(p,b,j,K),K),flush=True)
