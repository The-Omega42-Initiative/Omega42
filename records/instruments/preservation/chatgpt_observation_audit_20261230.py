# Reproducible observation audit, standard library only.
def replay(k, phases):
    n=3**k
    rows=[]
    a,b=1,0
    for j in range(8*3**(k-1)):
        rows.append((a,b))
        a,b=b,(a+b)%n
    seen=set()
    for x in range(n):
        for y in range(n):
            seen.add(tuple(((rows[j][0]*x+rows[j][1]*y)%n)%7 for j in phases))
    return len(seen)
if __name__=="__main__":
    teams={2:[0,2,5],3:[0,1,4,19],4:[0,94,145,152,195],5:[0,5,44,199,243,562],6:[0,11,502,510,737,777,1820,1842]}
    for k,ph in teams.items():
        count=replay(k,ph)
        if count!=9**k: raise RuntimeError((k,count))
        print(k,count,"PASS")
