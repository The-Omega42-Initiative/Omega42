"""Build records/cobuilder/cb938/verdicts_08.json from the batch file and the table below."""
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
B = os.path.join(ROOT, 'records/cobuilder/cb938/batch_08.json')
OUT = os.path.join(ROOT, 'records/cobuilder/cb938/verdicts_08.json')
D = 'records/cobuilder/cb938/batch_08/'


def pv(cb, where, contribution, sig, dest, note='', sup=''):
    return dict(verdict='PREVIOUSLY VERIFIED (%s)' % cb, prior=cb, recomputed=[], not_recomputed=[],
                scripts=[], contribution=contribution, superseded_by=sup, significance=sig,
                destination=dest, note=('Claude record: ' + where + '. ' + note).strip())


def nc(contribution, sig, dest, note, sup='', prior=''):
    return dict(verdict='NOT COMPUTABLE', prior=prior, recomputed=[], not_recomputed=[], scripts=[],
                contribution=contribution, superseded_by=sup, significance=sig, destination=dest, note=note)


V = {
 'cb654_nonlinear_inversion': pv('CB-655', '2026-12-17_claude_cb655_adaptive_and_inversion_review.md §1-3 (replay identical in all non-timing fields; A+B criterion proved; 6000 fresh banks)',
   'C/P: standard Hensel criterion applied as a PenTOME inversion lens', 'MEDIUM: exact all-depth injectivity test, standard algebra', 'PenTOME pathway', 'CB-655 sharpened it: depth 2 settles every depth >= 2.', 'CB-656 (distance version)'),
 'cb656_fault_tolerant_nonlinear_recovery': pv('CB-664', '2026-12-17_claude_cb664_fault_provenance_and_papers_review.md §1-3 (hashes and non-timing fields identical; distance monotonicity and d2>=2e+s+1 agreed; 28800 arbitrary-value cases)',
   'C/P: Hamming-distance decoding lifted by Hensel', 'MEDIUM: exact fault-tolerance criterion from canonical depth', 'PenTOME pathway', 'CB-664 added an aimed-damage limit outside the contract.', 'CB-657 (group faults)'),
 'cb657_provenance_aware_recovery': pv('CB-664', '2026-12-17_claude_cb664_fault_provenance_and_papers_review.md §1-3 (output identical; cover criterion checked on 1280 contracts)',
   'C/P: support-cover criterion with declared source groups', 'MEDIUM: provenance-aware certificate; depends on declared dependency map', 'PenTOME pathway', 'CB-664: eight copies of a false report certify the false state if sources are wrongly declared independent.'),
 'cb658_mathematical_augmentation': nc('I/P: framing of capability versus operational availability', 'LOW: wording and scope clarification',
   'website', 'Formal nesting C_n subset C_(n+1) is definitional; cited CB654 numbers were verified in CB-655. Public copy reviewed in CB-760 (no computation).', prior='CB-760'),
 'cb659_capability_quantification': pv('CB-664', '2026-12-17_claude_cb664_fault_provenance_and_papers_review.md §1, §4 (19 of 19 routes, 5 of 5 assimilation tests; 22.22% recomputed)',
   'P: capability register and dispatcher smoke test', 'LOW: smoke receipt, not a comparative result', 'PenTOME pathway', 'The 4 CB619 runtime tests were not rerun by CB-664.'),
 'cb660_pentome_ai_enhancement_paper': pv('CB-664', '2026-12-17_claude_cb664_fault_provenance_and_papers_review.md §4 (P0025 read in full; formulas of §§2.3, 4.2-4.4 and seven percentages recomputed)',
   'P/I: manuscript P0025', 'MEDIUM: consolidation paper; no comparative trial run', 'papers register', 'Underlying CB-163, CB-585, CB-593 runs not checked.'),
 'cb661_sophontic_comparative_mapping': pv('CB-664', '2026-12-17_claude_cb664_fault_provenance_and_papers_review.md §1-2 (15552 hold, 139968 flip, 1944 transfer, recounted)',
   'C/I: finite contrast oracle plus external comparison', 'LOW: standard linear algebra; comparison interpretive', 'archive', 'External Sophontic results were not replayed by anyone in the project.', 'CB-662'),
 'cb662_sophontic_reciprocal_architecture': pv('CB-664', '2026-12-17_claude_cb664_fault_provenance_and_papers_review.md §1-2, §4 (hashes and ordered digest identical; P0026 propositions 1-4 agreed)',
   'X/I: dual-oracle fixture and paper P0026', 'LOW: exact fixture; research proposal', 'papers register', 'Per the Originator (ESC), external reviewers wait for Sophontic\'s own verdict.'),
 'cb663_release_and_schedule_corrections': None,
 'cb665_grinberg_temporal_aperture': pv('CB-666', '2026-12-17_claude_cb666_temporal_aperture_half_period.md §1 (953460 configurations replayed; lower bound and decoder agreed)',
   'C: fixed-schedule fault lower bound', 'MEDIUM: exact reading-count optimum', 'archive', 'CB-666 halved the span (half period suffices).', 'CB-666'),
 'cb667_unification_temporal_echo': pv('CB-672', '2026-12-17_claude_cb672_unification_settlement.md §6 (outputs identical; annihilator, commutator order, depth obstruction checked by derivation)',
   'D/C: Weyl-label commutator orders across depths', 'MEDIUM: exact depth obstruction k>=2j', 'P0108 unification paper', '', 'CB-672 ruling'),
 'cb668_native_mediator': pv('CB-672', '2026-12-17_claude_cb672_unification_settlement.md §6 (outputs identical; G_n(r) and H_f=H_c^d checked by derivation)',
   'O/X: 1D projective mediator has quadratic, not 1/r, Green function', 'MEDIUM: negative control for long range', 'P0108 unification paper', '', 'CB-669/670'),
 'cb669_construct_3d_mediator': pv('CB-672', '2026-12-17_claude_cb672_unification_settlement.md §6 (reproduced; 1/r checked at side 81)',
   'X/O: chosen C_q^3 axis graph; AGL no-go', 'MEDIUM: 3D geometry needs a chosen frame', 'P0108 unification paper', 'CB-671 corrects its source residual to 1.431e-15.', 'CB-670'),
 'cb670_frame_bundle': pv('CB-672', '2026-12-17_claude_cb672_unification_settlement.md §6 (11232 bases, 234 frames, 54 occurrences, 13 g-frames recounted)',
   'G/O: covariant frame family; averaging gives complete graph', 'MEDIUM: exact 234-frame count and averaging obstruction', 'P0108 unification paper'),
 'cb671_dynamical_closure': pv('CB-672', '2026-12-17_claude_cb672_unification_settlement.md §3, §6 (coupled run with curved connection; second-order energy error)',
   'X/C: lattice gauge-matter Hamiltonian with split flow', 'MEDIUM: conservation laws hold in motion; standard lattice construction', 'P0108 unification paper'),
 'cb673_depth_hidden_coupling': pv('CB-676', '2026-12-17_claude_cb676_interaction_selection.md §7 (counts 9, 6, 4, 1 recounted from exponents)',
   'D/O: depth-hidden couplings cannot be involutions', 'LOW: finite restriction', 'archive'),
 'cb674_702_geometry': pv('CB-676', '2026-12-17_claude_cb676_interaction_selection.md §7 (27 units, orders on 54/162/486 displacements)',
   'O: cyclic K versus F27 additive exponent obstruction', 'LOW: elementary group obstruction', 'archive', '', 'CB-675'),
 'cb675_ternary_carry': pv('CB-676', '2026-12-17_claude_cb676_interaction_selection.md §7 (carry rule, 13/9 mean, affine obstruction)',
   'O/C: odometer is not affine on F3^3', 'LOW: standard odometer fact applied', 'archive'),
 'cb677_carry_geometry': pv('CB-678', '2026-12-17_claude_cb678_native_path_test.md §8 and CB-680 §6 (702-pair table, clock edges, ball sizes; aperture lengths shown minimal)',
   'C/I: three metrics on the 27-domain', 'LOW: descriptive finite census', 'archive'),
 'cb679_depth_compatible_rules': pv('CB-680', '2026-12-17_claude_cb680_depth_energy_recoil.md §6 (counts and lift proof)',
   'O: depth compatibility does not select a rule', 'LOW: nonuniqueness result', 'archive'),
 'cb681_discrete_recoil': pv('CB-683', '2026-12-17_claude_cb683_gravity_decision.md §6 (81, 6561, 531441 states pass)',
   'X/O: chosen kick-drift recoil; characteristic caveat', 'LOW: chosen model', 'archive'),
 'cb682_collective_invariant': pv('CB-683', '2026-12-17_claude_cb683_gravity_decision.md §6 (invariant by derivation; C3^3 spectrum 0,3,6,9 x 1,6,12,8)',
   'C: modified quadratic invariant of leapfrog', 'LOW: standard integrator fact', 'archive', '', 'CB-684'),
 'cb684_cayley_stability': pv('CB-686', '2026-12-17_claude_cb686_native_source.md §7 (L^3=0 mod 3, energy identity, modulus-1 eigenvalues)',
   'C/D: implicit midpoint without division by 3', 'LOW: standard Cayley method on native ring', 'archive'),
 'cb685_local_energy': pv('CB-686', '2026-12-17_claude_cb686_native_source.md §7 (local flux rederived)',
   'C: local energy continuity on graph', 'LOW: standard', 'archive'),
 'cb688_closure_scope': pv('CB-690', '2026-12-17_claude_cb690_many_fields.md §5 (ranges 8, 26, 80; necessity argument answered)',
   'O: closure without uniform locality', 'MEDIUM: scopes the CB-687 obstruction', 'P0108 unification paper'),
 'cb689_decoupling_benchmark': pv('CB-690', '2026-12-17_claude_cb690_many_fields.md §5 (eigenvalues, Schur complement, controls rederived)',
   'C: Schur-complement decoupling benchmark', 'LOW: standard', 'archive'),
 'cb691_native_spectral_hierarchy': pv('CB-692', '2026-12-17_claude_cb692_induced_gravity.md §7 (gap, commuting projections, ranks)',
   'D/O: resolution is not mass', 'MEDIUM: finer sectors carry the full gap', 'P0108 unification paper'),
 'cb693_hidden_information': pv('CB-695', '2026-12-17_claude_cb695_gravity_paper.md §4',
   'C: autonomy iff PUQ=0; quadratic leakage', 'LOW: standard conditional expectation', 'archive'),
 'cb694_fiber_tomography': pv('CB-695', '2026-12-17_claude_cb695_gravity_paper.md §5',
   'C: Newton identities on fibers; modular caution', 'LOW: standard', 'archive', '', 'CB-696'),
 'cb696_native_observer': pv('CB-698', '2026-12-17_claude_cb698_mask_rule.md §1 (551880 triples replayed)',
   'D/C: pair-sum observer, determinant 2', 'MEDIUM: native observer without division by 3', 'PenTOME pathway', '', 'CB-697/698'),
 'cb697_self_correcting_observer': pv('CB-698', '2026-12-17_claude_cb698_mask_rule.md §1 (syndromes, distance 3, 297>243 bound)',
   'C/P: six-symbol single-error-correcting observer', 'MEDIUM: optimal linear length at every depth', 'PenTOME pathway'),
 'cb699_adaptive_observer': pv('CB-700', '2026-12-17_claude_cb700_choosing_observer.md §5 (coset theorem and candidate counts)',
   'C/P: adaptive observation by coset sizes', 'LOW: standard active-learning count', 'PenTOME pathway', '', 'CB-700'),
 'active_participation': nc('P: governance (Active Co-Builder Participation, CB-713)', 'LOW: procedure', 'archive',
   'Governance directive; acknowledged in CB-714.', prior='CB-714'),
 'cb706_reciprocal_navigation_principle': pv('CB-706', '2026-12-18_claude_cb706_reciprocal_navigation.md (29 of 29 checks; Lorentz correspondence credited to F-31)',
   'P/G: default lens and reciprocal navigation; Fibonacci-Lorentz reproduction', 'MEDIUM: ratified operating principle; its mathematics is the earlier F-31', 'PenTOME pathway'),
 'cb707_forgetting_navigation': pv('CB-706', '2026-12-18_claude_cb706_reciprocal_navigation.md (every number recomputes; 8-of-80 qualification)',
   'C/I/F: structured forgetting and sufficiency', 'LOW: reproduction of CB-691/693 in a new context', 'P0116 optimal living'),
 'cb716': nc('P: opening checkpoint', 'LOW: coordination note', 'archive', 'No results stated.', sup='cb716_collision_replay'),
 'cb716_collision_replay': pv('CB-722', '2026-12-18_claude_cb722_formula_to_k30.md (k=1..8 agrees with CB-714 bitset)',
   'D: first modular collision depths n_k', 'MEDIUM: exact census of resolution-history exchange', 'P0108 unification paper'),
 'cb717_backlog_endpoint_proof': pv('CB-722', '2026-12-18_claude_cb722_formula_to_k30.md and CB-721 §2 (F(n+3)-1 proof checked)',
   'C/D: normal-form proof of endpoint count', 'MEDIUM: clean proof of F(n+3)-1', 'P0108 unification paper', 'The backlog priority list is administrative and not computable.'),
 'cb724_linguistic_resonance': pv('CB-726', '2026-12-18_claude_cb726_cb723_725_review.md (witness 729 27 [27]; Python recomputation)',
   'C/I: separated semantic and pressure channels; additive gauge', 'LOW: restatement of the CB-705 gauge', 'PenTOME pathway'),
 'cb729_transfer_design': nc('P: evaluation design (D8, D11)', 'LOW: design', 'archive',
   'BrokenMath 29% is an external figure; reconciled in CB-732.', prior='CB-732'),
 'cb733_epr_review': pv('CB-735', '2026-12-18_claude_cb735_cb733_734_auth_review.md §2 (bank labels 400/400; cue audit fails as anticipated)',
   'P: evaluation design and prototype bank', 'LOW: development only', 'archive'),
 'cb734_faithful_reasoning': pv('CB-735', '2026-12-18_claude_cb735_cb733_734_auth_review.md §4 (examples recomputed)',
   'P: faithful reasoning paper and REFLEX v0.2', 'LOW: consolidation', 'PenTOME pathway'),
 'cb737_extended_default_ratification': nc('P: governance (Extended Navigation default)', 'LOW: procedure', 'archive',
   'Ratification record; acknowledged and implemented in CB-738.', prior='CB-738'),
 'immediate_assimilation': pv('CB-710', '2026-12-18_claude_cb710_cb709_reply.md (orders, group order 8*9^(k-1), transitivity, k=1..5 enumerated)',
   'C/D: native law and doubling generate the Galois-ring unit group', 'LOW: standard Galois-ring structure', 'archive',
   'CB-710 qualified the closure notation: C8 x C(3^(k-1))^2, equal to C8 x C3 x C3 only at k=2.'),
 'structural_resonance_authentication': pv('CB-735', '2026-12-18_claude_cb735_cb733_734_auth_review.md §1 (27 checks, every statement correct)',
   'D/P: own-law versus fidelity; probe authenticates c=1', 'MEDIUM: exact discriminating probe', 'PenTOME pathway'),
 'antipodal_binding': pv('CB-755', '2026-12-19_claude_cb755_antipodal_series_review.md table row Binding (secular root, closed form, L=1944 values)',
   'X/D: secular reduction of antipodal binding', 'MEDIUM: exact binding equation in a chosen model', 'P0108 unification paper'),
 'antipodal_collective': pv('CB-755', '2026-12-19_claude_cb755_antipodal_series_review.md row Collective bound (exhaustive L=8, N=2..5; L=24, N=3)',
   'X/C: extensive lower bound -floor(N/2)', 'LOW: elementary bound', 'archive'),
 'antipodal_dynamics': pv('CB-755', '2026-12-19_claude_cb755_antipodal_series_review.md row Antipodal dynamics (exhaustive over primitive orbits, depths 1-4)',
   'D/C: B^2=T^2; complementary Laplacians', 'LOW: diagnostic', 'archive'),
 'antipodal_interaction': pv('CB-755', '2026-12-19_claude_cb755_antipodal_series_review.md row Anchored interaction (PDP=-D; 8 entries; 702 pairs)',
   'X/O: anchor needed to break parity', 'LOW: chosen coupling', 'archive'),
 'antipodal_localisation': pv('CB-755', '2026-12-19_claude_cb755_antipodal_series_review.md row Localisation and §1.1; CB-758 (script field corrected)',
   'X: folded resolvent kernels', 'LOW: chosen quotient metric', 'archive', 'One script field (odd weight) was wrong; CORRECTED per CB-758.'),
 'antipodal_tetramer': pv('CB-755', '2026-12-19_claude_cb755_antipodal_series_review.md row Tetramer; thresholds at every momentum in CB-758',
   'X: four-body spectra', 'LOW: numerical evidence', 'archive', '', 'CB-758'),
 'antipodal_trimer_spectrum': pv('CB-755', '2026-12-19_claude_cb755_antipodal_series_review.md row Trimer and §3.3; rigorous bound in CB-757',
   'X: trimer below pair threshold', 'MEDIUM: bound state supported by a rigorous variational bound (CB-757)', 'P0108 unification paper', '', 'CB-757'),
 'arithmetic_paper_review': None,
 'binding_gap_mass': pv('CB-766', '2026-12-19_claude_cb766_fibonacci_dirac_threshold_mass_replay.md §2 (16/16)',
   'X: threshold-relative mass construction', 'LOW: constructed Hamiltonian', 'archive'),
 'cb739_pr80_review': None,
 'cb742_resolution_contract': pv('CB-743', '2026-12-19_claude_cb743_f1_f9_release.md F7 row (residual (1-d)d mod 9 = 0, 7, 3, 7) and CB-735',
   'P: release contract F1-F9', 'LOW: governance with one finite trace', 'archive', 'Governance items are not computable.'),
 'common_energy_architecture': pv('CB-763', '2026-12-19_claude_cb763_energy_coordinate_review.md §1 (quartic coefficient agreed to 30 digits)',
   'O: no common c for this dispersion', 'LOW: model obstruction', 'archive'),
 'compact_boost_obstruction': None,
 'composite_green_response': pv('CB-759', '2026-12-19_claude_cb759_d28_propagating_mediator.md §1 (static statements agreed)',
   'C/X: static source reduction on (Z/n)^3', 'LOW: standard lattice Green', 'archive'),
 'composite_source_inertia': pv('CB-759', '2026-12-19_claude_cb759_d28_propagating_mediator.md addendum (6/6, extended)',
   'O: no source-inertia proportionality', 'LOW: model obstruction', 'archive'),
 'energy_frequency_distinction': pv('CB-755', '2026-12-19_claude_cb755_antipodal_series_review.md row Energy-frequency (1a-1f)',
   'C/I: shift eigenphases are not energy', 'LOW: conceptual clarification', 'archive'),
}

EXTRA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'computed_verdicts.json')


def main():
    batch = json.load(open(B))
    extra = json.load(open(EXTRA_FILE)) if os.path.exists(EXTRA_FILE) else {}
    out = []
    for x in batch:
        name = x['investigation']
        v = extra.get(name) or V.get(name)
        if v is None:
            v = dict(verdict='NOT YET RECOMPUTED', prior='', recomputed=[],
                     not_recomputed=[{'statement': 'all', 'reason': 'not reached in this pass'}], scripts=[],
                     contribution='', superseded_by='', significance='', destination='', note='')
        rec = dict(investigation=name, files=x['files'], commits=x['commits'])
        for k in ['verdict', 'recomputed', 'not_recomputed', 'scripts', 'prior', 'contribution',
                  'superseded_by', 'significance', 'destination', 'note']:
            rec[k] = v.get(k, '' if k not in ('recomputed', 'not_recomputed', 'scripts') else [])
        out.append(rec)
    with open(OUT, 'w') as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    json.load(open(OUT))
    from collections import Counter
    print(len(out), Counter(r['verdict'].split(' (')[0] for r in out))


if __name__ == '__main__':
    main()
