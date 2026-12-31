import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/';Z=[S+'omegazero_bank.py',S+'omegazero_bank.out']
add('admissible_transformations','PREVIOUSLY VERIFIED',prior='CB-820',contribution='C stochastic/transport dimension counts on native pair orbits',significance='LOW: standard constraint-rank arguments',destination='archive',
 note='CB-820 table: row-stochastic dimension D-C and doubly stochastic D-2C+1 recomputed as constraint ranks at k=1, "holds"; CB-823 confirms commutant (5*27^k+8)/13. Deterministic-map exponent and bijection count not part of CB-820 and not redone here.')
add('domain_zero_navigator','AGREES',[('CB602 actual bank: 26 vectors, 13 opposite pairs, sum zero','yes','yes'),('sum of squared offsets / variance','5064 / 187.55555555555554','5064 / 187.55555555555554'),('A fixed only at zero, 66429 states depths 1..5','yes','66429 states, 5 fixed points (one zero per depth)')],
 scripts=Z,contribution='C Euclidean mean minimizer; I reference discipline',significance='LOW',destination='PenTOME pathway')
add('frontier_iv_preregistration','PREVIOUSLY VERIFIED',prior='CB-816',contribution='O/C prospective tests of criterion C',significance='LOW',destination='archive',note='CB-816: all six census rows AGREES; naming collision noted there (concerns ΩFRONTIER III).')
add('local_self_healing','PREVIOUSLY VERIFIED',prior='CB-820',contribution='C local repair on the recurrence code',significance='LOW',destination='archive',note='CB-820: the three disjoint-pair predictors equal x0 on every orbit (k=3), holds. The seed-(2,5) test counts 16/192/1872 and pair counts are not defined fully enough to redo.')
print('ok')
