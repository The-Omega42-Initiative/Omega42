"""ΩAIS cost gate: conservative policy over paired measured timing estimates."""
from math import isfinite, floor
# Setup direct/regional, then direct/regional sat and unsat medians, milliseconds.
STABLE = ((4.967,22.659,2.52,.745,.669,.489),
          (3.191,11.416,2.093,.719,.593,.421),
          (3.237,12.606,1.905,.650,.504,.430),
          (2.769,11.175,2.144,.665,.613,.416))


def threshold(samples, p=.5, margin=1.25):
    if not 0<=p<=1 or not isfinite(margin) or margin<1:
        raise ValueError('invalid forecast')
    if not samples: return None
    limits=[]
    for sd,sr,ds,rs,du,ru in samples:
        if not all(isfinite(t) and t>=0 for t in (sd,sr,ds,rs,du,ru)):
            raise ValueError('invalid timings')
        saving=p*(ds-rs)+(1-p)*(du-ru)
        if saving<=0: return None
        limits.append(floor(margin*max(0,sr-sd)/saving)+1)
    return max(limits)


def choose(samples, expected, p=.5, margin=1.25):
    if type(expected) is not int or expected<1: raise ValueError('query forecast')
    n=threshold(samples,p,margin)
    return 'regional' if n is not None and expected>=n else 'direct'


if __name__=='__main__':
    n=threshold(STABLE)
    if n!=23 or choose(STABLE,22)!='direct' or choose(STABLE,23)!='regional':
        raise RuntimeError('stable calibration')
    if choose([],1000)!='direct' or choose([(1,2,3,4,1,2)],1000)!='direct':
        raise RuntimeError('conservative fallback')
    print('stable thresholds sat/half/unsat',*[threshold(STABLE,p) for p in (1,.5,0)])
    print('AIS COST PASS')
