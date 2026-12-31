import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/';Z=[S+'omegazero_bank.py',S+'omegazero_bank.out'];F=[S+'omegazero_focus.py',S+'omegazero_focus.out']
add('omegazero_i_yfield','AGREES',[('actual CB602 offsets orthogonal to v=(1,-2,1,1,-2,1), rank 5','yes','yes, rank 5'),('729 ternary inputs x 26 offsets, quadratic central-difference identities','18954 exact','18954 exact')],scripts=Z,
 contribution='O blind direction of the offset bank; C finite differences',significance='MEDIUM: identifies a concrete blind direction of the historical bank',destination='PenTOME pathway')
add('omegazero_ii_encoder','AGREES',[('Pv, v.Pv, norms squared','(-2,1,1,1,-2,1), 3, 12','same'),('combined rank of two charts','6','6'),('single / dual signatures on 729 ternary vectors','713 / 729','713 / 729 (reading: integer dot products with the 26 offsets, then with the swapped chart added)')],scripts=Z,
 contribution='X chosen second chart; C linear algebra',significance='LOW',destination='PenTOME pathway')
add('omegazero_iii_xfocus','AGREES',[('nearest-grid j and scores, q=5,8,12,24,27,72,81,125, k=1..5, M=L','table in record','all 40 (j,score) entries match to 10 digits')],not_recomputed=[('lower bound cos^2(pi(M-1)/(2L))','analytic')],scripts=F,
 contribution='C Dirichlet-kernel resonance on the native period',significance='LOW',destination='PenTOME pathway')
add('omegazero_iv_multifocus','AGREES',[('k=1..5, q1,q2=1..64, four sign assignments','81920 cases, 0 mismatches','81920 cases, 0 mismatches')],scripts=F,
 contribution='C divisibility and half-orbit character',significance='LOW',destination='PenTOME pathway')
add('omegazero_v_orbit_address','AGREES',[('primitive states/orbits k=1..5','8/1,72/3,648/9,5832/27,52488/81, bad 0','same, bad 0, all addresses 0..3^(k-1)-1 occur'),('seed (2,5): d at mod 9 and mod 27','2, 5','2, 5')],scripts=F,
 contribution='D native orbit address (reuses CB576 invariant)',significance='MEDIUM: persistent ternary orbit address, operational form of CB576',destination='P0108 unification paper')
add('omegazero_vi_focus_lock','AGREES',[('primitive states k=1..5','59048','59048'),('each first coordinate a meets exactly 3^(k-1) addresses','yes','yes at every k'),('coordinate buckets','363','363')],scripts=F,
 contribution='O one scalar coordinate cannot exclude any primitive orbit (Hensel)',significance='MEDIUM: clean native observation obstruction',destination='P0108 unification paper')
add('omegazero_vii_refocus','AGREES',[('one-error syndrome decoding k=1..4','72, 2592, 75816, 2099520 tests, 0 bad','same, 0 bad'),('two-error miscorrection example mod 9 received (2,8,1,3)','decodes to rival (2,8,1,0)','(2,8,1,0)')],scripts=F,
 contribution='C distance-3 code (CB411/CB697 reuse); P focus correction',significance='LOW',destination='PenTOME pathway')
print('ok')
