import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
add('p0029_v02_review','PREVIOUSLY VERIFIED',prior='CB-820',contribution='C commutant closed form (5*27^k+8)/13',superseded_by='P0029 v0.3 (CB-820 merge)',significance='LOW: review record; formula already verified',destination='papers register',
 note='CB-820 merged v0.2 into v0.3; CB-823 table row VIII: commutant dimension (5*27^k+8)/13 holds; CB-935 replay recomputes 281 at k=2.')
add('regeneration_obstruction','PREVIOUSLY VERIFIED',prior='CB-820',contribution='O no equivariant deterministic section of reduction',significance='MEDIUM: native lifting obstruction used by later philosophy anchors',destination='P0108 unification paper',
 note='CB-820: d^2 fibre points in d return cycles of length d, five (k,m) pairs, holds; CB-823 records the symbol-d convention issue.')
add('unification_strategic_review','NOT COMPUTABLE',prior='CB-889',contribution='I strategic assessment',significance='LOW',destination='archive',note='CB-889 compares it with Claude\'s independent stock-take.')
print('ok')
