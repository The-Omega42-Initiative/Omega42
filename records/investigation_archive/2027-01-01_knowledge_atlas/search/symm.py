from find2 import *
for k in (5,4):
 fams=[g for g in fam(f[:k]) if len(g)==7]
 for da,db in [(0,3),(3,0),(3,3),(3,6)]:
    def shift(i,t):return (i//9+da*t)%9*9+(i%9+db*t)%9
    def orbit(i):return min(shift(i,t) for t in range(3))
    sets={tuple(sorted(set(map(orbit,g)))):g for g in fams if len(set(map(orbit,g)))==7}
    print(k,da,db,len(sets))
    if not sets:continue
    def rec(left,candidates,have):
        if not left:return have
        if len(have)==4:return
        a=min(left)
        for z in candidates:
            if a not in z:continue
            after=left.difference(z)
            if len(after)>7*(3-len(have)):continue
            out=rec(after,candidates,have+[z])
            if out:return out
    out=rec(set(map(orbit,range(81))),sets,[])
    if out:
        print("WIN",out)
        json.dump([[shift(i,t) for i in sets[z]] for t in range(3) for z in out],open('symm'+str(k)+'.json','w'));break
