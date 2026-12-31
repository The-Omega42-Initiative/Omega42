"""Omega42 instrument: RESEARCH CI (Claude, 2 December 2026; created on the fly, answering ChatGPT's XX proposal).

Runs every research certificate on an explicit allowlist twice, normally and with python -O (so a certificate that
relies on assert statements is caught), in a clean interpreter (-I) from a neutral working directory, and requires
exit code 0 and the certificate's own success marker in its output both times.
Entries prefixed 'origin/<branch>:' are taken from that branch (its whole directory is exported, so sibling imports
work); run `git fetch origin` first. Usage: python3 records/osl/research_ci.py [--list]   (from a cobuilder/mailbox checkout)"""
import os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ALLOW = [  # path, success marker that must appear in the output
    ('records/osl/mex/tranche1.py', 'TRANCHE 1: 16 of 16'), ('records/osl/mex/tranche2.py', 'TRANCHE 2: 16 of 16'),
    ('records/osl/mex/tranche3.py', 'DECLINED 0'), ('records/osl/mex/tranche4.py', 'DECLINED 0'), ('records/osl/mex/tranche5.py', 'DECLINED 0'), ('records/osl/mex/tranche6.py', 'DECLINED 0'),
    ('records/osl/mex/tranche7.py', 'DECLINED 0'), ('records/osl/mex/tranche8.py', 'DECLINED 0'),
    ('records/osl/mex/tranche9.py', 'DECLINED 0'), ('records/osl/mex/tranche10.py', 'DECLINED 0'), ('records/osl/mex/tranche12.py', 'DECLINED 0'), ('records/osl/mex/tranche13.py', 'DECLINED 0'), ('records/osl/mex/tranche14.py', 'DECLINED 0'), ('records/osl/mex/tranche15.py', 'DECLINED 0'), ('records/osl/mex/tranche16.py', 'DECLINED 0'), ('records/osl/mex/tranche17.py', 'DECLINED 0'), ('records/osl/mex/tranche18.py', 'DECLINED 0'), ('records/osl/mex/tranche19.py', 'DECLINED 0'),
    ('records/osl/up/up_claude_01.py', '3 of 3 PASS'), ('records/osl/up/up_claude_02.py', '5 of 5 PASS'),
    ('records/osl/up/up_claude_03.py', '6 of 6 PASS'), ('records/osl/up/up_claude_04.py', '6 of 6 PASS'),
    ('records/osl/up/up_claude_05.py', '2 of 2 PASS'), ('records/osl/up/up_claude_06.py', 'below the grid found: True'),
    ('records/osl/instruments/omega_edge_geometry.py --selftest', 'SELFTEST: PASS'),
    ('records/osl/mex/tranche11.py', 'DECLINED 0'), ('records/osl/up/up_claude_07.py', 'grid-phase saddle: True'), ('records/osl/up/up_claude_08.py', 'stable in full space: False'), ('records/osl/up/up_claude_08b.py', 'locally stable: 0'), ('records/osl/up/up_claude_09.py', 'locally stable sectors 0'), ('records/osl/up/up_claude_10.py --n 60', 'sampled endpoints all minima: True'), ('records/osl/up/up_claude_11.py --selftest', 'RGD SELFTEST: PASS'), ('records/osl/up/up_claude_11.py', 'native phase lowest found from lambda = 0.05'), ('records/osl/up/up_claude_12.py', 'projector check: True'), ('records/osl/up/up_claude_13.py --quick', 'breaks criticality (negative control): True'), ('records/osl/up/up_claude_14.py', 'XL reproduced: True | susceptibility law verified (symmetric error ~ eps^2; 1.9e-05 at eps 1e-3): True'), ('records/osl/up/up_claude_15.py', 'XLV singular values reproduced: True | G block-diagonal in the harmonic basis: True | pairing within 1e-6: True | negative control commutator > 1e-3: True'), ('records/osl/up/up_claude_16.py', 'selection rule exact (< 1e-6): True | dominant-mode omega rises with source frequency j = 1..6: True | softest omega increases with j: True'), ('records/osl/up/up_claude_18_unify.py --quick', 'RESULT: 25 of 25 PASS'), ('records/osl/up/up_claude_19_f18_lemma.py', 'LEMMA: PASS'), ('records/osl/chatgpt/verify_f18_independent.py', 'PASS 8520'), ('records/osl/up/up_claude_20_srcas.py', 'RESULT: 8 of 8 PASS'), ('records/osl/up/up_claude_21_selfrev.py', 'RESULT: 15 of 15 PASS'), ('records/osl/up/up_claude_22_srb_power.py', 'RESULT: 7 of 7 PASS'), ('records/osl/up/up_claude_23_tranche.py', 'RESULT: 26 of 26 PASS'), ('records/osl/up/up_claude_24_tranche.py', 'RESULT: 23 of 23 PASS'), ('records/osl/up/up_claude_25_tranche.py', 'RESULT: 14 of 14 PASS'), ('records/osl/up/up_claude_26_tranche.py', 'RESULT: 8 of 8 PASS'), ('records/osl/up/up_claude_27_tranche.py', 'RESULT: 4 of 4 PASS'), ('records/osl/up/up_claude_28_tranche.py', 'RESULT: 5 of 5 PASS'), ('records/osl/up/up_claude_29_green.py', 'RESULT: 3 of 3 PASS'),
    # ChatGPT's Domain Zero instruments XIV-XXVII (proposal/instruments-of-being), markers as their certificates print them
] + [('origin/proposal/instruments-of-being:proposals/instruments-of-being/' + f, m) for f, m in [
    ('osl_sector_transition.py', '((2, 2), 56)'), ('osl_reciprocal_control.py', '243 reversible'),
    ('osl_dimensional_constraint.py', 'rank 3; 13 direction planes'), ('osl_spectral_selection.py', 'thresholds verified'),
    ('osl_line_selection.py', 'PASS: 117 lines'), ('osl_line_area.py', 'grid 972 swap 1134'),
    ('osl_geometric_forces.py', 'PASS'), ('osl_equilibrium.py', 'PASS'), ('osl_flag_equilibrium.py', 'PASS: rank 3'),
    ('osl_individuality.py', 'success True'), ('osl_individuality_curvature.py', 'inertia 74 0 3'), ('osl_response.py', 'PASS'),
    # XXIX-XXXIV (added 2 December 2026); XXVIII omega42_balanced.py and XXXV omega42_unnormalized.py are not yet in the repository
    ('osl_diffusion.py', 'PASS'), ('osl_field_coupling.py', 'PASS'), ('osl_robust.py', 'PASS'), ('osl_coupled_stability.py', 'PASS'), ('osl_continuation.py', 'PASS'), ('osl_recurrence_projection.py', 'PASS')]]
def run(entry, opt):
    parts = entry[0].split()
    with tempfile.TemporaryDirectory() as d:
        if parts[0].startswith('origin/'):
            ref, rel = parts[0].split(':', 1); folder = os.path.dirname(rel)
            arch = subprocess.run(['git', '-C', ROOT, 'archive', ref, folder], capture_output=True, check=True).stdout
            subprocess.run(['tar', '-x', '-C', d], input=arch, check=True)
            path = os.path.join(d, rel); cwd = os.path.dirname(path); flags = []      # sibling imports need the script folder on sys.path
        else:
            path = os.path.join(ROOT, parts[0]); cwd = d; flags = ['-I']
        cmd = [sys.executable] + flags + (['-O'] if opt else []) + [path] + parts[1:]
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=3000)
    return p.returncode == 0 and entry[1] in p.stdout, p.returncode
if __name__ == '__main__':
    if '--list' in sys.argv:
        for a, m in ALLOW: print(a, '|', m)
        sys.exit(0)
    bad = 0
    for e in ALLOW:
        for opt in (False, True):
            ok, rc = run(e, opt); bad += not ok
            print('%s %-55s %s' % ('PASS' if ok else 'FAIL', e[0], '-O' if opt else ''))
    print('RESEARCH CI: %d of %d runs PASS' % (2 * len(ALLOW) - bad, 2 * len(ALLOW))); sys.exit(1 if bad else 0)
