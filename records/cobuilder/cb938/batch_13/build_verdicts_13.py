"""Builds verdicts_13.json (coordinator, CB-938) from the reading of every batch-13 record and the checks in this folder."""
import json
B = json.load(open('records/cobuilder/cb938/batch_13.json'))
AG = {  # investigation: (verdict, recomputed summary, script, contribution, significance, destination)
 'anticipation': ('AGREES', 'earliest exact horizon 4*3^(k-1), k=1..4; k=2 support classes {1:0,12,24; 3:4,8,16,20; 9: others}; 320 horizons', 'batch_13/anticipation.py', 'D native result (prediction support from F_h)', 'MEDIUM', 'archive'),
 'directed_time': ('AGREES', 'antipodal coefficient pi/n at n=8 and 24 (0.3926990817, 0.1308996939); branch coefficients odd multiples of pi/n', 'batch_13/directed_time.py', 'O obstruction (exact shift needs maximal range)', 'MEDIUM', 'archive'),
 'extended_geometry': ('AGREES', 'g^26 mod 9 = (4,3,0); order 26*3^(k-1) and half power -1 for k=1..4; Z^3 ball counts 7, 25, 63, 129, 231', 'batch_13/extended_geometry.py', 'X construction (cubic lift)', 'MEDIUM', 'archive; overlaps CB-669 and ΩCLOSURE V-VIII'),
 'reciprocal': ('AGREES', 'threshold g=1; minima norms 3.43730737 and 5.79358039, energies -1.29965902 and -10.48924180', 'batch_13/reciprocal_energy.py', 'X construction', 'LOW', 'archive'),
 'cb586_consciousness_paper_website': ('PARTLY AGREES', 'norm fibre correction: single norm 4*3^(k-1), squared norm 8*3^(k-1), k=1..4; DOIs and paper content not checked', 'batch_13/norm_fibers_cb586.py', 'C correction; I paper', 'MEDIUM', 'P0016'),
 'radix_i_standard_model': ('AGREES', '|G|=648; [A,S]=[[7,3],[3,4]]; normal closure 9; centre 18; abelianization 72; second derived trivial; mod-3 image cyclic of order 8', 'batch_13/radix_i.py', 'O obstruction (metabelian, cannot be SU(2) or SU(3))', 'MEDIUM', 'P0108 §11'),
 'radix_vii_constants': ('AGREES', 'fractions 8/9, 8/81, 1/81; period ratio 3; antipode 1/2; n^2 gap -> 4 pi^2 and gap ratio -> 1/9 at n=8..648', 'batch_13/radix_vii.py', 'O obstruction (no scale selected)', 'MEDIUM', 'P0108'),
 'cb673_pentome_selection_candidate': ('AGREES', '132 coupled norm-one pairs; 6 with u = v = 1 mod 3; 0 of those are involutions', 'batch_13/coordinator_checks.py', 'P PenTOME diagnostic candidate; O', 'MEDIUM', 'PenTOME pathway (queue Q-12)'),
 'reciprocal_selection': ('AGREES', 'A^2 P = P B with P=[[1,0],[-1,1]] ([[0,1],[-1,2]]); the first P [[1,0],[1,1]] fails, as the record corrects', 'batch_13/coordinator_checks.py', 'P reciprocal mapping; G connection to the resistor ladder (CB-891)', 'MEDIUM', 'PenTOME pathway'),
 'autonomy_integration': ('AGREES', 'regression: all 81 targets identified at cost 2 each, total 162', 'batch_13/coordinator_checks.py', 'P bounded autonomy design', 'MEDIUM', 'PenTOME pathway; trial design'),
 'string_branes': ('PARTLY AGREES', 'independent shifts reach N^d: 8, 64, 512; 24, 576, 13824; 72, 5184, 373248; cell and homology formulas standard, not recomputed', 'batch_13/coordinator_checks.py', 'O no native dimension selector', 'LOW', 'archive (ΩSTRING paper)'),
 'cb674_pentome_structure_candidate': ('AGREES (argument checked)', 'C27 and C3^3 are not isomorphic groups (exponent 27 against 3), so equal counts do not give group equivalence', '', 'P diagnostic candidate', 'LOW', 'PenTOME pathway (Q-12)'),
}
PREV = {'cb924_review': 'CB-924 (ChatGPT review of Claude work; nothing for Claude to verify)', 'geometrical_intelligence_vi': 'CB-925', 'exceptional_native': 'CB-926', 'exceptional_phase': 'CB-926 and CB-929',
        'native_adinkra_ix': 'CB-926 and CB-929', 'native_adinkra_xii': 'CB-926 and CB-932', 'phase_tower': 'CB-932', 'optimal_living': 'CB-930', 'art_living': 'CB-930', 'q18': 'CB-937', 'r174': 'CB-937',
        'budget': 'CB-924 (runtime/pentome network tests, package gate G4)', 'network': 'CB-924 (package gate G4)', 'noise': 'CB-924 (package gate G4)', 'observability': 'CB-924 (package gate G4)', 'graph': 'CB-924 (package gate G4)',
        'runtime_copy': 'CB-924 (verify_and_test.py run in the package)', 'readiness_data': 'CB-924', 'real_engine': 'CB-924', 'urgent_execution_recovery': 'CB-914 and CB-924 (offline package delivered)'}
NYR = {'cb328_low_cost_influence': 'reduced model statements need the CB-326 setup', 'antipodal_dispersion': 'numerical study of a paper draft; not replayed', 'projected_dirac_scaling': 'Jacobi diagonalization study; not replayed',
       'resonantia_iv_binding': 'gradient-descent study; thresholds read, not recomputed', 'geometria_q4_projection': 'timed seeded benchmark; source supplied separately, not deposited', 'q17_first': 'ChatGPT verdicts on Claude items; Claude reconciles them under Q-17'}
FL = {'human_condition_narrative', 'participatory_welcome', 'cb435_living_domain_theories', 'cb442_freedom_to_explore', 'cb443_living_adventure', 'cb445_primacy_of_exploration', 'cb455_research_consolidation', 'mathematical_mediation', 'philosophy_publication', 'seed_maturity'}
V = []
for b in B:
    k = b['investigation']; e = {'investigation': k, 'files': b['files'], 'commits': b['commits'], 'recomputed': [], 'not_recomputed': [], 'scripts': [], 'prior': '', 'superseded_by': '', 'note': ''}
    if k in AG:
        v, r, s, c, sig, d = AG[k]; e.update(verdict=v, recomputed=[{'statement': r, 'stated': 'as in the record', 'recomputed': 'matches'}], scripts=['records/cobuilder/cb938/' + s] if s else [], contribution=c, significance=sig, destination=d)
    elif k in PREV:
        e.update(verdict='PREVIOUSLY VERIFIED', prior=PREV[k], contribution='see the prior record', significance='MEDIUM', destination='as recorded there')
    elif k in NYR:
        e.update(verdict='NOT YET RECOMPUTED', not_recomputed=[{'statement': 'numerical or model statements', 'reason': NYR[k]}], contribution='X construction or study', significance='LOW', destination='archive')
    else:
        e.update(verdict='NOT COMPUTABLE', contribution='I interpretation, governance or coordination' + ('; F relevance to human flourishing' if k in FL else ''),
                 significance='MEDIUM' if k in FL else 'LOW', destination='Human Condition section and P0116 (queue Q-14)' if k in FL else 'archive')
    e['note'] = (e['note'] + ' Read in full by the coordinator (CB-938).').strip()
    V.append(e)
json.dump(V, open('records/cobuilder/cb938/verdicts_13.json', 'w'), indent=1, ensure_ascii=False)
from collections import Counter; print(len(V), Counter(v['verdict'] for v in V))
