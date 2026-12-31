import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/';X=[S+'omegaalpha.py',S+'omegaalpha.out']
add('omegaalpha_i','AGREES',[('10^5/729','137.174211...','137.17421124828533'),('relative error of 729/10^5 vs CODATA alpha','-0.1007565995%','-0.10075659954%'),('required denominator','99899.24340046','99899.24340046321'),('search b=2..13,d=1..6,n=1..15','1080; base 3 best .001007565995, base 8 second .05829578425','1080; 0.0010075659954 (3^6/10^5), 0.0582957842521 (base 8)')],
 not_recomputed=[('identification obstruction for kappa/omega0^2 and Haar detail dimension 8*9^(k-1)','analytic; read, not computed')],scripts=X,
 contribution='O obstruction to identifying alpha; I numerical coincidence',significance='MEDIUM: records that 137 is a post hoc decimal coincidence and that structural compatibility does not select alpha',destination='P0108 unification paper')
add('omegaalpha_ii','AGREES',[('A cycle counts k=1..5','2,5,14,41,122','2,5,14,41,122')],not_recomputed=[('gauge fixing and Wilson action freedom','analytic')],scripts=X,
 contribution='O no alpha from graph gauge theory; C counting',significance='LOW',destination='archive')
add('omegaalpha_iii','AGREES',[('frame orbit sizes k=1..5','8,24,72,216,648','8,24,72,216,648'),('symmetric A-invariant forms','only zero','only zero (integer search |entries|<=4)'),('anti-invariant forms multiples of [[2,1],[1,-2]]','yes','yes: (a,b,c) = t(2,1,-2)')],
 scripts=X,contribution='O metric obstruction (CB677 overlap acknowledged)',significance='LOW: known obstruction',destination='archive')
add('omegaalpha_iv','AGREES',[('n=12 max residuals beta=.1,1,4,10','7.78189e-10, .000542461, .146206886, .893254827','7.78189e-10, 0.000542461, 0.146206886, 0.893254827'),('fitted b','.0000415886782, .0350324753, .655279734, 2.153426639','4.15886782e-05, 0.0350324753, 0.655279734, 2.15342664')],
 not_recomputed=[('n=4,36,108,324 rows','not stated numerically'),('Bessel series beta^3/24','analytic')],scripts=X,contribution='O one-coupling family not closed under phase reduction',significance='LOW',destination='archive',
 note='Reading used: theta over the coarse lattice 2*pi*j/n.')
add('omegaalpha_v','AGREES',[('wrapped Gaussian pushforward K_s -> K_9s, max residual over n=4..108, s=.01,.1,1','6.661338147750939e-16','6.661338147750939e-16'),('majority map derivative at 1/2','3/2','1.5')],
 scripts=X,contribution='O no finite fixed point in the heat-kernel family',significance='LOW',destination='archive')
add('omegaalpha_vi','PARTLY AGREES',[('F(x)=N(x)^2 x commutes with A on 66429 states k=1..5','yes','66429/66429'),('allowed equivariant degrees','1 mod 4','1,5,9,13 up to 13')],
 not_recomputed=[('norm-preserving polynomial classification P Q = 1','analytic')],scripts=X,contribution='D/C classification of A-equivariant real polynomial maps',significance='LOW',destination='archive')
add('omegaalpha_vii_vortex','AGREES',[('doubling mod 9 cycles','(1,2,4,8,7,5),(3,6),(0)','same'),('quartic invariant ordered tuples a+b=c+d mod 4','64 of 256','64'),('shear conservation and inverse','2401 integer examples','2401/2401 on [-3,3]^4')],
 scripts=X,contribution='X chosen conserving interaction; I vortex sectors',significance='LOW',destination='archive')
print('ok')
