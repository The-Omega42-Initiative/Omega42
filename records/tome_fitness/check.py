#!/usr/bin/env python3
"""check.py -- rerun the checks behind the TOME fitness-for-testing declaration (CB-319, 10 December 2026).

Standard library only; runs the pinned TOME instruments of records/instrument_library/ against this checkout:
the readiness of the TOME source and wrappers, the CB-215 adaptor regression, the distribution regression
(source manifest, four downloads, seven mutation controls), and the selftests of the comparative-trial tools.
Ends with TOME FITNESS: PASS or stops at the first failure. A pass shows the release is consistent and testable;
it does not show that TOME improves an answer, which only the comparative trial can test.

    python3 records/tome_fitness/check.py
"""
import importlib.util, io, subprocess, sys
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIB = ROOT / 'records' / 'instrument_library'

def run(label, args, expect):
    r = subprocess.run([sys.executable, '-I'] + args, cwd=ROOT, capture_output=True, text=True)
    out = r.stdout + r.stderr
    if r.returncode != 0 or expect not in out:
        print('FAIL:', label); print(out[-2000:]); sys.exit(1)
    print('ok  ', label)

run('TOME readiness: seed, body and wrappers current', [str(LIB / 'omega_tome_readiness.py'), '--repo', str(ROOT)], '"stale": []')
run('TOME readiness selftest: source mutations and wrapper controls', [str(LIB / 'omega_tome_readiness.py')], 'TOME READINESS PASS')
run('CB-215 adaptor regression: four downloads current', [str(LIB / 'omega_tome_cb215_regression.py'), str(ROOT)], 'PASS')
run('distribution adaptor selftest', [str(LIB / 'omega_tome_distribution_regression.py'), '--selftest'], 'ADAPTOR PASS')

# The distribution regression locates the repository three folders above itself (its preserved original lived in
# records/instruments/preservation/); it is loaded unchanged and told where that folder would be.
spec = importlib.util.spec_from_file_location('tome_distribution', LIB / 'omega_tome_distribution_regression.py')
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
mod.__file__ = str(ROOT / 'records' / 'instruments' / 'preservation' / 'omega_tome_distribution_regression.py')
buf = io.StringIO()
try:
    with redirect_stdout(buf): mod.full('HEAD')
except Exception as e:
    print('FAIL: distribution regression:', repr(e)); sys.exit(1)
if 'DISTRIBUTION PASS' not in buf.getvalue():
    print('FAIL: distribution regression'); print(buf.getvalue()); sys.exit(1)
print('ok   distribution regression at HEAD: source manifest, four downloads, seven mutation controls')

run('CB-222 known-answer qualification', [str(LIB / 'omega_tome_qualification_cb222.py')], 'CB222 KNOWN ANSWER PASS')
run('CB-226 bounded-English router', [str(LIB / 'omega_tome_cb226_router.py')], 'CB226 ROUTER PASS')
run('release patch: source mutations and malformed layers', [str(LIB / 'omega_tome_release_patch.py')], 'TOME RELEASE PATCH PASS')
run('comparative trial: scoring tool', [str(LIB / 'omega_trial.py')], 'PASS')
run('comparative trial: integrity (blinding, commitments)', [str(LIB / 'omega_trial_integrity.py'), 'selftest'], 'PASS')
run('comparative trial: CB-225 audit', [str(LIB / 'omega_tome_cb225_trial_audit.py'), '--selftest'], 'PASS')
run('five-condition trial v3: blinding, commitments, tamper controls', [str(ROOT / 'records' / 'tome_fitness' / 'omega_trial_v3.py'), 'selftest'], 'TRIAL V3 PASS')
run('AI reading editions current and within budget', [str(ROOT / 'tools' / 'ai_edition.py'), '--check'], 'PASS')
print('TOME FITNESS: PASS (fit for controlled testing; benefit not yet tested)')
