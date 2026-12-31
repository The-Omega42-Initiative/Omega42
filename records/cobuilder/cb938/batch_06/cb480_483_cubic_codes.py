"""Independent recomputation for CB480-CB483 (cubic residual family and self-audit censuses).
Written from the statements in the records; no code from the instrument library."""
import itertools, collections, json

out = {}

def ff3(a):  # falling factorial (a)_3
    return a*(a-1)*(a-2)
def ff2(a):
    return a*(a-1)

def residual_vals(m, pts):
    """All residuals A(a)_3+B(a)_2 b+C a(b)_2+D(b)_3 with A,D mod m/3, B,C mod m, evaluated at pts."""
    res = []
    for A in range(max(m//3,1)):
        for B in range(m):
            for C in range(m):
                for D in range(max(m//3,1)):
                    coef = (A,B,C,D)
                    res.append((coef, tuple((A*ff3(a)+B*ff2(a)*b+C*a*ff2(b)+D*ff3(b)) % m for a,b in pts)))
    return res

# ---- CB480
train = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
hold = [(3,0),(2,1),(1,2),(0,3)]
cb480 = {}
for m in (3,9,27):
    # m=3: m//3=1 so A,D range(1) -> only 0 (A,D mod 1)
    R = residual_vals(m, train)
    assert all(all(v==0 for v in vals) for _,vals in R)
    H = residual_vals(m, hold)
    trans = collections.Counter(v for _,v in H)
    zero = trans[tuple([0]*4)]
    cb480[m] = dict(functions=len(H), distinct=len(trans), zero_transcripts=zero)
# minimal fixed schedule: smallest number of grid points (from (Z/m)^2) giving injective evaluation
def min_fixed(m, maxn):
    grid = [(a,b) for a in range(m) for b in range(m)]
    allv = {p: [v[0] for _,v in residual_vals(m,[p])] for p in grid}
    nfun = len(allv[grid[0]])
    for n in range(1, maxn+1):
        for S in itertools.combinations(grid, n):
            if len(set(zip(*[allv[p] for p in S]))) == nfun:
                return n, S
    return None
cb480['min_fixed_m3'] = min_fixed(3, 3)[0]
cb480['min_fixed_m9'] = min_fixed(9, 4)[0]
cb480['total_transcripts'] = sum(cb480[m]['distinct'] for m in (3,9,27))
out['cb480'] = cb480

# ---- CB481 (m=9)
m = 9
grid = [(a,b) for a in range(m) for b in range(m)]
F = residual_vals(m, grid)
w = collections.Counter(sum(1 for x in v if x) for c,v in F if any(v))
minw = min(w)
minw_coef = sorted(c for c,v in F if sum(1 for x in v if x)==minw)
sched7 = [(4,8),(8,2),(5,1),(6,7),(5,4),(3,0),(1,2)]
C7 = residual_vals(m, sched7)
d7 = min(sum(1 for x in v if x) for c,v in C7 if any(c))
# all clean words and single substitutions
balls = collections.Counter()
for c,v in C7:
    balls[v] += 1
    for i in range(7):
        for e in range(1,9):
            u = list(v); u[i] = (u[i]+e) % 9; balls[tuple(u)] += 1
cb481 = dict(weight_hist=dict(sorted(w.items())), nonzero=sum(w.values()), min_weight=minw,
             min_weight_coefs=minw_coef[:6], sched7_distance=d7, ball_words=len(balls),
             ball_collisions=sum(1 for k,x in balls.items() if x>1),
             uncovered=9**7-len(balls),
             reject_control_in_balls=(1,1,0,0,0,0,0) in balls,
             hamming_n6=81*(1+2*6), hamming_3pow6=3**6, hamming_n7=81*(1+2*7), hamming_3pow7=3**7)
out['cb481'] = cb481

# ---- CB482
cw7 = {v: c for c,v in C7}
def decode(word, cw, n):
    hits = []
    for v,c in cw.items():
        if sum(1 for i in range(n) if v[i]!=word[i]) <= 1:
            hits.append(c)
    return hits
zero7 = tuple([0]*7)
wrong=rej=corr=0; witness=None
for i,j in itertools.combinations(range(7),2):
    for e1 in range(1,9):
        for e2 in range(1,9):
            u = [0]*7; u[i]=e1; u[j]=e2; u=tuple(u)
            h = decode(u, cw7, 7)
            if not h: rej+=1
            elif h==[(0,0,0,0)]: corr+=1
            else:
                wrong+=1
                if u==(3,6,0,0,0,0,0): witness=h
weight3 = sum(1 for c,v in C7 if sum(1 for x in v if x)==3)
# extension by one unused grid point
ext_d4 = []
for p in grid:
    if p in sched7: continue
    Cp = residual_vals(m, sched7+[p])
    d = min(sum(1 for x in v if x) for c,v in Cp if any(c))
    if d>=4: ext_d4.append(p)
sched8 = [(1,5),(8,4),(2,8),(5,4),(7,3),(3,4),(5,8),(7,5)]
C8 = residual_vals(m, sched8)
d8 = min(sum(1 for x in v if x) for c,v in C8 if any(c))
balls8=set(); coll8=0
for c,v in C8:
    words=[v]+[tuple((v[k]+e)%9 if k==i else v[k] for k in range(8)) for i in range(8) for e in range(1,9)]
    for x in words:
        if x in balls8: coll8+=1
        balls8.add(x)
cw8 = {v:c for c,v in C8}
rej8=nonrej8=0
for i,j in itertools.combinations(range(8),2):
    for e1 in range(1,9):
        for e2 in range(1,9):
            u=[0]*8; u[i]=e1; u[j]=e2
            if decode(tuple(u), cw8, 8): nonrej8+=1
            else: rej8+=1
out['cb482'] = dict(two_error_vectors=wrong+rej+corr, wrong=wrong, reject=rej, correct=corr,
                    witness_decoded=witness, weight3_codewords=weight3,
                    unused_points=81-7, extensions_with_d4=len(ext_d4),
                    sched8_distance=d8, balls8_words=len(balls8), balls8_collisions=coll8,
                    double8_total=rej8+nonrej8, double8_rejected=rej8,
                    all_laws_old=1344*729, all_laws_wrong=wrong*729, all_laws_new=1792*729)

# ---- CB483
pts = [(a,b) for a in range(3) for b in range(3)]
mons = [lambda a,b:1, lambda a,b:a, lambda a,b:b, lambda a,b:a*a, lambda a,b:a*b, lambda a,b:b*b]
quad = set()
for co in itertools.product(range(3), repeat=6):
    quad.add(tuple(sum(c*f(a,b) for c,f in zip(co,mons))%3 for a,b in pts))
trainq = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
holdq = [(1,2),(2,1),(2,2)]
idx = {p:i for i,p in enumerate(pts)}
# interpolation: map transcript on training points -> quadratic
interp = {}
for qv in quad:
    key = tuple(qv[idx[p]] for p in trainq)
    assert key not in interp
    interp[key] = qv
direct_ok = direct_bad = 0; acc=rej=fa=fr=0; qc=collections.Counter()
for f in itertools.product(range(3), repeat=9):
    g = interp[tuple(f[idx[p]] for p in trainq)]
    if g == f: direct_ok += 1
    else: direct_bad += 1
    n = 6; ok = True
    for p in holdq:
        n += 1
        if f[idx[p]] != g[idx[p]]: ok=False; break
    qc[n]+=1
    isq = f in quad
    if ok and isq: acc+=1
    elif not ok and not isq: rej+=1
    elif ok: fa+=1
    else: fr+=1
mean = sum(k*v for k,v in qc.items())
# Experiment B: repeat-until-discrepancy decoder with at most one global substitution
def run_B(f, fault_call, fault_shift):
    calls = [0]
    def ask(p):
        i = calls[0]; calls[0]+=1
        v = f[p]
        if i == fault_call: v = (v+fault_shift)%3
        return v
    est = [None]*9; disc=False
    for p in range(9):
        if disc:
            est[p] = ask(p); continue
        r1 = ask(p); r2 = ask(p)
        if r1 == r2: est[p]=r1
        else:
            r3 = ask(p); disc=True
            if r3 in (r1,r2): est[p]=r3
            else: return None, calls[0]
    return tuple(est), calls[0]
hist=collections.Counter(); bad=0; scen=0
for f in itertools.product(range(3), repeat=9):
    for sc in [(None,0)]+[(i,s) for i in range(19) for s in (1,2)]:
        e,n = run_B(f, *sc); scen+=1; hist[n]+=1
        if e != f: bad+=1
# single-pass reconstruction under one substitution
sp_wrong = 19683*9*2
out['cb483'] = dict(functions=3**9, quadratic=len(quad), direct_correct=direct_ok, direct_wrong=direct_bad,
                    audit_accept=acc, audit_reject=rej, false_accept=fa, false_reject=fr,
                    query_hist=dict(sorted(qc.items())), mean_num=mean, mean_den=3**9,
                    B_scenarios=scen, B_wrong_or_unresolved=bad, B_hist=dict(sorted(hist.items())),
                    singlepass_scenarios=sp_wrong)
print(json.dumps(out, indent=1, default=str))
