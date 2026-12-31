import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/';A=[S+'omega_standard_a.py',S+'omega_standard_a.out']
P='P0108 unification paper'
add('omega_standard_i','AGREES',[('anomaly-free integer charges in [-6,6]^5','17: 13 with qQ=0, four SM sign/swap variants','17: 13 with qQ=0; (1,-4,2,-3,6), (1,2,-4,-3,6) and their negatives'),('orbit census depths 1..4','fixed 1, 8:1, 24:3, 72:9, 216:27','same')],
 not_recomputed=[('2401 Lorentz norm checks (M344)','check set not specified; known historical result')],scripts=A,prior='CB-935 (anomaly polynomial, synthesis)',
 contribution='C Standard Model anomaly arithmetic, conditional on imported representations; O no native selection of generations',significance='LOW: conventional',destination=P)
add('omega_standard_ii','PREVIOUSLY VERIFIED',prior='CB-935',contribution='C commutant U(5)xU(4)^7xU(3)^16 of the native permutation representation',significance='LOW',destination=P,
 note='CB-935 replay: multiplicities [(3,16),(4,7),(5,1)], sum m^2 = 281; dimensions 11..5518811 follow (5*27^k+8)/13, verified in CB-820/CB-823.')
add('omega_standard_iii','AGREES',[('pair orbits on W2 under simultaneous A','281','281'),('support-restricted commuting dims r=0..8 (toroidal Manhattan)','5,5,5,5,5,5,38,200,281','5,5,5,5,5,5,38,200,281')],
 not_recomputed=[('normalizer identity component U(1)^5','Lie-theoretic; analytic')],scripts=A,contribution='O locality-restricted commutant is abelian up to r=5',significance='MEDIUM: exact locality obstruction to nonabelian collective symmetry for this chosen metric',destination=P)
add('omega_standard_iv','AGREES',[('fibre checks depths 1..4','18,45,126,369 (558)','558'),('base orbits / nonzero / zero','62 / 58 / 4','62 / 58 / 4'),('return cycle type','nonzero 3+3+3, zero 1+8','nonzero 3+3+3 (58), zero 1+8 (4)')],scripts=A,
 contribution='D native fibre return law; X sector assignment',significance='MEDIUM: native fibre structure; the SM fit is not selected',destination=P,note='CB-935 had listed depth-detail fibre multiplicities as not recomputed; recomputed here.')
add('omega_standard_v','AGREES',[('fibres / lifted states','174 / 47502','174 / 47502, every fibre has 3^r cycles of length 3^r'),('r=2 detail dimension and commutant dimension','72 / 594 (U6^3 x U9^6)','72 / 594, multiplicities 6 (x3), 9 (x6)')],scripts=A,
 contribution='D hierarchical fibre law; X tensor embedding',significance='MEDIUM',destination=P)
add('omega_standard_vi','PARTLY AGREES',[('anomaly census','371293 tuples, 17 solutions; cubic -18q(u+4q)(u-2q)','371293, 17')],
 not_recomputed=[('quark-doublet capacities 0,9,99,945','counting rule not defined in the record')],scripts=A,prior='CB-935 (cubic factorization)',
 contribution='C conventional anomaly arithmetic; I flourishing transfer',significance='LOW',destination=P)
add('omega_standard_vii','AGREES',[('48 projector rank profiles, broken-dimension histogram','0:8,2:4,4:16,6:8,8:8,10:4','same'),('Higgs neutral mass matrix rank 1 with mZ, mW at v=2, g,g\'=1..9','81 checks','81 exact checks')],scripts=A,
 contribution='C conventional electroweak breaking; O no vacuum selection',significance='LOW',destination=P)
print('ok')
