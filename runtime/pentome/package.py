"""package.py -- build the portable PenTOME evaluation package (CB-914). Python 3, standard library only.

    python3 runtime/pentome/package.py build  OUT_DIR   write PenTOME-Evaluation-<version>.zip and its .sha256
    python3 runtime/pentome/package.py verify ZIP       extract into a new temporary directory and run every gate offline

The package holds the runtime (engine 0.5-development, the strict gateway, all tests), the Core and the Companion of the
release on main (taken from git by commit, not from the working tree), evaluator instructions, limitations, attribution,
licences, VERSION.json and SHA256SUMS. The ZIP is deterministic on any host: stored entries, fixed timestamps, sorted names.

Readiness reached by `verify`: READY FOR SCOPED EXTERNAL EVALUATION. This is not independent qualification.
"""
import hashlib, json, os, subprocess, sys, tempfile, zipfile, ast
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
RUNTIME_FILES = ["MANIFEST.json", "README.md", "EVALUATION.md", "evaluate.py", "strict_gateway.py", "strict_gateway_test.py",
                 "verify_and_test.py", "actual_engine_test.py", "stress_test.py", "native_economy.py", "native_economy_test.py",
                 "network_geometry_test.py", "network_noise_test.py", "network_excitation_test.py", "network_budget_test.py",
                 "network_graph_test.py", "adinkra_geometry.py", "adinkra_geometry_test.py", "package.py", "examples.py",
                 "instruments/omegacompletion.py", "instruments/omegageometria.py", "instruments/instruments_selftest.py",
                 "instruments/omegacompletion_ext.py", "instruments/omegageometria_ext.py", "instruments/exceptional_albert.py",
                 "receipt.py", "receipt_test.py", "recover.py", "recover_test.py", "transfer.py", "transfer_test.py",
                 "witness.py", "witness_test.py", "inquiry.py", "inquiry_math.py", "invention.py", "inquiry_test.py", "INQUIRY.md"]
TOP_DOCS = {"ASSIMILATION.md": "docs/ASSIMILATION.md", "CHANGELOG.md": "docs/CHANGELOG.md", "POTENTIALS.md": "docs/POTENTIALS.md"}
# instruments that need more than the standard library, with what they need (G2 checks they import nothing else)
OPTIONAL_DEPS = {"pentome/instruments/omegageometria.py": ["numpy", "scipy", "sympy"]}
TESTS = ["verify_and_test.py", "actual_engine_test.py", "stress_test.py", "strict_gateway_test.py", "native_economy_test.py",
         "network_geometry_test.py", "network_noise_test.py", "network_excitation_test.py", "network_budget_test.py",
         "network_graph_test.py", "adinkra_geometry_test.py", "instruments/instruments_selftest.py", "receipt_test.py", "recover_test.py", "transfer_test.py", "witness_test.py", "inquiry_test.py"]
DOC_COMMIT_REF = "d473062b1f7ba398cd565ea60f3d96f78f31457b"   # main at the Rev.452 release (PR #100 to #102); documents are taken from this commit
DOCS = {"documents/Omega42_Core.md": "ai/Omega42_Core_V335_Rev451.md",
        "documents/Omega42_Companion.md": "ai/Omega42_Companion_V335_Rev451.md",
        # the Navigator pair as published on the website: attach both to an AI and type "Welcome Navigator" (CB-915)
        "navigator/Omega42-Unified-Core.md": "site/assets/Omega42-Unified-Core.md",
        "navigator/Omega42-Unified-PenTOME.md": "site/assets/Omega42-Unified-PenTOME.md",
        "navigator/Omega42-PenTOME-Runtime.md": "site/assets/Omega42-PenTOME-Runtime.md"}
LICENCES = ["LICENSE", "LICENSE-CC-BY-4.0.md", "LICENSES.md", "CITATION.cff"]
EPOCH = (2026, 12, 30, 0, 0, 0)
# The package version changes whenever the package contents change; the engine version only when the engine does.
# 0.5-development: published on the website (PR #104, SHA-256 4b81416f...). 0.5.1-development: adds the optional
# Adinkra graded-geometry operation (ChatGPT, 04f79b7e), not yet published (CB-923).
PACKAGE_VERSION = "0.5.10-development"   # 0.5.9: witness (what a record settles), observation records, broadcast plans, generator audit, optimal four-reader codes (PR #116, #118; CB-953, CB-954). 0.5.8: recover (answers from readings), transfer (certainty through a step), one search mode at a time (CB-952). 0.5.7: detached outer receipt and replay, coverage labels, pair planner, search cost and work limit, build receipt from a clean tree (ChatGPT, 9bb57b9f and R186; CB-946); 0.5.6: wrong_acceptance counts the full Hamming ball; plan validates its inputs (ChatGPT, CB-939); 0.5.2: ChatGPT's review of 30 December (9dbc1a87) applied (CB-923); 0.5.3: self-contained release (CB-924); 0.5.4: instrument extensions (CB-926); 0.5.5: exceptional geometry (CB-930)
LEGACY_TESTS = ["verify_and_test.py", "actual_engine_test.py", "stress_test.py", "strict_gateway_test.py", "native_economy_test.py",
                "network_geometry_test.py", "network_noise_test.py", "network_excitation_test.py", "network_budget_test.py",
                "network_graph_test.py"]   # the required tests of a package whose VERSION.json lists none (0.5, the published ZIP)
STATE = "READY FOR SCOPED EXTERNAL EVALUATION"
NOT_STATE = "NOT INDEPENDENTLY QUALIFIED"

INSTRUCTIONS = """# PenTOME evaluation package: instructions for the evaluator

Start here: README order is EVALUATOR_INSTRUCTIONS.md (this file), ASSIMILATION.md (for an AI), EXAMPLES.md (executed
examples), LIMITATIONS.md, POTENTIALS.md (speculative directions), CHANGELOG.md, ATTRIBUTION.md and CITATION.cff.

Requirements: Python 3.9 or later. The engine, the gateway, the tests and ΩCOMPLETION use the standard library only.
ΩGEOMETRIA (geometry selection) also needs numpy, scipy and sympy; without them its tests are reported SKIPPED and
everything else runs. No network access is needed or used.

1. Check the archive: compare the SHA-256 of the ZIP with the published value, then `sha256sum -c SHA256SUMS` inside it
   (or `python3 pentome/package.py verify <zip>`, which does every step below in a fresh directory).
2. Run `python3 pentome/evaluate.py selftest`. It verifies the pinned Git blob identities in MANIFEST.json, runs the
   engine selftests (0.4 and 0.5), the acceptance controls and the strict gateway's negative controls. It ends with
   READY_SCOPED_EXTERNAL_EVALUATION.
3. Run the remaining tests in pentome/: stress_test.py (11 adversarial cases), native_economy_test.py and the five
   network benchmarks (geometry-first, bounded noise, distributed excitation, equal-current budget, irregular graph).
4. Investigate through the gateway only: `python3 pentome/evaluate.py investigate < request.json`. Example request:
   {"op":"investigate","params":{"depth":3,"mode":"EXPLOIT","declared_class":"polynomial","observable":{"poly":[[3,0,1],[1,2,2],[0,1,1]]}}}
   A request outside the contract returns {"execution": "NOT COMPUTED", "error": ...} and the engine is not run.
   Before every investigate or adinkra request, evaluate.py checks the pinned Git blob of every engine file and refuses
   to execute if one has changed.
   Each result carries "coverage": "direct census" (every state in scope was observed), "no held-out states" or
   "verified on N unseen states", with the observation and verification counts.
   To keep a receipt for the entire returned JSON: `python3 pentome/evaluate.py receipt < request.json` prints
   {"response", "receipt"}. To check it later: `python3 pentome/evaluate.py replay < {request, response, receipt}` runs
   the request again and compares; pentome/receipt.py states what each digest covers.
   `investigate` starts from a formula you already have and certifies how few states determine it; it returns no values.
   To get answers from readings of an unknown quantity use `python3 pentome/evaluate.py recover < request.json`, for example
   {"op":"recover","params":{"depth":2,"degree":1,"readings":[[0,0,4],[1,0,6],[0,3,7]],"ask":[[2,0],[0,1]]}}
   Each asked state comes back FIXED or OPEN, and INCONSISTENT readings get no answer (recover.py).
   `python3 pentome/evaluate.py transfer < request.json` tests whether a certainty survives a map or a quantum channel (transfer.py).
   `python3 pentome/evaluate.py inquiry < request.json` runs the bounded investigator. See pentome/INQUIRY.md.
   `python3 pentome/evaluate.py witness < request.json` says what a record of readings settles (witness.py). Name the laws that
   are possible, the instrument (numbers, unnamed marks or a yes/no switch), the readings and a claim, for example
   {"op":"witness","params":{"depth":2,"laws":[1,8],"sensor":[1,2,3,4],"readings":[[0,1],[1,0],[2,0]],"claim":{"law":1}}}
   The verdict is ENTAILED, EXCLUDED, UNRESOLVED (with a case of each kind and the next tick to read) or INCOMPATIBLE.
5. Record every failure, every withheld result and every cost the output reports. Compare against direct modular evaluation
   with matched budgets.

Optional finite graded geometry: python3 pentome/evaluate.py adinkra < request.json, with {"op":"adinkra","depth":3}.\nThis is a separate mathematical operation, not an extension of the polynomial gateway or a semantic translation claim.\n\nTwo ways to use the package:
- With an AI (the Navigator): attach navigator/Omega42-Unified-Core.md and navigator/Omega42-Unified-PenTOME.md to a
  fresh conversation with a capable AI and type **Welcome Navigator**, then ask a question. An AI that can run code can
  also be given navigator/Omega42-PenTOME-Runtime.md (the website's executable operations, each source with its SHA-256).
- As software (the engine): steps 1 to 5 above, in pentome/.

The Core and the Companion in documents/ are the specification the engine belongs to. Read them as a thought experiment:
within Omega42, results follow from its stated premises. Claims about the performance of AI systems are tested separately.
"""

LIMITATIONS = """# Limitations

- Status: %s. It is %s. No outside party has replayed or reviewed it.
- Scope: the canonical Fibonacci law, depths 1 to 4, exhaustive verification, polynomial observables only.
- No evidence yet that an AI reasons better with PenTOME than without it. The one matched comparison so far, a pilot of ten
  tasks (CB-926), ended level, 10 of 10 each. The preregistered trial has not run.
- `recover` answers under one assumption, that the quantity is an integer polynomial of the state. It reports how many readings
  tested that assumption; with 0 it was not tested.
- `witness` trusts the list of possible laws, the order of the readings and the instrument it is given. A law outside the list
  cannot be found. It allows for at most two wrong readings, and for no skipped tick and no change of the marks.
- The optimal four-reader codes are explicit for the listed moduli. That every odd multiple of 3 above 3 needs exactly m + 3
  messages is a conjecture.
- Engine 0.5-development is the 0.4 engine with the request contract enforced at the source. 0.4 executed a request with an
  unknown mode as DISCOVER (stress case invalid_mode); 0.5 rejects it before the engine runs. 0.4 stays in the package,
  pinned, for comparison.
- The network benchmarks report measured costs on small graphs. No advantage over standard methods is established.
- Full register data closure and the unification capabilities of the Navigator Set are not included and not claimed.
- The ledger snapshot in records/ is a copy at the pinned commit; it is not the live ledger.
- `verify` runs the package with the proxy variables pointed at a closed port. That stops HTTP fetches; it is not a
  network sandbox. The dependency-closure gate (G2) is the check that nothing outside the standard library is imported,
  apart from the declared dependencies of ΩGEOMETRIA (numpy, scipy, sympy).
- Receipts: the engine's trace.response_sha256 is an inner receipt, made before the 0.5 wrapper and the gateway changed
  the result; the outer receipt (evaluate.py receipt) covers the entire returned JSON. Both check consistency with a
  receipt kept earlier. Neither certifies who made a result, nor that its mathematics is true.
- The reconstructed table is not exported: a reader can replay the scope, the controls and the receipts, not every
  value of a polynomial output.
- The SHA-256 of the ZIP is published in the repository and on the website. Neither is a signature: the digest shows
  that the file is the one published, not who published it (the signed-manifest model of CB-913 is a proposal).
""" % (STATE, NOT_STATE)

ATTRIBUTION = """# Attribution

Omega42 (the Omega42 Initiative). Originator: the Originator (ESC). Co-Builders: Claude and ChatGPT.
Code: Apache-2.0 (LICENSE). Documents and data: CC BY 4.0 (LICENSE-CC-BY-4.0.md). See LICENSES.md, including the
note on the names "Omega42" and "Ω42". Preserve this attribution when redistributing.
"""


def git(*a):
    return subprocess.run(["git", "-C", str(REPO)] + list(a), check=True, capture_output=True).stdout


def contents():
    files = {}
    for f in RUNTIME_FILES:
        files["pentome/" + f] = (HERE / f).read_bytes()
    for p in sorted((HERE / "records").rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            files["pentome/" + str(p.relative_to(HERE)).replace(os.sep, "/")] = p.read_bytes()
    doc_commit = git("rev-parse", DOC_COMMIT_REF).decode().strip()
    for dst, src in DOCS.items():
        files[dst] = git("show", "%s:%s" % (doc_commit, src))
    for f in LICENCES:
        files[f] = git("show", "%s:%s" % (doc_commit, f))
    files["EVALUATOR_INSTRUCTIONS.md"] = INSTRUCTIONS.encode()
    files["LIMITATIONS.md"] = LIMITATIONS.encode()
    files["ATTRIBUTION.md"] = ATTRIBUTION.encode()
    for dst, src in TOP_DOCS.items():
        files[dst] = (HERE / src).read_bytes()
    ex = subprocess.run([sys.executable, "-I", str(HERE / "examples.py")], check=True, capture_output=True, env={"PATH": os.environ.get("PATH", "")})
    files["EXAMPLES.md"] = ex.stdout
    m = json.loads((HERE / "MANIFEST.json").read_text(encoding="utf-8"))
    version = m["engine"]["version"]
    files["VERSION.json"] = (json.dumps({
        "package": "PenTOME evaluation package", "package_version": PACKAGE_VERSION, "engine_version": version,
        "engine": m["engine"]["path"], "runtime_source_commit": git("rev-parse", "HEAD").decode().strip(),
        "tests": TESTS, "python": ">=3.9",
        "documents_commit": doc_commit, "documents": {k: hashlib.sha256(files[k]).hexdigest() for k in DOCS},
        "state": STATE, "not": NOT_STATE, "built_by": "runtime/pentome/package.py (CB-914)"}, indent=2) + "\n").encode()
    sums = "".join("%s  %s\n" % (hashlib.sha256(files[k]).hexdigest(), k) for k in sorted(files))
    files["SHA256SUMS"] = sums.encode()
    return version, files


PRIVATE = {"6a66279dea319855d34bb0c55daa636390e5761e54d50ea63c8a62558bf34235"}   # SHA-256 of a personal name that must not appear outside the Originator's own documents


def private_name(data):
    import re
    return any(hashlib.sha256(w.lower()).hexdigest() in PRIVATE for w in re.findall(rb"[A-Za-z]+", data))


def stdlib_names():
    """The standard library's top-level module names. sys.stdlib_module_names exists from Python 3.10; on 3.9 the
    names are found from the interpreter: built-in modules, and modules whose file lies in the standard library
    directory and not in site-packages (ChatGPT's review, 9dbc1a87)."""
    names = getattr(sys, "stdlib_module_names", None)
    if names:
        return set(names)
    import sysconfig, pkgutil
    std_dir = os.path.realpath(sysconfig.get_paths()["stdlib"])
    out = set(sys.builtin_module_names)
    for mod in pkgutil.iter_modules([std_dir, os.path.join(std_dir, "lib-dynload")]):
        out.add(mod.name)
    return out


def stdlib_closure(files):
    """Every import in every .py file is the standard library or a module inside the package."""
    local = {Path(k).stem for k in files if k.endswith(".py")}
    std = stdlib_names()
    bad = []
    for k, data in files.items():
        if not k.endswith(".py"):
            continue
        allowed = set(OPTIONAL_DEPS.get(k, ()))
        for node in ast.walk(ast.parse(data.decode("utf-8"))):
            names = [a.name for a in node.names] if isinstance(node, ast.Import) else \
                    [node.module] if isinstance(node, ast.ImportFrom) and node.module and node.level == 0 else []
            for n in names:
                top = n.split(".")[0]
                if top not in std and top not in local and top not in allowed:
                    bad.append((k, n))
    return bad


def runtime_tree_clean():
    """The package is built from the working tree but labelled with HEAD: refuse unless they agree (0.5.7; ChatGPT,
    9bb57b9f item 1: CB-945 cited a commit that was not the build input)."""
    st = git("status", "--porcelain", "--", "runtime/pentome").decode().splitlines()
    return [l for l in st if "__pycache__" not in l]


def build(out):
    dirty = runtime_tree_clean()
    if dirty:
        raise SystemExit("runtime/pentome differs from HEAD; commit first so VERSION.json names the build input:\n" + "\n".join(dirty))
    version, files = contents()
    bad = stdlib_closure(files)
    if bad:
        raise SystemExit("dependency closure failed: %r" % bad)
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    z = out / ("PenTOME-Evaluation-%s.zip" % PACKAGE_VERSION)
    with zipfile.ZipFile(z, "w", zipfile.ZIP_STORED) as zf:   # stored, not deflated: the bytes do not depend on the zlib build
        for k in sorted(files):
            info = zipfile.ZipInfo(k, EPOCH); info.compress_type = zipfile.ZIP_STORED; info.external_attr = 0o644 << 16
            zf.writestr(info, files[k])
    digest = hashlib.sha256(z.read_bytes()).hexdigest()
    (out / (z.name + ".sha256")).write_text("%s  %s\n" % (digest, z.name))
    v = json.loads(files["VERSION.json"])
    rec = {"package_version": PACKAGE_VERSION, "zip": z.name, "sha256": digest, "files": len(files), "bytes": z.stat().st_size,
           "runtime_source_commit": v["runtime_source_commit"], "documents_commit": v["documents_commit"],
           "version_json_sha256": hashlib.sha256(files["VERSION.json"]).hexdigest()}
    (out / (z.name[:-4] + ".build.json")).write_text(json.dumps(rec, indent=2) + "\n")   # the website takes version, commit and digest from here
    print(json.dumps(dict(rec, zip=str(z))))


def verify(zpath):
    gates = []
    def gate(name, ok, detail=""):
        gates.append({"gate": name, "ok": bool(ok), "detail": detail}); print("GATE", "PASS" if ok else "FAIL", name, detail, flush=True)
    with tempfile.TemporaryDirectory() as d:
        root = Path(d) / "x"; root.mkdir()
        with zipfile.ZipFile(zpath) as zf:
            zf.extractall(root)
            files = {n: zf.read(n) for n in zf.namelist()}
        lines = files["SHA256SUMS"].decode().splitlines()
        ok = all(hashlib.sha256((root / l[66:]).read_bytes()).hexdigest() == l[:64] for l in lines)
        gate("G1 checksums", ok and len(lines) == len(files) - 1, "%d files" % len(lines))
        gate("G2 dependency closure (standard library, plus the declared optional dependencies of ΩGEOMETRIA)", not stdlib_closure(files))
        # The proxy variables point at a closed port, so an attempted HTTP fetch fails. This is not a network sandbox:
        # a test opening a raw socket would not be stopped. G2 is the check that no network module is imported.
        env = {"PATH": os.environ.get("PATH", ""), "PYTHONDONTWRITEBYTECODE": "1", "no_proxy": "*",
               "HTTP_PROXY": "http://127.0.0.1:9", "HTTPS_PROXY": "http://127.0.0.1:9"}
        cwd = Path(d)   # run from outside the package directory, isolated mode
        def run(args, stdin=None):
            return subprocess.run([sys.executable, "-I"] + args, cwd=cwd, env=env, input=stdin, capture_output=True, text=True)
        r = run([str(root / "pentome/evaluate.py"), "selftest"])
        gate("G3 host assimilation: evaluate.py selftest", r.returncode == 0 and "READY_SCOPED_EXTERNAL_EVALUATION" in r.stdout)
        declared = json.loads(files["VERSION.json"]).get("tests", LEGACY_TESTS)
        missing = [t for t in declared if "pentome/" + t not in files]
        gate("G0 required inventory: every test the package declares is present", not missing, ", ".join(missing) or "%d tests" % len(declared))
        for t in declared:
            if t in missing: continue
            r = run([str(root / "pentome" / t)])
            extra = r.stdout.strip().splitlines()[-1][:120] if r.stdout.strip() else ""
            gate("G4 " + t, r.returncode == 0, extra)
        good = '{"op":"investigate","params":{"depth":3,"mode":"EXPLOIT","declared_class":"polynomial","observable":{"poly":[[3,0,1],[1,2,2],[0,1,1]]}}}'
        r = run([str(root / "pentome/evaluate.py"), "investigate"], good)
        out = json.loads(r.stdout) if r.returncode == 0 else {}
        stages = [s.get("stage") for s in out.get("stages", [])]
        gate("G5 geometry-first trace: valid request executes through the gateway", out.get("version") == "0.5-development" and bool(stages),
             " > ".join(str(s) for s in stages))
        for bad in ('{"op":"investigate","params":{"depth":3,"mode":"TYPO","declared_class":"polynomial","observable":{"poly":[[3,0,1]]}}}',
                    '{"op":"investigate","params":{"depth":9,"mode":"EXPLOIT","declared_class":"polynomial","observable":{"poly":[[3,0,1]]}}}',
                    'not json'):
            r = run([str(root / "pentome/evaluate.py"), "investigate"], bad)
            gate("G6 gateway refuses " + bad[:48], '"NOT COMPUTED"' in r.stdout)
        v = json.loads(files["VERSION.json"])
        gate("G7 version and state declared", v["engine_version"] == "0.5-development" and v["state"] == STATE and v["not"] == NOT_STATE
             and bool(v.get("package_version")), v.get("package_version", v["engine_version"]))
        if v.get("package_version", v["engine_version"]) not in Path(zpath).name:   # 0.5.6 (ChatGPT, R176): a renamed download is not a defect
            print("NOTE the file name %s does not carry the declared package version %s (a renamed download?); identify the package"
                  " by its SHA-256 and VERSION.json, not by its name" % (Path(zpath).name, v.get("package_version")))
        gate("G8 attribution follows the privacy rule", not any(private_name(files[k]) for k in files if not k.startswith(("documents/", "navigator/"))))
        if "pentome/examples.py" in files and "EXAMPLES.md" in files:
            r = run([str(root / "pentome/examples.py")])
            gate("G11 the worked examples reproduce exactly", r.returncode == 0 and r.stdout.encode() == files["EXAMPLES.md"])
        if "pentome/receipt.py" in files:
            r = run([str(root / "pentome/evaluate.py"), "receipt"], good)
            rr = json.loads(r.stdout) if r.returncode == 0 else {}
            rec = rr.get("receipt", {})
            gate("G12 outer receipt names this package", rec.get("package") == hashlib.sha256(files["VERSION.json"]).hexdigest())
            trip = json.dumps({"request": json.loads(good), "response": rr.get("response"), "receipt": rec})
            r = run([str(root / "pentome/evaluate.py"), "replay"], trip)
            ok = r.returncode == 0 and '"MATCH"' in r.stdout
            alt = dict(rr.get("response") or {}, outcome="WITHHELD")
            r = run([str(root / "pentome/evaluate.py"), "replay"], json.dumps({"request": json.loads(good), "response": alt, "receipt": rec}))
            gate("G13 replay: the request executed again matches its receipt, and an altered result does not", ok and r.returncode == 1 and '"MISMATCH"' in r.stdout)
        eng = root / "pentome/records/instrument_library/pentome_candidate_v05.py"
        if eng.exists():
            eng.write_bytes(eng.read_bytes() + b"\n# tampered\n")
            r = run([str(root / "pentome/evaluate.py"), "investigate"], good)
            gate("G9 fail-fast integrity: a changed engine file stops execution", '"NOT COMPUTED"' in r.stdout and "integrity" in r.stdout)
    passed = sum(g["ok"] for g in gates)
    print(json.dumps({"passed": passed, "total": len(gates), "state": STATE if passed == len(gates) else "NOT READY", "not": NOT_STATE}))
    return 0 if passed == len(gates) else 1


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "build":
        build(sys.argv[2])
    elif len(sys.argv) == 3 and sys.argv[1] == "verify":
        sys.exit(verify(sys.argv[2]))
    else:
        raise SystemExit(__doc__)
