import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/';N=[S+'necessity.py',S+'necessity.out']
add('necessity_i','AGREES',[('B=aI+bA coefficients m=3,9,27','9,81,729','9,81,729; brute-force commutant mod 9 also 81'),('invertible','8,72,648','8,72,648')],scripts=N,
 contribution='C centralizer (historical control); I certificate proposal',significance='LOW',destination='P0108 unification paper')
add('necessity_multivariate','AGREES',[('nonzero {-1,0,1}^9 bidegree <=(2,2) vectors all depth 1','19681 tested (one omitted), all depth 1','all 19682 have fixed divisor prime to 3'),('36 falling-factorial products a,b=1..6 depth 1+v3(a!)+v3(b!)','36/36','36/36')],scripts=N,
 contribution='C fixed-divisor theory',significance='LOW',destination='P0108 unification paper')
add('necessity_observational_equivalence','AGREES',[('image size 3^(2(k-s)) for all sensors k=1..3','819 sensors, 538083 evaluations, 0 mismatches','819 sensors, 538083 evaluations, 0 mismatches'),('primitive sensor counts k=1..5','8,72,648,5832,52488','8,72,648,5832,52488')],
 not_recomputed=[('k=4,5 determinant-valuation checks','not redone; formula verified exhaustively at k<=3')],scripts=N,contribution='C observability over Z/3^k (CB388/419 overlap)',significance='LOW',destination='P0108 unification paper')
add('necessity_optimal_inquiry','AGREES',[('single-error tests k=1,2,3 by pair decoder','72, 2592, 75816 all correct','78480 total, 0 bad (own six-pair decoder)'),('two-error example received (0,0,1,2)','decodes to (0,1)','(0,1)')],
 not_recomputed=[('random large-k cases and timings','seeds and machine-dependent timing')],scripts=N,contribution='C distance-3 code (CB388 overlap)',significance='LOW',destination='PenTOME pathway')
add('necessity_progressive_resolution','AGREES',[('coefficient vectors [-2,2], degree bounds 0..4','3900 nonzero, zero failures','3900; min v3 over 0..d equals min over 0..249, 0 mismatches'),('x^3-x fixed divisor','6','6'),('degree-9 falling factorial first depth','5','5')],scripts=N,
 contribution='C fixed-divisor theory',significance='LOW',destination='P0108 unification paper')
add('necessity_self_audit','AGREES',[('x^r affine mod 3','iff r odd','r=1,3,5,7,9,11 in 1..12'),('x^r affine mod 9 and 27 (corrected statement)','only r=1','only r=1')],not_recomputed=[('governance self-audit matrix','not a finite statement')],scripts=N,
 contribution='O N4 is resolution-dependent; I self-audit',significance='MEDIUM: corrects an r=7 slip within the record and bounds the N4 criterion',destination='P0108 unification paper',note='The record states r=1,7 at mod 9, then corrects it to r=1 only; the corrected value is right.')
add('necessity_transfer','PARTLY AGREES',[('x^3-x zero function mod 3, nonzero mod 9 and 27','yes','yes')],not_recomputed=[('92 cases and speedups 7.33..304.85','seed-42 generator and timings not reproducible')],scripts=N,
 contribution='C method comparison',significance='LOW',destination='PenTOME pathway')
print('ok')
