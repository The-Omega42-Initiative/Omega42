"""Build the public Ω42 Navigator package (Core and PenTOME, edition 1.1) from two pinned source trees.

    python build_release.py MAIN_TREE MAIN_COMMIT ENGINE_TREE ENGINE_COMMIT OUTPUT.zip

MAIN_TREE is a clean extract of the website repository at MAIN_COMMIT (the Core, the Companion, the Navigator pair, the
reference script and the checking tools); ENGINE_TREE a clean extract of the research branch at ENGINE_COMMIT (the PenTOME
0.5.8 runtime and this folder). Derived from ChatGPT's build.py (review edition 1, 6b473d70), with three changes for the
public release (CB-946): the two commits are arguments rather than constants, the input hashes are recorded in BUILD.json
rather than asserted, and Core Part 8.5 is taken as the Core now prints it (the Classic exemplar, as a literal block).
The ZIP is deterministic: sorted names, fixed timestamps."""
import sys, hashlib, subprocess, zipfile, json, re
from pathlib import Path

main, MAIN, src, SOURCE, out = sys.argv[1:]
main, src, out = Path(main).resolve(), Path(src).resolve(), Path(out).resolve()
for name, c in (('MAIN_COMMIT', MAIN), ('ENGINE_COMMIT', SOURCE)):
    if not re.fullmatch(r'[0-9a-f]{40}', c):
        raise SystemExit(name + ' must be a full 40-character commit id')
here = Path(__file__).resolve().parent
sys.path.insert(0, str(src / 'runtime/pentome'))
import package as p


def read_archive(op, arg):
    if op == 'rev-parse' and arg in ('HEAD', MAIN):
        return (SOURCE if arg == 'HEAD' else MAIN).encode()
    if op != 'show' or not arg.startswith(MAIN + ':'):
        raise ValueError(arg)
    return (main / arg.split(':', 1)[1]).read_bytes()


p.DOC_COMMIT_REF = MAIN
p.git = read_archive
_, engine = p.contents()
sha = lambda b: hashlib.sha256(b).hexdigest()
core = engine['navigator/Omega42-Unified-Core.md'].decode()
pen = engine['navigator/Omega42-Unified-PenTOME.md'].decode()
assert '~~~~~~~~text\n======= BEGIN SAMPLE NAVIGATION =======' in core, 'the Core must print the Part 8.5 sample as a literal block'
classic = subprocess.check_output([sys.executable, str(main / 'tools/core_sample.py')], text=True).strip()
assert classic in core, 'the Part 8.5 sample in the Core differs from the .docx extraction'
guide = (here / 'START-HERE.md').read_bytes() + b'\n\n---\n\n' + core.encode() + b'\n\n---\n\n' + pen.encode()
pack = (main / 'ai/Omega42_Navigator_Pack.md').read_text(encoding='utf-8')
short = pen[:pen.index('# TOME — Penrose Geometrical Lens')]          # the PenTOME guide without the lens and the runtime source
light = (here / 'START-HERE.md').read_bytes() + b'\n\n---\n\n' + pack.encode() + b'\n\n---\n\n' + short.encode()
files = {'Navigator.md': guide, 'Navigator-Light.md': light, 'examples/Classic.txt': (classic + '\n').encode()}
for f in ['START-HERE.md', 'navigator.py', 'checks.py', 'benchmark.py', 'fast_pair.py', 'example.json']:
    files[f] = (here / f).read_bytes()
for t in 'adaptor_rules adaptors aperture_audit bashar_lens conformance congruence consciousness format_check frame_audit intro_output manifestation output_id output_form srcas_run srcas_check trace'.split():
    files['tools/' + t + '.py'] = (main / ('tools/' + t + '.py')).read_bytes()
for s in 'canonical_reference crc60_and_m267 m193_m225'.split():
    files['scripts/' + s + '.py'] = (main / ('scripts/' + s + '.py')).read_bytes()
files['records/introduction/introduction.json'] = (main / 'records/introduction/introduction.json').read_bytes()
files['bridge.py'] = (src / 'records/investigation_archive/2027-01-01_navigator_bridge/bridge.py').read_bytes()
demo = subprocess.check_output([sys.executable, '-I', str(here / 'demo_build.py'), str(main), str(src)], text=True)
files['examples/Extended.txt'] = demo.encode()
files.update({'engine/' + k: v for k, v in engine.items()})
files['BUILD.json'] = (json.dumps(dict(
    edition='Ω42 Navigator, Core and PenTOME, edition 1.1', date='1 January 2027',
    status='public release (the Originator\'s ratification of 1 January 2027); ready for scoped external evaluation, not independently qualified',
    core_commit=MAIN, runtime_commit=SOURCE, engine_package=json.loads(engine['VERSION.json'])['package_version'],
    inputs={'navigator/Omega42-Unified-Core.md': sha(core.encode()), 'navigator/Omega42-Unified-PenTOME.md': sha(pen.encode()),
            'bridge.py': sha(files['bridge.py']), 'examples/Classic.txt': sha(files['examples/Classic.txt'])},
    built_by='runtime/pentome_unified/build_release.py (CB-946), from ChatGPT\'s build.py (review edition 1)'), indent=2, ensure_ascii=False) + '\n').encode()
files['SHA256SUMS'] = ''.join(sha(files[k]) + '  ' + k + '\n' for k in sorted(files)).encode()
with zipfile.ZipFile(out, 'w') as z:
    for k, v in sorted(files.items()):
        z.writestr(zipfile.ZipInfo(k, (2027, 1, 1, 0, 0, 0)), v)
print(json.dumps({'zip': out.name, 'files': len(files), 'bytes': out.stat().st_size, 'sha256': sha(out.read_bytes()),
                  'core_commit': MAIN, 'runtime_commit': SOURCE}))
