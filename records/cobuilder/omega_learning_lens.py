from itertools import combinations, product

def verify():
    states=list(product(range(3),repeat=2))
    rows=[(a,b,(a+b)%3,(a+2*b)%3) for a,b in states]
    for i,j in combinations(range(4),2):
        if len({(r[i],r[j]) for r in rows})!=9: raise RuntimeError((i,j))
    if len({(r[0],r[0]) for r in rows})!=3: raise RuntimeError('redundant control')
    print('PASS')
if __name__=='__main__':verify()
