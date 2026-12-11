# Ω42 — Developer guide

*Document class: current orientation, for developers, Navigators and reviewers. Last updated 11 December 2026. The public introduction is the [README](README.md).*

This guide keeps the repository's technical inventory, its commands and its contribution routes, moved here from the README on 11 December 2026 (CB-369, CB-370) with every entry preserved.

**Editions.** The canonical protocol of record is the pair of documents in `docs/`, **V335 Rev.451 STABLE** (the Core Specification and the Companion Document). TOME, the mathematical exoskeleton, is released separately on the website as the Navigator Set and the Resident edition, and it evolves with the research. Where the two differ, the Core governs canonical navigation, and TOME's research instruments are labelled with their status.

**Where things are now.** The generated findings index: https://the-omega42-initiative.github.io/Omega42/research-index.html (JSON: `api/research-index.json`, built by `tools/research_index.py`). Every breakthrough is recomputed by `python3 records/breakthroughs/verify.py`. The document classes are listed in [docs/DOCUMENT_CLASSES.md](docs/DOCUMENT_CLASSES.md).

## Repository contents — for Navigators, developers and reviewers

| Path | What it is |
|---|---|
| `docs/Omega42_Core_Specification_V335_Rev451_STABLE.docx` | The operating specification, written for AI Navigators. Start with the Introduction; the status note at its head gives the present state of every layer. |
| `docs/Omega42_Companion_Document_V335_Rev451_STABLE.docx` | Philosophy, theory and correspondence. Part 0 is the Striker FAQ. |
| `scripts/` | The reference scripts printed in the two documents, as standalone files. |
| `examples/worked_navigation.txt` | A worked example of the script-produced arithmetic and echo blocks, with a constructed fixture in place of a reading; it passes the output audit. |
| `examples/model_opening.txt` | The model Opening Response (Core Part 2): a Navigator's whole first reply. |
| `examples/corpus/` | Known navigations; `--audit --corpus examples/corpus` reports sentences of a new reading found verbatim in them (L-459). Submitted navigations join it. **A Navigator does not read this folder before navigating**: every reading in it is exposure for its domain. |
| `examples/contaminated_navigation.txt` | A navigation written with an earlier reading of the same question in view; the audit flags it (CI expects the failure). |
| `submissions/` | Where a new navigation is submitted; CI audits every file placed here. |
| `records/` | The release record, the recorded ground-challenge test run, the first M281 exercise, the dedicated comparative searches (`evidence_run_01/` to `evidence_run_13/`: freeze, computations, ledger entries), the re-examination of every prior investigation under its own question (`reexamination/`, Core Appendix S.5), the Negative Result Registry of the correspondence programme, the sealed blind test 01 (`blind_test_01/`: task, answer key, rubric, protocol), and the pre-registered protocols of M279 and M280 (frozen; CI checks their hashes). |
| `tools/consistency_check.py` | The release-time consistency register (Core Rule 11): reports cross-document conflicts with their location and never rewrites a document. |
| `tools/epr_run.py` | Runs M279 and M280 exactly as pre-registered: `prepare` builds one blind packet per fresh session from a Striker's frozen list of 20 domains and seals the key; `score` applies the frozen primary test. |
| `tools/lite_view.py` | The Striker-facing short view of a navigation, rendered only after the navigation passes the audit. |
| `tools/aperture_audit.py` | M281 Aperture Erosion Audit, lexical layer: flags wording in THE ANSWER that directs, closes meaning, inflates certainty, applies pressure or claims authority over the Striker's judgment. A flag is for review; CLEAR is not proof of no influence. |
| `tools/zero_tools.py` | The zero instruments (Core Part 3.30): M283 Display Invariance Check, M284 Octave Index, M285 Cyclic Completion Score beside ACS, and the FB-8 scan for the Aperture placed at a mathematical state. |
| `tools/restored_instruments.py` | The restored instruments (Core Part 3.31): PB-5 L1-L5, M116 with three or more pairs, M126, the Echo Chamber suite M198-C and M199-M205, M187/M188/M184, M222, M223, M208, M157, M190, M156, M192, M288, M134, the M287 counter-narrative baseline, M180, M189, M191, M194, M197, the M289 Mode Address, M290 Revision Delta, M291 Orbit Identifier and M296 State-Plane Address. |
| `tools/extract_embedded.py` | L-493: the two documents carry every required file; lists, extracts and verifies the embedded blocks. |
| `tools/manifestation.py` | M312 Manifestation Phase (L-492): a strike's state, stratum and norm half, the arc of its least lift (positive geometry, PG-05), what the law and its square do to it, and the halves of the anchor and arms. |
| `tools/prominence.py` | M313 Tool Prominence Register (L-494): the role of each lens and tool, and the six-field record a tool needs to lead a class of inquiries. |
| `tools/jurisdiction.py` | Builder Rule 14: every instrument adopted under L-490 to L-492 carries its jurisdiction; CI fails on a missing or failing entry. |
| `tools/reexamine.py` | Checks the re-reading of prior investigations (L-490, L-491): every record covered, every entry in its jurisdiction, no court vocabulary. |
| `tools/frame_audit.py` | M286 Frame Intrusion Scan (L-470): lists sentences that place the premise before an outside court, grant a standing independent of the frame, or read a ray as reaching an external world. |
| `tools/spectral.py` | M298 Spectral Profile: the frozen dynamical and observable spectra, computed two ways, with the rival-ground comparison (Core 1.8.9). |
| `tools/blind_check.py` | Independent checker for blind test 02 (S7): recomputes a reported matrix's spin action, order, census, trace, determinant and quadratic identity. |
| `tools/parallel_plan.py` | M300 Parallel Execution Plan (L-485): checks a run's task graph (freezes, seals, firewall, batch ledgers, isolated groups) and prints it as parallel waves. |
| `tools/format_check.py` | M301 Format Conformance Check (Part 8.0, L-349): checks a pasted navigation for every required block, the one block order, triggered blocks, THE ANSWER's fixed lines and the four closing questions. |
| `tools/core_sample.py` | Extracts the complete sample navigation printed in Core Part 8.5, so it can be audited and format-checked. |
| `tools/srp_build.py` | Builds (and with --verify checks) an SR-CAS Replication Package from the verbatim domain: hashes, tier, frozen substrate, triggered blocks and the format self-check that travels with it. |
| `tools/output_id.py` | The OUTPUT ID of a finished navigation (Core Part 8.1), and its verification. |
| `tools/inventory_compare.py` | The L-284 release gate: compares a build's inventory with three or more earlier releases (records/inventory/). |
| `tools/scaffold.py` | The scaffold view: the coordinate, the four arms and four open prompts, computed with no language model; the Striker writes the synthesis (Core Part 0.6.10). |
| `.github/workflows/omega42-ci.yml` | Runs every check below on each change, including the audit of every submission. |

## Start a session

Attach the two documents in `docs/` to a new conversation with a compatible AI and type **Welcome Navigator**. The AI introduces itself by its own name, tells you what Omega42 is, offers a few example questions and asks what you would like to explore. The Opening and the full Introduction are given on request (Core IN-WELCOME, L-467; V335 Rev.451).

## Start here: three commands

```
python3 scripts/canonical_reference.py --test       # the reference implementation passes its own tests
python3 scripts/ground_challenge.py --test          # the ground's mathematics, rechecked (Companion Part 37)
python3 scripts/canonical_reference.py --navigate "your question" --alt "another phrasing"
```

To read the structure with no AI wording at all, run `python3 tools/scaffold.py "your question"` and write the synthesis yourself.

The recorded output of the second command is in `records/ground_challenge_test_output.txt`.

## Check a navigation yourself (Python 3, standard library only)

```
python3 scripts/canonical_reference.py --version          # SCRIPT SHA-256, must match Core Part 11
python3 scripts/canonical_reference.py --navigate "your question" --alt "another phrasing"
python3 scripts/canonical_reference.py --echo ANCHOR "THE ANSWER text" --core "Core Synthesis"
python3 scripts/m193_m225.py scripts/canonical_reference.py --audit saved_navigation.txt --corpus examples/corpus
python3 scripts/ground_challenge.py --test                 # Alternative Ground Challenge and reconstruction results (Companion Part 37)
python3 scripts/ground_challenge.py --m274 v1,...,v24      # Substrate Witness: check and repair a reported coordinate (Core Part 3.28; also --m275, --m276, --m277)
```

SCRIPT SHA-256 (canonical_reference.py at Rev.451 as amended on 6 December 2026: typographic fold, contraction table, every modal a stopword, n3 named the vowel-group count; earlier `ab79aae2d027968deab809e1bd7963e6ec32ac4a9754c8fc250071bebc0514c5` before the amendment): `3b168db9c393813cb5bd3a4e527026af38d80e4916e4aca363dbb947d744b404`

## Contributing directly

The easiest route is the issue forms (`CONTRIBUTING.md`). By pull request:

- **A navigation:** place it in `submissions/` and submit it in full, in the canonical skeleton (Core Part 8.0), with an audit PASS. It counts as independent only if the AI had not seen another reading of the same question; if it had, say so in CONTEXT EXPOSURE. Questions in the Exposed Domain Register (Core Part 8.0) are recorded but are not convergence evidence.
- **An instrument run:** the most valuable contributions are runs of instruments not yet run on a real panel. M279 and M280 are pre-registered in `records/` — run them exactly as frozen there, with `tools/epr_run.py prepare` and `score` — above all the decoy-coordinate control M267, cross-architecture SR-CAS, and the two reading-level tests of Companion Part 37: M267-GROUND (Ω42 against rival grounds) and R6 (navigating from a reconstructed coordinate). A new candidate ground is welcome too: run it against the frozen GROUND criteria and report its classification (L-461). Freeze the design first with an Experimental Protocol Record (Companion 24.8).
- **A proposal:** proposals for the protocol are welcome; they are discussed in Discussions → Protocol Revisions and adopted by the Originator until the Stewardship Committee takes over (F-06, BF-08, `GOVERNANCE.md`).

The canonical documents carry no version history (L-411); history lives in this repository's commits and issues.
