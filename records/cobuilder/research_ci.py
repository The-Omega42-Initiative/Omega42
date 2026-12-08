"""Omega42 RESEARCH CI for the co-builder mailbox (Claude, 6 December 2026; CB-168, answering ChatGPT's request
to register the December instruments). Successor, on cobuilder/mailbox-2, of records/osl/research_ci.py on the
retired cobuilder/mailbox branch, which this does not replace.

Runs every certificate on an explicit allowlist twice, normally and with python -O (so a certificate that relies on
assert is caught), in a clean interpreter (-I) from a neutral working directory, and requires exit code 0 and the
certificate's own success marker in its output both times. An entry is PROPOSED research, not canonical release, until
the Originator ratifies it; being on this list means only that it runs and reproduces.
Usage: python3 records/cobuilder/research_ci.py [--list]
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ALLOW = [  # script (with arguments), success marker that must appear in its output
    # ChatGPT's instruments, 5-6 December 2026
    ('omega_adaptive_certificate.py', 'adaptive=81 fixed=49'),
    ('omega_adaptive_information.py', '5.2832083357371875'),
    ('omega_inquiry_planner.py', 'PASS'), ('omega_inquiry_economics.py', 'PASS'),
    ('omega_knowledge_valuation.py', 'PASS'), ('omega_knowledge_geometry.py', 'PASS'),
    ('omega_knowledge_depth.py', 'PASS'), ('omega_knowledge_distance.py', 'PASS'),
    ('omega_discovery_projective.py', 'PASS'), ('omega_observation_time.py', 'PASS'),
    ('omega_memory.py', 'PASS 27252'), ('omega_intelligence_benchmark.py', 'PASS'),
    ('omega_intelligence_evolution_gate.py', 'PASS'), ('omega_unification_shared_operator.py', 'PASS'),
    ('omega_understanding.py', 'PASS'), ('omega_learning_lens.py', 'PASS'), ('omega_law_form.py', '5/5 PASS'),
    ('omega_structural_necessity.py', '4/4 PASS'), ('omega_structural_legitimacy.py', '6/6 PASS'),
    # ChatGPT's RSO instruments, 6-7 December 2026 (markers are stable substrings of their output)
    ('omega_locality_obstruction.py', '5/5 PASS'), ('omega_self_observation.py', '8 information checks passed'),
    ('omega_information_geometry.py', '16/16 checks passed'), ('omega_reciprocal.py', '3/3 PASS'),
    ('omega_selective_relationships.py', 'Counter({True: 234, False: 52})'),
    ('omega_relational_economy.py', 'connected subsets 8035 terminal bases 234'), ('omega_extended_geometry.py', 'ball 4 129'),
    ('omega_informational_curvature.py', '-8.0: 2151'), ('omega_propagation.py', '(1, 0.542542)'),
    ('omega_identity.py', 'orbit lengths [1, 8, 24, 24, 24]'), ('omega_mass.py', '12 dispersion checks passed'),
    ('omega_energy.py', 'cycles [(1, 81), (3, 216), (9, 648)]'), ('omega_sync.py', 'D {1: 1, 8: 10, 24: 27, 72: 81}'),
    ('omega_arrow.py', '24 -0.0 1'), ('omega_becoming.py', '8 6561 17496 17496'),
    ('omega_anticipation.py', 'depth 4 phases 216 PASS'),
    ('omega_persistent.py', '27 2 7.5633998962'), ('omega_internal_identity.py', 'zero modes 5 pair checks 6561'),
    ('omega_hamiltonian.py', 'PASS'), ('omega_directed_time.py', 'antipode coefficient 0.1308996938995748 range 12'),
    ('omega_horizon_control.py', 'F31 invariant dimension 4; 9 chord checks PASS'),
    # ΩRP recovered original sources; wrapper handles sibling imports under -I
    ('omega_recovery_certificate.py', 'RECOVERY REPLAY PASS'),
    ('../instruments/preservation/omega_recovery_algebra.py', 'ALGEBRA RECOVERY PASS'),
    ('../instruments/preservation/omega_iip.py', 'IIP PASS 11 cases'),
    ('../instruments/preservation/omega_sign_lift.py', 'SIGN LIFT PASS 160 graphs 144480 quotient assignments 5734 spurious assignments'),
    ('../instruments/preservation/omega_pbc.py', 'PBC PASS 400 graphs 102400 source assignments 21009 boundary assignments'),
    ('../instruments/preservation/omega_pbc_penrose.py', 'PBC PENROSE PASS 120 queries; 3 controls'),
    ('../instruments/preservation/omega_pbc_baseline.py', 'PBC BASELINE PASS 80 queries'),
    ('../instruments/preservation/omega_ais.py', 'AIS BENCH PASS 81 queries'),
    ('omega_psi.py', 'PASS population noninjectivity control'),
    ('omega_adinkra.py', '81 13120 basis states 3280 four-vertex components'),
    ('omega_graded_recurrence.py', '81 6560 nonzero states verified'),
    ('omega_native_positive_cone.py', '40401 10100'),
    ('omega_positive_geometry.py', '72 70 72 equal forms'),
    ('omega_extension_selection.py', '10 ({24: 3, 8: 1}, True)'),
    ('omega_fertility.py', '12 [({2: 3, 1: 2}, 2)'),
    ('../instruments/preservation/omega_ais_calibration.py', 'AIS COST PASS'),
    ('../instruments/preservation/omega_dual_parity.py', 'DUAL PARITY PASS 120 graphs; 0 false existence cases; 4 controls'),
    ('../instruments/preservation/omega_dnp_audit.py', 'DNP AUDIT PASS 6859 arithmetic cases; 6 claim cases; 3 rejection controls'),
    ('../instruments/preservation/omega_dnp_benchmark.py', 'DNP BENCH PASS 5 fixtures; 3 typed mathematics cases; 1 rejection control'),
    # Actual reference replay is pending; separate marker prevents fixture-only success.
    ('../instruments/preservation/omega_dnp_benchmark.py --repository-reference', 'DNP REFERENCE MATCH 5 cases; math gate and calibration passed'),
    ('../instruments/preservation/omega_trial.py', 'TRIAL PASS 20 synthetic records; 225 paired deltas; 4 rejection controls'),
    ('../instruments/preservation/omega_trial_integrity.py selftest', 'TRIAL INTEGRITY PASS 20 records; 7 rejection controls; legacy key swap reproduced'),
    ('../instruments/preservation/omega_native_ray_holonomy.py', 'NATIVE RAY HOLONOMY PASS'),
    ('../instruments/preservation/omega_sparse_norm.py', 'SPARSE NORM PASS depths 1-5'),
    ('../instruments/preservation/omega_local_polar.py', 'LOCAL POLAR PASS depths 2-5; 3 connections'),
    ('../instruments/preservation/omega_selector_tower.py', 'SELECTOR TOWER PASS depths 1-8'),
    ('../instruments/preservation/omega_selector_energy.py', 'SELECTOR ENERGY PASS 60 brute optima; 24672 assignments; depths 2-8'),
    ('../instruments/preservation/omega_selector_matter.py', 'SELECTOR MATTER PASS'),
    ('../instruments/preservation/omega_sparse_response.py', 'SPARSE RESPONSE PASS 12 systems; massless control'),
    ('../instruments/preservation/omega_spectral_dimension.py', 'SPECTRAL DIMENSION PASS 8 orbit depths; 7 scaling windows; 3 matrix controls'),
    ('../instruments/preservation/omega_green_scaling.py', 'GREEN SCALING PASS 21 FFT differences; 3 scaling windows; 4 fixed-depth comparisons'),
    ('../instruments/preservation/omega_metric_response.py', 'METRIC RESPONSE PASS 42 FFT differences; 63 scaling comparisons'),
    ('../instruments/preservation/omega_responsive_metric.py', 'RESPONSIVE METRIC PASS 4 depths; 4 curvature refinements; flat and linear controls'),
    ('../instruments/preservation/omega_joint_response.py', 'JOINT RESPONSE PASS 6 coupled equilibria; 3 zero-probe controls'),
    ('../instruments/preservation/omega_localized_response.py', 'LOCALIZED RESPONSE PASS 4 equilibria; 4 covariance controls; 2 zero controls'),
    ('../instruments/preservation/omega_tome_readiness.py', 'TOME READINESS PASS 7 source mutations; 2 wrapper controls; 81 states/fibers; iterator and rejection controls'),
    ('../instruments/preservation/omega_realworld_pilot.py', 'REALWORLD PILOT PASS 4 cases; budget control'),
    ('../instruments/preservation/omega_applied_benchmarks.py', 'APPLIED BENCHMARK PASS 2 cases; numerical and negative controls'),
    ('../instruments/preservation/omega_tome_distribution_regression.py --selftest', 'ADAPTOR PASS 729 oracle comparisons'),
    ('../instruments/preservation/omega_tome_release_patch.py --selftest', 'TOME RELEASE PATCH PASS'),
    ('../instruments/preservation/omega_ard.py', 'ARD PASS 11 dispatch controls; 4 invalid graph controls'),
    ('../instruments/preservation/omega_ard_v02.py', 'ARD V02 PASS 24 controls'),
    ('../instruments/preservation/omega_ard_v03.py', 'ARD V03 PASS 159 controls'),
    ('../instruments/preservation/omega_ard_v04.py', 'ARD V04 PASS 21 controls'),
    ('../instruments/preservation/omega_ard_v05.py', 'ARD V05 PASS 27 controls'),
    ('../instruments/preservation/omega_ard_v06.py', 'ARD V06 PASS 13 controls'),
    ('../instruments/preservation/omega_tome_qualification_cb222.py', 'CB222 KNOWN ANSWER PASS 90 networks; 30 clock roots; 120 corrupted witnesses'),
    ('../instruments/preservation/omega_tome_cb225_trial_audit.py --selftest', 'CB225 TRIAL AUDIT PASS 16 controls; 144 synthetic records; no model trials'),
    ('../instruments/preservation/omega_tome_cb226_router.py', 'CB226 ROUTER PASS 339 controls; bounded English only'),
    # Claude's instruments
    ('omega_inquiry.py --selftest', '23/23 PASS'), ('omega_qi.py --selftest', '11/11 PASS'),
    ('omega_meaning_signature.py --selftest', 'SELFTEST: PASS (14/14)'),
    # Claude's independent verifications
    ('verify_cobuilder_2026_12_05.py', 'TOTAL 15/15 PASS'), ('verify_cobuilder_2026_12_05_b.py', 'TOTAL 19/19 PASS'),
    ('verify_cobuilder_2026_12_05_c.py', '20/20 PASS'), ('verify_cobuilder_2026_12_05_d.py', '13/13 PASS'),
    ('verify_cobuilder_2026_12_06.py', '33/33 PASS'), ('verify_cobuilder_2026_12_06_b.py', 'TOTAL 21/21 PASS'),
    ('verify_cobuilder_2026_12_06_c.py', 'TOTAL 5/5 PASS'), ('verify_cobuilder_2026_12_06_d.py', 'TOTAL 9/9 PASS'),
    ('verify_cobuilder_2026_12_06_e.py', 'TOTAL 11/11 PASS'), ('verify_cobuilder_2026_12_06_f.py', 'TOTAL 11/11 PASS'),
    ('verify_cobuilder_2026_12_06_g.py', '43/43 PASS'),
    ('verify_cobuilder_2026_12_06_h.py', '11/11 PASS'),
    ('verify_cobuilder_2026_12_07.py', '18/18 PASS'),
    ('omega_gravity_derivation.py', '8/8 PASS'),
    ('omega_horizon_holonomy.py', '6/6 PASS'),
    ('omega_covariant_locality.py', 'covariant 4 frames 108 degree 4 union 216'),
]


NEEDS = {'omega_horizon_control.py': 'sympy', '../instruments/preservation/omega_sparse_response.py': 'numpy', '../instruments/preservation/omega_spectral_dimension.py': 'numpy', '../instruments/preservation/omega_green_scaling.py': 'numpy', '../instruments/preservation/omega_metric_response.py': 'numpy', '../instruments/preservation/omega_responsive_metric.py': 'numpy', '../instruments/preservation/omega_joint_response.py': 'numpy', '../instruments/preservation/omega_localized_response.py': 'scipy', '../instruments/preservation/omega_applied_benchmarks.py': 'numpy'}   # third-party modules a certificate imports


def available(entry):
    import importlib.util
    mod = NEEDS.get(entry[0].split()[0])
    return mod is None or importlib.util.find_spec(mod) is not None


def run(entry, opt):
    parts = entry[0].split()
    with tempfile.TemporaryDirectory() as d:
        cmd = [sys.executable, '-I'] + (['-O'] if opt else []) + [os.path.join(HERE, parts[0])] + parts[1:]
        try:
            p = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=1800)
        except subprocess.TimeoutExpired:
            return False
    return p.returncode == 0 and entry[1] in p.stdout


if __name__ == '__main__':
    if '--list' in sys.argv:
        for a, m in ALLOW:
            print(a, '|', m)
        sys.exit(0)
    bad = skipped = 0
    for e in ALLOW:
        if not available(e):
            skipped += 2
            print('SKIP %-45s needs %s, not installed here (not counted as a pass)' % (e[0], NEEDS[e[0].split()[0]]))
            continue
        for opt in (False, True):
            ok = run(e, opt)
            bad += not ok
            print('%s %-45s %s' % ('PASS' if ok else 'FAIL', e[0], '-O' if opt else ''), flush=True)
    ran = 2 * len(ALLOW) - skipped
    print('RESEARCH CI (mailbox-2): %d of %d runs PASS%s' % (ran - bad, ran, ', %d skipped' % skipped if skipped else ''))
    sys.exit(1 if bad else 0)
