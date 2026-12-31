"""Compatible norm-selector towers and a maximal almost-compatible family.
Selector-level certificate; not a new physical curvature model.
"""
from collections import Counter
from itertools import product


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def units(m):
    return range(1, m, 3)


def partner(z, m):
    return pow(256*z, -1, m)


def selector(z, m):
    """Sign of first nonzero ternary digit of 16*z-1; + at fixed unit."""
    t = (16*z-1) % m
    if not t:
        return 1
    while t % 3 == 0:
        t //= 3
    return 1 if t % 3 == 1 else -1


def face(f, z, m):
    return f(z, m)*f(partner(z, m), m)


def audit(k):
    m=3**k; q=m//3; low=m//3; qlow=q//3
    U=list(units(m)); fixed=pow(16,-1,m)
    need([z for z in U if partner(z,m)==z]==[fixed], 'fixed point')
    need(all(partner(partner(z,m),m)==z for z in U), 'involution')
    negative=sum(face(selector,z,m)==-1 for z in U)
    need(negative==q-1, 'maximum')
    need(all(face(selector,z,m)==(-1 if z!=fixed else 1) for z in U), 'maximal support')
    if k>=2:
        need(all(partner(z,m)%low==partner(z%low,low) for z in U), 'partner reduction')
        changed=[z for z in U if selector(z,m)!=selector(z%low,low)]
        changed_faces=[z for z in U if face(selector,z,m)!=face(selector,z%low,low)]
        need(len(changed)==1 and len(changed_faces)==2, 'one-step changes')
        need(all(z%low==pow(16,-1,low) for z in changed+changed_faces), 'off fixed fiber')
        pull=lambda z,m:selector(z%low,low)
        need(sum(face(pull,z,m)==-1 for z in U)==3*(qlow-1), 'strict pullback')
        if k>=3:
            f2=lambda z,m:selector(z%9,9)
            need(sum(face(f2,z,m)==-1 for z in U)==2*q//3, 'frozen depth2 density')
        # Every lower selector lifts strictly, preserving the relative density.
        # Exhaust all lower selectors for qlow<=9, otherwise theorem suffices.
        if qlow<=9:
            for bits in product((-1,1), repeat=qlow):
                d=dict(zip(units(low),bits))
                a=sum(d[z]!=d[partner(z,low)] for z in units(low))
                b=sum(d[z%low]!=d[partner(z,m)%low] for z in U)
                need(b==3*a,'all selector pullbacks')
        print('depth',k,'units',q,'max negative',negative,'changed signs',len(changed), 'changed faces',len(changed_faces),'strict pullback negative',3*(qlow-1))
    else:
        print('depth',k,'units',q,'max negative',negative)


if __name__=='__main__':
    for k in range(1,9):
        audit(k)
    print('SELECTOR TOWER PASS depths 1-8')
