import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/';G=[S+'geometria.py',S+'geometria.out']
T=('timings and seed-42 LCG case sets','machine-dependent; the authors\' generators and scripts are not deposited')
add('geometria_q1','PARTLY AGREES',[('union-find vs F2 incidence elimination on 300 random graphs n=16,64,256, p=4/n','300/300 agreement','300/300 on own seed-42 Python graphs')],not_recomputed=[T],scripts=G,
 contribution='C graph homology; P routing pilot',significance='LOW',destination='PenTOME pathway')
add('geometria_q2_native','AGREES',[('N anisotropic mod 3 on 8 nonzero pairs','yes','yes'),('v3(N)=2 min(v3 a, v3 b) on m=3,9,27,81','7380 states, 0 failures','7380, 0 failures (valuations truncated at the depth)')],
 not_recomputed=[('entropy of observation partitions','partition not specified')],scripts=G,contribution='D norm-derived ultrametric (known)',significance='LOW: synthesis of known native facts',destination='P0108 unification paper')
add('geometria_q3_preflight','PARTLY AGREES',[('golden ring power, linear recurrence, fast doubling agree on 300 exponents n+[0,19], n=100,1000,10000','300/300','300/300 (own implementations)')],
 not_recomputed=[T,('Z[zeta5] canonical-key lookup agreement','key construction not specified')],scripts=G,contribution='C exact Fibonacci methods; P preflight',significance='LOW',destination='PenTOME pathway')
add('geometria_q5_law_discovery','PARTLY AGREES',[('Berlekamp-Massey recovers exact coefficients of Fibonacci, A^2 (trace 3 det 1) and [1,2] laws over F_1000000007 from 40 terms, validated to 120','100% exact','300/300 (own seed and sequences)')],
 not_recomputed=[T,('random order-12 laws and single-corruption 300/400','generator not reproducible')],scripts=G,contribution='C BM; O negative comparative result (no gain from native priority)',significance='LOW',destination='PenTOME pathway')
add('geometria_q6_robust','NOT YET RECOMPUTED',not_recomputed=[('robust recurrence pilot counts 120/120, 114 vs 116 at 50%','corruption model, seeds and baseline search not specified enough to reproduce; source not deposited')],
 contribution='P robustness pilot',significance='LOW',destination='PenTOME pathway')
add('geometry_coverage_audit','NOT COMPUTABLE',contribution='I audit and request',significance='LOW',destination='archive',note='Cites CB901/CB902 numbers verified in those Claude records; no new finite statement.')
print('ok')
