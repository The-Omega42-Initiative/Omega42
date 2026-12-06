"""Proposed IEE.GATE: conservative paired evidence gate, not release authority."""
from math import comb
def gate(wins,losses,ties,critical_regressions,verified,alpha=.05):
    if any(type(x) is not int or x<0 for x in (wins,losses,ties,critical_regressions)) or not 0<alpha<1:raise ValueError("inputs")
    n=wins+losses
    p=sum(comb(n,i) for i in range(wins,n+1))/2**n if n else 1.
    if critical_regressions:return "BLOCK",p
    if not verified:return "HOLD",p
    return ("REVIEW" if wins>losses and p<=alpha else "HOLD"),p
def verify():
    for args,want in [((8,0,2,0,True),"REVIEW"),((8,0,2,1,True),"BLOCK"),((8,0,2,0,False),"HOLD"),((4,4,2,0,True),"HOLD"),((0,0,10,0,True),"HOLD"),((0,8,2,0,True),"HOLD")]:
        if gate(*args)[0]!=want:raise RuntimeError(args)
    print("PASS")
if __name__=="__main__":verify()
