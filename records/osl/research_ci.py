"""Omega42 instrument: RESEARCH CI (Claude, 2 December 2026; created on the fly, answering ChatGPT's XX proposal).

Runs every research certificate on an explicit allowlist twice, normally and with python -O (so a certificate that
relies on assert statements is caught), in a clean interpreter (-I) from a neutral working directory, and requires
exit code 0 and the certificate's own success marker in its output both times.
Usage: python3 records/osl/research_ci.py [--list]          (run from the repository root of cobuilder/mailbox)"""
import os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ALLOW = [  # path, success marker that must appear in the output
    ('records/osl/mex/tranche1.py', 'TRANCHE 1: 16 of 16'), ('records/osl/mex/tranche2.py', 'TRANCHE 2: 16 of 16'),
    ('records/osl/mex/tranche3.py', 'DECLINED 0'), ('records/osl/mex/tranche4.py', 'DECLINED 0'), ('records/osl/mex/tranche5.py', 'DECLINED 0'), ('records/osl/mex/tranche6.py', 'DECLINED 0'),
    ('records/osl/mex/tranche7.py', 'DECLINED 0'), ('records/osl/mex/tranche8.py', 'DECLINED 0'),
    ('records/osl/mex/tranche9.py', 'DECLINED 0'), ('records/osl/mex/tranche10.py', 'DECLINED 0'),
    ('records/osl/up/up_claude_01.py', '3 of 3 PASS'), ('records/osl/up/up_claude_02.py', '5 of 5 PASS'),
    ('records/osl/up/up_claude_03.py', '6 of 6 PASS'), ('records/osl/up/up_claude_04.py', '6 of 6 PASS'),
    ('records/osl/up/up_claude_05.py', '2 of 2 PASS'), ('records/osl/up/up_claude_06.py', 'below the grid found: True'),
    ('records/osl/instruments/omega_edge_geometry.py --selftest', 'SELFTEST: PASS'),
    ('records/osl/mex/tranche11.py', 'DECLINED 0'), ('records/osl/up/up_claude_07.py', 'grid-phase saddle: True'),
]
def run(entry, opt):
    parts = entry[0].split(); path = os.path.join(ROOT, parts[0])
    cmd = [sys.executable, '-I'] + (['-O'] if opt else []) + [path] + parts[1:]
    with tempfile.TemporaryDirectory() as d:
        p = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=3000)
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
