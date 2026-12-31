import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/';D=[S+'omega_standard_d.py',S+'omega_standard_d.out'];P='P0108 unification paper'
add('omega_standard_xxv','AGREES',[('integer triples -10..10 / invariant forms','9261 / 11','9261 / 11, all with a=2b=-d')],scripts=D,contribution='D unique B-invariant quadratic form N up to scale (known); O species calibration not selected',significance='LOW',destination=P)
add('omega_standard_xxvi','AGREES',[('4-vertex graphs x speed assignments','5184 cases, 38 connected, 0 mismatches','5184, 38, 0')],not_recomputed=[('field countermodel and boost argument','analytic')],scripts=D,
 contribution='O interaction and conservation do not force equal speeds',significance='LOW',destination=P)
add('omega_standard_xxvii','AGREES',[('dual coefficient pairs k=1..4, A^T-fixed','7380, one each','7380, one per depth (zero)')],scripts=D,prior='CB-935 (det(A-I)=det(B-I)=-1)',
 contribution='D no nonzero A-invariant additive charge on W_k',significance='MEDIUM: native obstruction to additive conserved charges',destination=P)
add('omega_standard_xxviii','AGREES',[('character supports r=1,2,4','1,9,9 at m=3,9,27','CB-935: 1,9,9'),('Gaussian ranks mod 101','m=3: 8,0,0; m=9: 80,72,72; 19926 rows','same; 19926 rows')],scripts=D,prior='CB-935 (character supports)',
 contribution='D no nonconstant single-site charge for the CB676 family containing r=1',significance='MEDIUM',destination=P)
add('omega_standard_xxix','AGREES',[('n=3, S=0 triangle orbit census m=3','81 states, 11 orbits (9 singletons, 2 of 36); Q buckets 0:9,1:1,2:1','same'),('m=9','6561 states, 41 orbits (9x1, 24x27, 2x36, 6x972); Q buckets 0:11, 3:12, 6:12, each unit 1','same')],scripts=D,prior='CB-935 (relational norm sum identity)',
 contribution='D/C orbit invariants of the CB676 triangle',significance='LOW',destination=P,note='CB-935 had listed the triangle orbit counts 11 and 41 as not recomputed; recomputed here.')
add('omega_standard_xxx','AGREES',[('nonzero dual frequencies at mod 3,9,27 with P xi and Q xi nonzero','816, 0 failures','816, 0 failures')],not_recomputed=[('full-support Fourier theorem','analytic')],scripts=D,
 contribution='D/O bounded-body invariants of unrestricted CB676 gates are constant',significance='MEDIUM: strong no-go for local conserved energies under these gates',destination=P)
add('omega_standard_xxxi','AGREES',[('delta histogram m=3,9,27','0: 49, 3969, 321489; each of +-1,+-2: 8, 648, 52488','same'),('accepted / rejected','195,15795,1279395 / 48,3888,314928','same')],scripts=D,
 contribution='O finite additive reservoirs cannot repair unrestricted gates; X chosen reservoir',significance='LOW',destination=P)
add('omega_standard_xxxii','AGREES',[('direction-doubled states / active / fixed m=3,9,27','486,39366,3188646 / 390,31590,2558790 / 96,7776,629856','same; admissible map injective'),('zero / nonzero-delta forward edges at base','147 / 48','147 / 48')],scripts=D,
 contribution='X reversible matter-field involution; O maximal activity is an added axiom',significance='LOW',destination=P)
add('omega_standard_xxxiii','AGREES',[('marker checks N=8,24,72,216, alternating vs constant schedule','52480, 0 discrepancies','52480, 0 discrepancies; marker period N')],scripts=D,
 contribution='O clock alone does not select the schedule',significance='LOW',destination=P)
for name in ['omega_standard_xxxiv','omega_standard_xxxv','omega_standard_xxxvi','omega_standard_xxxvii','omega_standard_xxxviii','omega_standard_xxxix','omega_standard_xl','omega_standard_xli','omega_closure_i']:
    notes={'omega_standard_xxxiv':'CB-935 replay S7: endpoint counts 1,8,28,56,70,56,28,8,1; |x8|=8 words 85,170.',
     'omega_standard_xxxv':'CB-935 replay S11: count(C=c)=2 binom(P,c), 69888 words.',
     'omega_standard_xxxvi':'CB-935 replay S12: states 2m^4, active 32,2592,209952; kernel (1,1,2).',
     'omega_standard_xxxvii':'CB-935 replay S13: 4992 position checks, 0 discrepancies.',
     'omega_standard_xxxviii':'CB-935 replay S14: Fourier magnitude discrepancy 2.2e-14.',
     'omega_standard_xxxix':'CB-935 replay S15: nonzero states 8,80,728,6560; clock reversal and reduction compatibility hold. CB-935 records it as a new native (D) result.',
     'omega_standard_xl':'CB-935 replay S16: two-tick weight preserved n=4,8,12; two uniform outputs each.',
     'omega_standard_xli':'CB-935 replay S17: 12 norm-one elements, 144 admissible, 12 uncoupled, 132 coupled.',
     'omega_closure_i':'CB-935 replay S18: order of B mod 3^k 4,12,...,972; maximal-period exponents 2,4,12,36,108,324. Inverse classes 1,2,6,18,54,162 are half of these for k>=2 and 1 at k=1 (b=1,3 at k=1 are mutually inverse).'}
    sig={'omega_standard_xxxix':'MEDIUM: internal norm clock, recorded by CB-935 as a native result','omega_standard_xli':'MEDIUM: closure audit and gate crosswalk','omega_closure_i':'MEDIUM: maximal relative period does not select a unique interaction'}
    con={'omega_standard_xxxix':'D internal norm clock','omega_standard_xli':'O strong closure from recurrence alone fails; I gate crosswalk','omega_closure_i':'O no unique interaction from maximal period'}
    add(name,'PREVIOUSLY VERIFIED',prior='CB-935',contribution=con.get(name,'X chosen schedules/couplings; O nonuniqueness'),significance=sig.get(name,'LOW'),destination=P,note=notes[name])
print('ok')
