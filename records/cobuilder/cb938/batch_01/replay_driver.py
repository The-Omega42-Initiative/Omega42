"""Replay driver for batch 01 (Claude, CB-938). Copies each named repository instrument (and only the files
it needs) into replay/<name>/, runs it with python3 -I and python3 -I -O (or node), timeout 300 s,
and stores stdout/stderr and exit codes in replay/<name>/run_<mode>.txt and replay/summary.json."""
import json, shutil, subprocess, sys, os
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent / 'replay'
C = 'records/cobuilder/'
P = 'records/instruments/preservation/'
O = 'records/osl/'
# name: (files to copy, command argv after interpreter, kind)
JOBS = {
 'apl_boundary': ([C+'omega_apl_boundary.py'], ['omega_apl_boundary.py'], 'py'),
 'apl_compose': ([C+'omega_apl_compose.py'], ['omega_apl_compose.py'], 'py'),
 'apl_holonomy': ([C+'omega_apl_holonomy.py'], ['omega_apl_holonomy.py'], 'py'),
 'apl_native': ([C+'omega_apl_native.py'], ['omega_apl_native.py'], 'py'),
 'apl_optimize': ([C+'omega_apl_optimize.py'], ['omega_apl_optimize.py'], 'py'),
 'self_observation': ([C+'omega_self_observation.py'], ['omega_self_observation.py'], 'py'),
 'extension_selection': ([C+'omega_extension_selection.py'], ['omega_extension_selection.py'], 'py'),
 'fertility': ([C+'omega_fertility.py'], ['omega_fertility.py'], 'py'),
 'graded_recurrence': ([C+'omega_graded_recurrence.py'], ['omega_graded_recurrence.py'], 'py'),
 'native_positive_cone': ([C+'omega_native_positive_cone.py'], ['omega_native_positive_cone.py'], 'py'),
 'positive_geometry': ([C+'omega_positive_geometry.py'], ['omega_positive_geometry.py'], 'py'),
 'propagation': ([C+'omega_propagation.py'], ['omega_propagation.py'], 'py'),
 'information_geometry': ([C+'omega_information_geometry.py'], ['omega_information_geometry.py'], 'py'),
 'persistent': ([C+'omega_persistent.py'], ['omega_persistent.py'], 'py'),
 'navigator_readiness': ([C+'omega_navigator_readiness.py'], ['omega_navigator_readiness.py'], 'py'),
 'tome_qualification': ([C+'omega_tome_qualification.py'], ['omega_tome_qualification.py'], 'py'),
 'nri': ([C+'omega_nri.py'], ['omega_nri.py', 'selftest'], 'py'),
 'psi': ([C+'omega_psi.py'], ['omega_psi.py'], 'py'),
 'penrose_reuse': ([C+'omega_penrose_reuse.py'], ['omega_penrose_reuse.py'], 'py'),
 'penrose_benchmark': ([C+'omega_penrose_benchmark.py', C+'omega_penrose_reuse.py'], ['omega_penrose_benchmark.py'], 'py'),
 'penrose_lens': ([C+'omega_penrose_lens.py'], ['omega_penrose_lens.py'], 'py'),
 'pcg': ([C+'omega_pcg.py', C+'omega_penrose_reuse.py'], ['omega_pcg.py'], 'py'),
 'adinkra': ([C+'omega_adinkra.py'], ['omega_adinkra.py'], 'py'),
 'horizon_control': ([C+'omega_horizon_control.py'], ['omega_horizon_control.py'], 'py'),
 'ais': ([P+'omega_ais.py', P+'omega_pbc_baseline.py', P+'omega_pbc_penrose.py', C+'omega_penrose_reuse.py'], ['omega_ais.py'], 'py'),
 'ard_v01': ([P+'omega_ard.py'], ['omega_ard.py'], 'py'),
 'ard_v02': ([P+'omega_ard_v02.py'], ['omega_ard_v02.py'], 'py'),
 'ard_v03': ([P+'omega_ard_v03.py'], ['omega_ard_v03.py'], 'py'),
 'ard_v04': ([P+'omega_ard_v04.py'], ['omega_ard_v04.py'], 'py'),
 'ard_v05': ([P+'omega_ard_v05.py', P+'omega_ard_v04.py'], ['omega_ard_v05.py'], 'py'),
 'ard_v05_verify_grid': ([P+'omega_ard_v05.py', P+'ard_v05_grid.json'], ['omega_ard_v05.py', '--verify', 'ard_v05_grid.json', '--request-pin', '1bd3f89f3be4ecd86c18073a4a71da35af9309c0db80dbef4033f80696e6d221'], 'py'),
 'ard_v05_verify_clock': ([P+'omega_ard_v05.py', P+'ard_v05_clock.json'], ['omega_ard_v05.py', '--verify', 'ard_v05_clock.json', '--request-pin', '951217727cbf77f02e7cc58a5990e836ecf108c95793ff0ff85ab229e2de5537'], 'py'),
 'ard_v06': ([P+'omega_ard_v06.py', P+'omega_ard_v05.py', P+'omega_ard_v04.py', P+'ard_v05_grid.json', P+'ard_v05_clock.json'], ['omega_ard_v06.py'], 'py'),
 'tome_distribution_regression': ([P+'omega_tome_distribution_regression.py', P+'omega_tome_cb215_adaptor.py'], ['omega_tome_distribution_regression.py', '--selftest'], 'py'),
 'tome_release_patch': ([P+'omega_tome_release_patch.py'], ['omega_tome_release_patch.py', '--selftest'], 'py'),
 'tome_qualification_cb222': ([P+'omega_tome_qualification_cb222.py', P+'omega_ard_v04.py', P+'omega_ard_v05.py'], ['omega_tome_qualification_cb222.py'], 'py'),
 'cb225_trial_audit': ([P+'omega_tome_cb225_trial_audit.py'], ['omega_tome_cb225_trial_audit.py', '--selftest'], 'py'),
 'cb226_router': ([P+'omega_tome_cb226_router.py', P+'omega_tome_cb215_adaptor.py'], ['omega_tome_cb226_router.py'], 'py'),
 'cb227_open_navigation': ([P+'omega_tome_cb227_open_navigation.js'], ['omega_tome_cb227_open_navigation.js'], 'js'),
 'cb229_discovery': ([P+'omega_tome_cb229_discovery.js'], ['omega_tome_cb229_discovery.js'], 'js'),
 'cb229_tower': ([P+'omega_tome_cb229_tower.js'], ['omega_tome_cb229_tower.js'], 'js'),
 'cb230_timing_angular': ([P+'omega_tome_cb230_timing_angular.js'], ['omega_tome_cb230_timing_angular.js'], 'js'),
 'cb230_depth_patch': ([P+'omega_tome_cb230_depth_patch.js'], ['omega_tome_cb230_depth_patch.js'], 'js'),
 'dnp_benchmark': ([P+'omega_dnp_benchmark.py', 'scripts/canonical_reference.py'], ['omega_dnp_benchmark.py', '--reference', 'canonical_reference.py'], 'py'),
 'dnp_benchmark_local': ([P+'omega_dnp_benchmark.py'], ['omega_dnp_benchmark.py'], 'py'),
 'green_scaling': ([P+'omega_green_scaling.py'], ['omega_green_scaling.py'], 'py'),
 'iip': ([P+'omega_iip.py', C+'omega_tome_qualification.py'], ['omega_iip.py', '--engine', 'omega_tome_qualification.py'], 'py'),
 'joint_response': ([P+'omega_joint_response.py'], ['omega_joint_response.py'], 'py'),
 'localized_response': ([P+'omega_localized_response.py'], ['omega_localized_response.py'], 'py'),
 'metric_response': ([P+'omega_metric_response.py'], ['omega_metric_response.py'], 'py'),
 'responsive_metric': ([P+'omega_responsive_metric.py'], ['omega_responsive_metric.py'], 'py'),
 'orientation': ([O+'omega_orientation.py'], ['omega_orientation.py'], 'py'),
 'orientation_depth': ([O+'omega_orientation_depth.py'], ['omega_orientation_depth.py'], 'py'),
 'pbc': ([P+'omega_pbc.py'], ['omega_pbc.py'], 'py'),
 'pbc_penrose': ([P+'omega_pbc_penrose.py', C+'omega_penrose_reuse.py'], ['omega_pbc_penrose.py'], 'py'),
 'pbc_baseline': ([P+'omega_pbc_baseline.py', P+'omega_pbc_penrose.py', C+'omega_penrose_reuse.py'], ['omega_pbc_baseline.py'], 'py'),
 'trial': ([P+'omega_trial.py'], ['omega_trial.py'], 'py'),
}
def run(name):
    files, argv, kind = JOBS[name]
    d = HERE / name; d.mkdir(parents=True, exist_ok=True)
    for f in files: shutil.copy2(ROOT / f, d / Path(f).name)
    modes = [('node', ['node'])] if kind == 'js' else [('normal', [sys.executable, '-I']), ('optimized', [sys.executable, '-I', '-O'])]
    res = {}
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1')
    for m, interp in modes:
        try:
            p = subprocess.run(interp + argv, cwd=d, capture_output=True, text=True, timeout=300, env=env)
            out, err, code = p.stdout, p.stderr, p.returncode
        except subprocess.TimeoutExpired as e:
            out, err, code = (e.stdout or b'').decode() if isinstance(e.stdout, bytes) else (e.stdout or ''), 'TIMEOUT', -9
        (d / ('run_%s.txt' % m)).write_text('$ %s\nexit %s\n--- stdout\n%s\n--- stderr\n%s\n' % (' '.join(interp[:1] + interp[1:] + argv), code, out, err[-4000:]))
        res[m] = dict(exit=code, last=out.strip().splitlines()[-1][:300] if out.strip() else '', stderr_tail=err.strip().splitlines()[-1][:300] if err.strip() else '')
    if kind != 'js':
        res['identical_stdout'] = (d / 'run_normal.txt').read_text().split('--- stdout')[1].split('--- stderr')[0] == (d / 'run_optimized.txt').read_text().split('--- stdout')[1].split('--- stderr')[0]
    return res
if __name__ == '__main__':
    names = sys.argv[1:] or list(JOBS)
    sp = HERE / 'summary.json'
    summ = json.loads(sp.read_text()) if sp.exists() else {}
    for n in names:
        summ[n] = run(n); print(n, json.dumps(summ[n])[:400], flush=True)
    sp.write_text(json.dumps(summ, indent=1, sort_keys=True))
