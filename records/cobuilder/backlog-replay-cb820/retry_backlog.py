"""retry_backlog.py -- second pass over backlog instruments that exited non-zero in the first replay (git-free copy,
network blocked, no tokens): adds the repository's import paths, runs --selftest where the tool's usage offers it,
gives timeouts 300 s, and classifies browser-only scripts. Writes backlog_retry.tsv: path, class, exit, last line."""
import csv, os, subprocess, sys
S = sys.argv[1]
done = {r[0] for r in csv.reader(open('backlog_retry.tsv'), delimiter='\t') if r} if os.path.exists('backlog_retry.tsv') else set()
rows = [r for r in csv.reader(open('backlog_replay.tsv'), delimiter='\t') if len(r) >= 2 and r[1] != '0' and r[0] not in done]
env = dict(os.environ); env.pop('GH_TOKEN', None); env.pop('GITHUB_TOKEN', None)
env['HTTPS_PROXY'] = env['HTTP_PROXY'] = 'http://127.0.0.1:9'
out = open('backlog_retry.tsv', 'a')
def run(cmd, cwd, tmo, extra_path=None):
    e = dict(env)
    if extra_path: e['PYTHONPATH'] = os.pathsep.join(extra_path)
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=tmo, env=e, stdin=subprocess.DEVNULL)
        return p.returncode, (p.stdout + p.stderr)
    except subprocess.TimeoutExpired:
        return 124, ''
for r in rows:
    f, rc = r[0], r[1]; path = os.path.join(S, f)
    paths = [os.path.join(S, d) for d in ('tools', 'scripts', 'records/instrument_library', os.path.dirname(f), 'site/py')]
    if f.endswith(('.js', '.mjs')):
        code, txt = run(['node', f], S, 300 if rc == '124' else 60)
        if code != 0 and any(w in txt for w in ('document is not defined', 'window is not defined', 'navigator is not defined', 'localStorage', 'HTMLElement', 'fetch failed')):
            cls = 'browser-only (needs a page DOM)'
        else:
            cls = 'retry'
    else:
        src = open(path, encoding='utf-8', errors='replace').read()
        code, txt = run([sys.executable, f], S, 300 if rc == '124' else 60, paths)
        cls = 'retry with import paths'
        if code != 0 and '--selftest' in src:
            code, txt = run([sys.executable, f, '--selftest'], S, 120, paths); cls = 'retry --selftest'
        if code != 0 and ('usage' in txt.lower() or 'required' in txt or 'IndexError' in txt or 'argv' in src and 'IndexError' in txt):
            cls = 'needs arguments (no self-test)'
    last = (txt.strip().split('\n') or [''])[-1].replace('\t', ' ')[:150]
    out.write('%s\t%s\t%s\t%s\n' % (f, cls, code, last)); out.flush()
