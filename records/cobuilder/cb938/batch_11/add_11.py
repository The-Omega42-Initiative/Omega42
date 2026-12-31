import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/';B=[S+'omega_standard_b.py',S+'omega_standard_b.out'];P='P0108 unification paper'
add('omega_standard_ix','AGREES',[('CB676 exchange pairs k=1,2,3','81, 6561, 531441','81, 6561, 531441'),('pairs whose individual norm changes','48, 5616, 505440','48, 5616, 505440 (pairs with N(X) != N(x); the state itself changes on 72, 6480, 530712)'),('norm-sum conservation failures','0','0'),('example mod 9 (0,0),(0,1) -> (4,4),(5,6), norms 0,8 -> 7,1','yes','yes')],
 scripts=B+[S+'omega_standard_ix_readings.py',S+'omega_standard_ix_readings.out'],prior='CB-935 (invariant algebra R[N^2])',contribution='D no quadratic invariant / zero Hessian (CB-935); C replay of CB676',significance='MEDIUM: native obstruction to a quadratic energy',destination=P)
add('omega_standard_x','AGREES',[('new detail counts k=2..7','16,48,144,432,1296,3888','same'),('minimum detail eigenvalues','.0681483474218634 ... .0000011607125069435661','identical to all printed digits'),('gap ratio limit','9','8.5958 (k=1), 8.99944 (k=4), 8.9999992 (k=7)')],
 not_recomputed=[('bound h(2pi/N) <= (2pi/N)^2 sum r^2|c_r|','analytic')],scripts=B,contribution='O no uniform detail gap for fixed-range local Hamiltonians',significance='MEDIUM: clean locality obstruction',destination=P)
add('omega_standard_xi','PARTLY AGREES',[('linear interpolation gives Q_3N = Q_N/3 and is a local minimum','yes','50/50 random coarse fields (N=8)')],
 not_recomputed=[('2912 sine-mode residuals','float residuals of a JS run; analytic content checked instead')],scripts=B,contribution='C static condensation; O quotient vs geometric embedding',significance='LOW',destination=P)
add('omega_standard_xii','AGREES',[('reachable set size min(N,2t+1)','489 checks, 0 failures','489 checks (t=0..N/2), 0 failures')],not_recomputed=[('no map with f(j+3)=f(j)+1 and f(j+1)=f(j)+1','immediate: forces 3=1 mod N')],scripts=B,
 contribution='O native quotient clock and fixed-circumference clock cannot be identified',significance='MEDIUM',destination=P)
add('omega_standard_xiii','AGREES',[('fine positions N=8..648','2904','2904'),('q strobe failures / q single-step changes / p strobe failures','0 / 968 / 2904','0 / 968 / 2904')],scripts=B,prior='CB-935 (injectivity of (p,q))',
 contribution='X observer coarse-graining reconciling the two clocks',significance='LOW',destination=P)
add('omega_standard_xiv','AGREES',[('eligible counts m=0..6','40401,13467,4491,1503,519,201,201 (60783)','same, 60783'),('interval preserved and integer outputs','yes','yes')],scripts=B,
 contribution='X ternary boosts on Z[1/3]^2; O compact obstruction retained',significance='LOW',destination=P)
add('omega_standard_xv','AGREES',[('max errors M=4..1024','.0679745, .0543100, .0045341, .0040015, .0016657','0.0679745, 0.0543100, 0.0045341, 0.0040015, 0.0016657'),('covering radii','.0680943, .0544395, .0045516, .0040130, .0016791','0.0680943, 0.0544395, 0.0045516, 0.0040130, 0.0016791')],
 not_recomputed=[('irrationality of 2 log phi / log 3 and SO+(1,3) closure','analytic')],scripts=B,contribution='C Diophantine approximation; X boosts',significance='LOW',destination=P)
print('ok')
