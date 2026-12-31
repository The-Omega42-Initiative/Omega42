import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/';E=[S+'omegaenergy.py',S+'omegaenergy.out']
add('omegaenergy_i','AGREES',[('intertwiner dimension I_k k=1..8','5,35,299,2669,23993,215903,1943087,17487737','orbit census k=1..6 and (13*9^k+24k+19)/32 k=1..8 identical')],
 not_recomputed=[('embedding J and Hamiltonian transfer formulas','analytic standard two-level results')],scripts=E,contribution='C gcd intertwiner count between doubling and Fibonacci cycles; O no energy gain',significance='LOW',destination='archive')
add('omegaenergy_ii','AGREES',[('accessible spectral rank','(9^k+3)/4','3,21,183,1641,14763 at k=1..5 (sum over distinct D eigenvalues of A multiplicities)'),('phases k=1..8','26240','26240')],
 not_recomputed=[('survival formulas sin^2(pi sqrt(r/4)/2), r/4 overlaps','analytic')],scripts=E,contribution='C Fourier sectors on native cycles',significance='LOW',destination='archive')
add('omegaenergy_ix_observer','AGREES',[('pair checks L=8,24,72,216','52480','52480 = sum L^2')],not_recomputed=[('invariance of f(j-o) and Fourier attenuation','analytic, standard')],scripts=E,
 contribution='C relational frame; I observer interpretation',significance='LOW',destination='P0116 optimal living')
add('omegaenergy_vii','AGREES',[('k=1 ratio torus/ring gap','0.5/(1-cos pi/4) = 1.7071','1.707106781'),('k=2 ratio','7.3369','7.336935068'),('k=1 helical chord gap','0.6464466 (min of shared 1 and odd)','0.6464466094')],
 scripts=E,contribution='X chosen graphs; C spectral gaps',significance='LOW',destination='archive')
add('omegaenergy_viii','AGREES',[('k=2 w*, gap, ratio','.3178372452, .3410813774, 10.0099676751','0.3178372452, 0.3410813774, 10.0099676751'),('k=6 ratio','15.9985376362','15.9985376362'),('Fourier indices k=1..6','2906','2906')],
 scripts=E,contribution='X chosen coupling; C optimization',significance='LOW',destination='archive')
add('omegaenergy_x','PARTLY AGREES',[('detuned Rabi probability formula','g^2/(g^2+d^2/4) sin^2(t sqrt(g^2+d^2/4))','residual 5.6e-17 vs exact 2x2 evolution on 18 cases')],
 not_recomputed=[('64 charge transitions, 505 normalization cases','case sets not specified'),('mutual information formula','standard; not computed')],scripts=E,contribution='C two-level exchange; I observer register',significance='LOW',destination='P0116 optimal living')
add('omegaenergy_xi_navigator','AGREES',[('V(4)=max(1/4,1-2c), threshold c=3/8','yes','Bellman recursion equals max(1/4,1-2c) at 1001 costs; crossover 3/8')],scripts=E,
 contribution='C decision theory; I Navigator as observer',significance='LOW',destination='P0116 optimal living')
add('omegaenergy_xii_recursive','AGREES',[('pair count over n=4,12,36,108,324','118096','118096'),('n=4 candidates h=0,1,2','1,3,4','1,3,4')],scripts=E,
 contribution='C calibration drift bound',significance='LOW',destination='PenTOME pathway')
add('omegaenergy_xiii_coherence','AGREES',[('exhaustive best eta n=3,4,5,6,8,9','0.82934462, 1, 0.81726916, 0.82934462, 0.85355339, 0.81263022','identical to 15 digits; formula (sin(pi/4)/(m sin(pi/4m)))^2 matches')],scripts=E,
 contribution='C phase quantization bound',significance='LOW',destination='archive')
add('omegaenergy_xiv_network','PARTLY AGREES',[('ring IPR / adaptive t=1,3,5','.41819,.16153,.11623 / .19364,.23628,.15306','0.418188,0.161529,0.11623 / 0.193645,0.236285,0.153063 (exact Fourier)'),('10x15 torus','.61241,.07197,.04233 / .05169,.09690,.06106','0.612415,0.071966,0.042335 / 0.051693,0.096903,0.061064'),('helical +37','.61240,.07371,.07833 / .05173,.09986,.19504','0.612398,0.073712,0.078334 / 0.051729,0.099865,0.195043')],
 not_recomputed=[('Penrose N=2 patch results (150 vertices, 275 edges)','needs the CB487 pentagrid reconstruction; not redone in this pass')],scripts=[S+'omegaenergy_xiv.py',S+'omegaenergy_xiv.out'],
 contribution='X chosen graphs; P pilot benchmark',significance='LOW: pilot with confounds stated by the author',destination='archive',note='RK4 values agree with exact evolution to 6 decimals.')
print('ok')
