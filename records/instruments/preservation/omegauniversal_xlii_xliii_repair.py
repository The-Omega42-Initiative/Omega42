#!/usr/bin/env python3
"""XLII–XLIII finite F3 coherence repair certificate. Python >=3.9, stdlib only."""
from itertools import product
from collections import Counter

def minimal_repair(vertices, edges, values, weights=None):
    """Exhaustive globally optimal edge repair, anchor first vertex at 0."""
    assert len(values)==len(edges)
    weights=[1]*len(edges) if weights is None else weights
    assert len(weights)==len(edges) and all(w>0 for w in weights)
    best=None; minimizers=[]; histogram=Counter()
    for coords in product(range(3), repeat=len(vertices)-1):
        h={vertices[0]:0}
        h.update(zip(vertices[1:],coords))
        bad=[i for i,(u,v) in enumerate(edges)
             if (h[v]-h[u]-values[i])%3!=0]
        cost=sum(weights[i] for i in bad)
        histogram[cost]+=1
        if best is None or cost<best:
            best=cost; minimizers=[(h,bad)]
        elif cost==best:
            minimizers.append((h,bad))
    return best,minimizers,histogram

def torus3():
    V=[(x,y) for y in range(3) for x in range(3)]
    E=[((x,y),((x+1)%3,y)) for y in range(3) for x in range(3)]
    E += [((x,y),(x,(y+1)%3)) for x in range(3) for y in range(3)]
    b=[int(u[0]==2 and v[0]==0 and u[1]==v[1]) for u,v in E]
    assert len(V)==9 and len(E)==18 and sum(b)==3
    curls=[]
    for x,y in V:
        boundary=[
          (+1,((x,y),((x+1)%3,y))),
          (+1,(((x+1)%3,y),((x+1)%3,(y+1)%3))),
          (-1,((x,(y+1)%3),((x+1)%3,(y+1)%3))),
          (-1,((x,y),(x,(y+1)%3))) ]
        curls.append(sum(sign*b[E.index(edge)] for sign,edge in boundary)%3)
    assert curls==[0]*9
    holonomies=[sum(b[E.index(((x,y),((x+1)%3,y)))] for x in range(3))%3 for y in range(3)]
    assert holonomies==[1,1,1]
    cost,solutions,hist=minimal_repair(V,E,b)
    assert cost==3 and len(solutions)==3
    for h,bad in solutions:
        assert len(bad)==3
        fixed=[(h[v]-h[u])%3 for u,v in E]
        assert all(sum(sign*fixed[E.index(edge)] for sign,edge in [
          (+1,((x,y),((x+1)%3,y))),
          (+1,(((x+1)%3,y),((x+1)%3,(y+1)%3))),
          (-1,((x,(y+1)%3),((x+1)%3,(y+1)%3))),
          (-1,((x,y),(x,(y+1)%3)))] )%3==0 for x,y in V)
    print('TORUS: vertices=9 edges=18 faces=9')
    print('TORUS: face curls=',curls,'horizontal holonomies=',holonomies)
    print('TORUS: anchored vertex assignments=',sum(hist.values()))
    print('TORUS: minimum edge corrections=',cost,'optimal anchored solutions=',len(solutions))
    print('TORUS: optimal correction sets=',[bad for _,bad in solutions])

def local_frontier():
    sets={}
    for w in [-1,1]:
        for z in [-1,0,1]:
            s=3*z-w
            sets[w,z]=[a for a in product((-1,0,1),repeat=4)
                       if sum(a)==s and sum(t*t for t in a)==abs(s)]
    assert [len(sets[1,z]) for z in (0,1,-1)]==[4,6,1]
    for w,expected in [
      (1,((9,12,0),(12,9,3),(0,3,0))),
      (-1,((10,9,1),(9,18,0),(1,0,1)))]:
        m=tuple(tuple(sum(a[0]==-b[0] for a in sets[1,z] for b in sets[w,y])
                      for y in (0,w,-w)) for z in (0,1,-1))
        assert m==expected
        print('LOCAL: neighbor sign=',w,'matrix=',m,'total=',sum(map(sum,m)))

def small_tests():
    square=minimal_repair([0,1,2,3],[(0,1),(1,2),(2,3),(3,0)],[1,0,0,0])
    assert (square[0],len(square[1]))==(1,4)
    v=[0,1,2,3,4,5]
    e=[(0,1),(1,2),(2,5),(5,4),(4,3),(3,0),(1,4)]
    two=minimal_repair(v,e,[0,0,0,0,0,0,1])
    assert (two[0],len(two[1]))==(1,1)
    print('SQUARE: min=1 number of anchored minima=4')
    print('TWO SQUARES: min=1 number of anchored minima=1')

if __name__=='__main__':
    local_frontier();small_tests();torus3()
    print('PASS: all assertions')
