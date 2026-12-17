#!/usr/bin/env python3
"""CB-670 exact exhaustive frame-bundle census over F3^3; Python 3 stdlib."""
import itertools
import collections
import json

F=range(3)
points=list(itertools.product(F,repeat=3))
zero=(0,0,0)
def add(a,b): return tuple((x+y)%3 for x,y in zip(a,b))
def sc(c,a): return tuple((c*x)%3 for x in a)
def neg(a):return sc(2,a)
def neighbors(basis):
    return frozenset(tuple(v) for a in basis for v in (a,neg(a)))
def mul_g(v):
    a,b,c=v
    return ((-c)%3,(a+c)%3,b)
def graph(s):
    edges=set()
    for v in points:
        for d in s:
            w=add(v,d)
            edges.add(tuple(sorted((v,w))))
    return frozenset(edges)
def main():
    total=0
    frames=set()
    for a in points:
        if a==zero:continue
        line={sc(i,a) for i in F}
        for b in points:
            if b in line:continue
            plane={add(sc(i,a),sc(j,b)) for i in F for j in F}
            for c in points:
                if c in plane:continue
                total+=1
                frames.add(neighbors((a,b,c)))
    assert total==11232
    assert len(frames)==234
    assert all(len(s)==6 for s in frames)
    assert all(len(graph(s))==81 for s in frames)
    membership=collections.Counter(v for s in frames for v in s)
    assert len(membership)==26 and set(membership.values())=={54}
    canonical=((1,0,0),(0,1,0),(0,0,1))
    s0=neighbors(canonical)
    assert len(graph(s0))==81
    transformed=neighbors(tuple(mul_g(v) for v in canonical))
    assert transformed!=s0
    lhs=graph(transformed)
    rhs=frozenset(tuple(sorted((mul_g(a),mul_g(b)))) for a,b in graph(s0))
    assert lhs==rhs
    orbit=[]
    v=canonical
    for _ in range(26):
        orbit.append(neighbors(v))
        v=tuple(mul_g(x) for x in v)
    assert v==canonical
    assert len(set(orbit))==13
    assert orbit[13]==orbit[0]
    # Group-averaged adjacency of all 234 axis frames is weight 3/13
    # on every nonzero displacement: weighted complete 27-vertex graph.
    assert 54*13==234*3
    average_gap=27*3/13
    single_gap=3  # eigenvalues 4sin^2(pi/3)=3 per nonzero axis
    assert abs(average_gap-81/13)<1e-12
    out={"bases":total,"distinct_axis_frames":len(frames),
         "signed_permutations_per_frame":total//len(frames),
         "edges_per_graph":len(graph(s0)),
         "nonzero_displacements":len(membership),
         "frame_occurrences_per_displacement":54,
         "average_edge_weight":"3/13",
         "single_graph_gap":single_gap,
         "averaged_complete_graph_gap":"81/13",
         "g_scalar_frame_orbit":len(set(orbit)),
         "full_affine_fixed_sparse_graph":"impossible by 2-transitivity",
         "interpretation":"frame family covariant, individual local graph not invariant"}
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
