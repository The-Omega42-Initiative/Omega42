import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from vlib import add
S='records/cobuilder/cb938/batch_11/'
NS=[S+'omega_native_series.py',S+'omega_native_series.out']
add('omega_native_ix_checkpoint','AGREES',[('single cut positions over n=3,9,27','822','822 (replay audit {cases:822, rejected:true}; own count sum n^2+1)'),('altered prediction rejected','yes','rejected:true')],
 scripts=[S+'replay/omega_native_checkpoint/']+NS,contribution='P instrument (deterministic replay checkpoint)',significance='LOW: tooling; replay is not authentication, as the record says',destination='PenTOME pathway',note='Replay of omega_native_checkpoint.js (086124a7) from a copy.')
add('omega_native_v_structure','AGREES',[('nonlinear G(a,b)=(b,a+b+ab) mod 9 failures vs A','60/81, first (1,1)','60, first (1,1) (replay and own)'),('linear maps mod 9 / affine mod 3','6561 / 729','6561 / 729'),('commuting linear maps mod 9','81','81 (own and replay)'),('affine commuting forces t=0 (A-I invertible)','t=0','1 solution of t=At mod 27')],
 scripts=[S+'replay/omega_native_structure/']+NS,contribution='C conventional (affine reconstruction), P instrument',significance='LOW: standard reconstruction; centralizer count is a replay of the Dec6 result',destination='PenTOME pathway')
add('omega_native_vi_revision','AGREES',[('correction vectors n=3,9,27','819','819 (replay count)'),('canonical nonlinear fixture before/after','60/0','60/0'),('higher-order G=(b,a+b+a(a-1)b) mod 9','48 failures, first (2,1)','48, first (2,1) (replay and own)')],
 scripts=[S+'replay/omega_native_revision/']+NS,contribution='C finite differences, P instrument',significance='LOW: standard mixed-difference identification',destination='PenTOME pathway')
add('omega_native_vii_expand','AGREES',[('39 fixtures; Newton degree q=0 ->1 else 3','39 pass','39/39 (replay driver), own Newton degrees agree'),('x^3-x: zero mod 3, coefficients 6 at indices 2,3 mod 9 and 27','yes','replay terms [[2,0,6],[3,0,6]] at 9,27, empty at 3; own Newton [0,0,6,6]')],
 not_recomputed=[('distinguishing depth v3(diff)+1 statement','proof statement; consistent with standard fixed-divisor theory, not enumerated here')],
 scripts=[S+'replay/omega_native_expand/']+NS,contribution='C Newton interpolation, P instrument',significance='LOW',destination='PenTOME pathway',note='expand.js has no audit(); a driver written by Claude calls it.')
add('omega_native_viii_engine','AGREES',[('distinct oracle queries for full fixtures','20439','20439 (replay: 9,81,729 queries per fixture at 3,9,27 fixtures)'),('budget-4 fixture stops at BUDGET_EXHAUSTED','yes','budget PASS')],
 scripts=[S+'replay/omega_native_engine/']+NS,contribution='P instrument (incremental Newton engine)',significance='LOW',destination='PenTOME pathway')
add('omega_native_x_collective','PARTLY AGREES',[('ordered triples of the 16 subsets of four events: union associative, commutative, idempotent','4096 pass','4096 pass (own)')],
 not_recomputed=[('disk write/fsync, HMAC verification, conflict retention','Python prototype not deposited in the repository (record: upload pending)')],
 scripts=NS,contribution='P instrument (merge semantics)',significance='LOW: set union is trivially a semilattice',destination='PenTOME pathway')
add('omega_native_xi_partition','AGREES',[('24 configurations k=1..4, m in {1,2,3,6,9,27}: max load = ceil(9^k/m)','pass','pass (replay table and own check)')],
 scripts=[S+'replay/omega_native_partition/']+NS,contribution='C pigeonhole partition; I proposal (ΩCOGNITION)',significance='LOW',destination='PenTOME pathway')
print('ok')
