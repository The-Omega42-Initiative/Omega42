"""pentome_download.py -- build the PenTOME candidate downloads for public testing (Originator approval, 16 December 2026).

Two files, generated from the repository so that anyone can check them:
  site/assets/Omega42-PenTOME-Candidate.md   testing layer + the portable Research Pack, byte for byte
  site/assets/Omega42-PenTOME-Runtime.md     testing layer + every runtime source with its SHA-256 and a one-line unpacker
The candidate is for testing. It is not a qualification of the Navigator Set; v1.2 remains the evaluated release.

  python3 tools/build/pentome_download.py           rebuild in place
  python3 tools/build/pentome_download.py --check   exit 1 if either download is out of date
"""
import hashlib, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PACK = 'ai/Omega42_TOME_Discovery_Research_Pack.md'
OUT_PACK, OUT_RUN = 'site/assets/Omega42-PenTOME-Candidate.md', 'site/assets/Omega42-PenTOME-Runtime.md'
LIB = 'records/instrument_library/'
RUNTIME = ['pentome_unified_cb524.py', 'pentome_candidate_v03.py', 'pentome_candidate_v02.py', 'pentome_candidate.py',
           'pentome_cyclotomic.py', 'pentome_assimilation_cb524.py', 'pentome_trace_cb525.py',
           'omega_dispatch_cb400.js', 'omega_observe_cb400.js', 'omega_inquire_cb400.js', 'omega_code_cb400.js',
           'omega_realize_cb400.js', 'test_pentome_v03.py', 'test_pentome_assimilation_cb524.py',
           'test_pentome_trace_cb525.py', 'test_pentome_runtime_cb619.py', 'pentome_guard_cb643.py']

STATUS = """> **Status: PenTOME candidate for testing.** Published for public testing with the Originator's approval
> (16 December 2026). It is not a qualification of the Navigator Set: the evaluated release remains v1.2, and the
> five-arm comparative trial (CB-619) has not yet reported. Website publication and PenTOME qualification are separate.
> Within the Ω42 thought experiment, results follow from its stipulated premises; outside it, nothing here is a claim
> about the physical world or about the performance of any AI system.
"""


def read(p):
    with open(os.path.join(ROOT, p), 'rb') as f:
        return f.read()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def candidate():
    pack = read(PACK)
    head = ('# Ω42 PenTOME — candidate for testing\n\n' + STATUS + """
## How to test

1. Give your AI the Navigator Pack (`protocol/Omega42_Navigator_Pack.md` on the website, `ai/Omega42_Navigator_Pack.md` in the repository), or the Core Specification, then this file. The Navigator Set on the TOME page is the frozen v1.2 evaluation edition of 4 December 2026; its routes ("TOME-only", "dual navigation") predate Extended Navigation (Core L-565), so keep it for historical comparison only.
2. Say **Welcome Navigator** to activate (the word **TOME** has the same effect). The Navigator gives the Welcome, word for word and alone. Every question for navigation then receives Extended Navigation: Classic Navigation with its anchor and four arms first, then PenTOME, then a self-check (Core L-565); greetings, ordinary answers and research requests keep their own forms. Each output after the Welcome states its frame ([Ω42 FRAME — ANCHORED], PARTIAL DEPARTURE or NOT ENTERED).
3. Ask a question of your own. Compare with the same question asked without this file, in a fresh session.
4. If your AI can run code, the runtime download (`Omega42-PenTOME-Runtime.md`) carries the executable instruments.
5. Report what helped and what did not on the Evaluate page. Negative results are as valuable as positive ones.

## Contents

The portable Research Pack follows, byte for byte: the Discovery Extension (operational guidance) and an archive of
15 executable research instruments with their git blobs.

- Source: `%s`
- SHA-256 of the pack below: `%s`

---

""" % (PACK, sha(pack))).encode('utf-8')
    return head + pack


def runtime():
    parts = [('# Ω42 PenTOME runtime — candidate for testing\n\n' + STATUS + """
## What this is

The PenTOME dispatcher (`pentome_unified_cb524.py`, 19 operations: 10 native, 5 shared, 4 assimilation), the
modules it calls, the CB-400 shared Node modules and four test suites. Python 3 standard library and Node.js only.

## Unpack and run

Save this file as `Omega42-PenTOME-Runtime.md`, then in an empty folder run:

```
python3 -c "import re,sys;t=open(sys.argv[1],encoding='utf-8').read();[open(n,'w',encoding='utf-8').write(b+'\\n') for n,b in re.findall(r'\\n### FILE (\\S+)\\n[^\\n]*\\n\\x60{4}[a-z]*\\n(.*?)\\n\\x60{4}\\n',t,re.S)]" Omega42-PenTOME-Runtime.md
sha256sum *.py *.js
python3 test_pentome_v03.py && python3 test_pentome_assimilation_cb524.py && python3 test_pentome_trace_cb525.py && python3 test_pentome_runtime_cb619.py && python3 pentome_guard_cb643.py --selftest
echo '{"operation":"pentome.population","input":{"depth":8}}' | python3 pentome_guard_cb643.py
python3 -c "import pentome_unified_cb524 as U, json; print(json.dumps(U.execute({'operation':'registry','input':{}})['result'], indent=1))"
```

Each file below is listed with the SHA-256 of its exact bytes and its repository path.
Send requests through the guard entry point `pentome_guard_cb643.py` (CB-643). It closes the contract gaps found in
CB-619: strict JSON (duplicate keys and non-finite numbers refused), per-operation field allowlists, and boolean flags
for `pentome.graph` `repair` and `pentome.weighted_inquire` `multi`. Accepted requests pass unchanged to the original
dispatcher, so results and receipts are the dispatcher's own. Report any other failures you find.

## Files
""")]
    for f in RUNTIME:
        b = read(LIB + f)
        text = b.decode('utf-8').rstrip('\n')
        assert '\n````' not in '\n' + text, f
        lang = 'python' if f.endswith('.py') else 'javascript'
        parts.append('\n### FILE %s\nRepository: `%s%s` · SHA-256 `%s`\n````%s\n%s\n````\n' % (f, LIB, f, sha(b), lang, text))
    return ''.join(parts).encode('utf-8')


def main():
    want = {OUT_PACK: candidate(), OUT_RUN: runtime()}
    if '--check' in sys.argv:
        stale = [p for p, b in want.items() if not os.path.exists(os.path.join(ROOT, p)) or read(p) != b]
        print('PENTOME DOWNLOADS: %s' % ('CURRENT' if not stale else 'OUT OF DATE: ' + ', '.join(stale)))
        sys.exit(1 if stale else 0)
    for p, b in want.items():
        with open(os.path.join(ROOT, p), 'wb') as f:
            f.write(b)
    print('rebuilt: ' + ', '.join(want))


if __name__ == '__main__':
    main()
