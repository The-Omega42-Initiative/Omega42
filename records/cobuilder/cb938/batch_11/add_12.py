import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/';C=[S+'omega_standard_c.py',S+'omega_standard_c.out'];P='P0108 unification paper'
add('omega_standard_xvi','AGREES',[('projective directions / triples / independent / dependent','13 / 286 / 234 / 52','13 / 286 / 234 / 52'),('Singer orbits on frames, free','18, free','18, free'),('C3^3 Laplacian eigenvalues','0,3,6,9 with 1,6,12,8','same')],scripts=C,prior='CB-935 (234 triples)',
 contribution='C AG(3,3) frame census (B19/CB670 overlap)',significance='LOW: known',destination='P0115 exceptional geometry')
add('omega_standard_xvii','AGREES',[('reach profiles over 234 frames','(7,23,27):39, (7,25,27):143, (7,27,27):52','same'),('Singer orbits per profile','3, 11, 4','3, 11, 4'),('polynomial basis profile at all 13 phases','7,23,27','7,23,27')],scripts=C,prior='CB-935 (3/13 average weight)',
 contribution='O fast Singer cycling gives complete-graph averaging; G F27 to AG(3,3)',significance='MEDIUM: links the F27 Singer cycle to locality; average result overlaps CB670',destination='P0115 exceptional geometry')
add('omega_standard_xviii','AGREES',[('c(d)=min(3, cyclic distance)','yes','yes'),('triangle minima h=0..12','[0,1,2,3,3,3,3,3,3,3,3,2,1]','same'),('minimizer counts','[1,3,6,10,3,3,3,3,3,3,10,6,3]','same, over 2197 configurations')],scripts=C,
 contribution='X chosen frame-overlap energy',significance='LOW',destination='P0115 exceptional geometry')
add('omega_standard_xix','AGREES',[('N-preserving group mod 9 and orbit representatives','order 24, nine listed reps','24; the nine reps cover all orbits'),('gap histogram over 729 ordered triples','0:633, 1:66, 2:18, 3:12','0:633, 1:66, 2:18, 3:12'),('curved at beta=.2 / .5','30 / 0','30 / 0')],scripts=C,
 contribution='C replay of F23/CB101; O norm is not necessary for frustration',significance='LOW',destination=P,note='Reading: free = sum of per-edge orbit minima; flat = min over independent transforms of y and z with x fixed.')
add('omega_standard_xx','AGREES',[('576 ordered (b,x,y) binding histogram','21 bins from -34 to -3 as listed','identical in every bin'),('orbit-minimized cost symmetric, distinct-orbit values in 9..17','yes','symmetric; values 9,10,11,13,14,16,17')],scripts=C,
 contribution='X contact binding in chosen cost',significance='LOW',destination=P)
add('omega_standard_xxi','AGREES',[('kernel G(r) closed form over all offsets k=2..7','8736 offsets, 0 errors','8736, 0 errors'),('cycle pseudoinverse entries (N^2-1)/(12N) - r(N-r)/(2N)','formula','max error 1.2e-14 at N=8,24')],
 not_recomputed=[('CB209 numerical results; Penrose extension','not replayed by the record itself')],scripts=C,contribution='X chosen hierarchical stiffness; C Green kernel',significance='LOW',destination=P)
add('omega_standard_xxii','AGREES',[('eigenvalue alpha 4 sin^2(pi m/N) + beta w_j by direct projection','8736 modes k=2..7, zero differences','960 modes k=2..5, max deviation 1.3e-11'),('gap at alpha=beta=1','.585786437626905','0.585786437626905 at k=2..5')],
 not_recomputed=[('k=6,7 modes','pure-Python projection cost; formula identical at k<=5')],scripts=C,contribution='X chosen product Hamiltonian',significance='LOW',destination=P)
add('omega_standard_xxiii','AGREES',[('orbit census k=1..5','2,5,14,41,122 (66429 states)','2,5,14,41,122 (omegaalpha.py)'),('eight-phase average B P1 = P','exact','max deviation 0.0 at N=24')],scripts=C+[S+'omegaalpha.out'],
 contribution='X time-averaged base coupling',significance='LOW',destination=P)
add('omega_standard_xxiv','AGREES',[('max relative curvature error theta>=.1','2.519275753565253e-7','2.519275753565253e-07'),('thresholds acos(1-eps)','.1415394733, .04472508717, .00141421368','0.1415394733, 0.04472508717, 0.00141421368')],scripts=C,
 contribution='O universal response requires q proportional to m (adopted, not derived)',significance='LOW',destination=P)
print('ok')
