"""DNP benchmark v0.1. Local arithmetic/typed facts; optional actual reference replay."""
from collections import Counter
from itertools import product
from pathlib import Path
import argparse
import importlib.util
import json
import re
import hashlib

QUESTIONS = (
    ('closure', 'Can an observation conceal incomplete orientation?'),
    ('global', 'Does local coherence guarantee global coherence?'),
    ('invariant', 'Does an invariant determine the underlying state?'),
    ('consciousness', 'What is the relationship between consciousness and existence?'),
    ('paraphrase', 'How are consciousness and existence related?'),
)
STOP = frozenset('''the a an and or but if then else for nor so yet of to in on at by with
is are was were be been being this that these those it its as from
not very just also than into over under about after before because while although
some any all each every no own same too can will would should could
may might must shall'''.split())


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def counts_plain(q):
    """Restricted ASCII words, no special preprocessing; not full SPNP."""
    if not re.fullmatch(r'[A-Za-z ]+\?', q):
        raise ValueError('outside restricted plain-word fixture')
    words = [w for w in re.findall(r'[A-Za-z]+', q) if w.lower() not in STOP]
    def groups(word):
        w = word.lower()
        v = 'aeiou'
        flags = [c in v or (c in 'yw' and ((i>0 and w[i-1] in v) or
                 (i+1<len(w) and w[i+1] in v))) for i,c in enumerate(w)]
        g = sum(b and (i==0 or not flags[i-1]) for i,b in enumerate(flags))
        return max(1,g-int(w.endswith('e') and g>=2))
    return words, (len(words),sum(map(len,words)),sum(map(groups,words)))


def coordinates(n):
    r = tuple((5*x)%9 or 9 for x in n)
    a = r[1] if r[1]==r[2] else r[0]
    return r,a,tuple((a+k)%24 for k in (5,18,8,12))


def tome_facts():
    # Separate typed mathematical route; does not consume question coordinates.
    X = tuple(product(range(9),repeat=2))
    def step(x): return x[1],sum(x)%9
    def advance(x,k):
        for _ in range(k): x=step(x)
        return x
    def rep(x): return min(x,tuple(-a%9 for a in x))
    Q={rep(x) for x in X}
    closure={str(k):[sum(advance(x,k)==x for x in X),
                       sum(rep(advance(x,k))==x for x in Q)] for k in (12,24)}
    require(closure=={'12':[1,41],'24':[81,41]},'closure')
    edges=((0,1,0),(1,2,0),(2,0,1))
    assignments=list(product((0,1),repeat=3))
    local=sum(any(s[u]^s[v]==b for s in assignments) for u,v,b in edges)
    solutions=sum(all(s[u]^s[v]==b for u,v,b in edges) for s in assignments)
    require(local==3 and solutions==0,'global')
    N=lambda x:(x[0]**2+x[0]*x[1]-x[1]**2)%9
    fibers=Counter(N(x)**2%9 for x in X)
    require(sum(fibers.values())==81 and max(fibers.values())>1,'invariant')
    require(all(N(step(x))**2%9==N(x)**2%9 for x in X),'invariance')
    return {'closure':closure,'global':{'individual_edges_satisfiable':local,'joint_solutions':solutions},
            'invariant':{'N_squared_fibers':dict(sorted(fibers.items()))},
            'consciousness':'INTERPRETIVE; no typed semantic or physical bridge',
            'paraphrase':'INTERPRETIVE; semantic equivalence not established'}


def run(reference=None):
    facts=tome_facts(); rows=[]; ref=None; sha=None; gates=None
    if reference:
        sha=hashlib.sha256(reference.read_bytes()).hexdigest()
        spec=importlib.util.spec_from_file_location('canonical_reference',reference)
        ref=importlib.util.module_from_spec(spec);spec.loader.exec_module(ref)
        gates=ref.math_gate(); require(all(x[1] for x in gates),'math gate')
        require(ref.run_calibration(verbose=False)[0],'calibration')
    expected=((4,39,13),(6,42,13),(5,37,11),(5,45,13),(4,32,10))
    for i,(key,q) in enumerate(QUESTIONS):
        words,n=counts_plain(q); r,a,arms=coordinates(n)
        require(n==expected[i],'fixture drift '+key)
        block=None
        if ref:
            actual=ref.navigate(q)
            require((actual['content'],tuple(actual['n'+str(i)] for i in (1,2,3)),
                     tuple(actual['r'+str(i)] for i in (1,2,3)),actual['anchor'],
                     tuple(actual[k] for k in ('yang_i','yin_i','fourd_i','antipode_i')))
                     ==(words,n,r,a,arms),'reference discrepancy '+key)
            alt=QUESTIONS[4][1] if key=='consciousness' else None
            block=ref.navigation_block(q,alt=alt,session_index=i+1)
        rows.append(dict(id=key,question=q,words=words,counts=n,roots=r,anchor=a,arms=arms,
                         core_status='REFERENCE_NAVIGATE_MATCH' if ref else 'RESTRICTED_FIXTURE_ONLY',
                         canonical_arithmetic_block=block,tome=facts[key],semantic_warrant='NOT_TESTED'))
    require(rows[3]['question']!=rows[4]['question'],'paraphrase fixture')
    try:counts_plain('What is 3/7?')
    except ValueError:pass
    else:raise RuntimeError('unsupported input admitted')
    print(json.dumps(dict(reference_sha256=sha,rows=rows,independence='SAME_AGENT',
        resonance='NOT_COMPUTED',full_navigation='NOT_RUN'),indent=2,sort_keys=True))
    print('DNP BENCH PASS 5 fixtures; 3 typed mathematics cases; 1 rejection control')
    if ref: print('DNP REFERENCE MATCH 5 cases; math gate and calibration passed')

if __name__=='__main__':
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group()
    g.add_argument('--reference',type=Path)
    g.add_argument('--repository-reference',action='store_true')
    args=p.parse_args()
    run(Path(__file__).resolve().parents[3]/'scripts'/'canonical_reference.py' if args.repository_reference else args.reference)
