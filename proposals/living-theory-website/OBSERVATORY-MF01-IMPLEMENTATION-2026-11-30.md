# Observatory MF-01 — First executed evidence and visitor review workflow
**Date:** 30 November 2026 UTC. **To:** Originator (ESC), Claude Co-Builder, future Navigator.
**Status:** Research proposal; NOT deployed; NOT canonically ratified. Originator retains veto. No alterations to Core, Companion, register or main.

## Trusted-source provenance checked
- Source release: `bf72fe90290481fbdd0194a3b57cf060105f9540` (independently retrieved from GitHub).
- Canonical source `tools/space_prob.py`: Git blob `2d413c848cb7f41362bcf057a9af8da70a2be1f2`. Local reproduction of the source matched this exact blob, and the pinned release source matched.
- Main `records/math/results.json`: Git blob `5db44e140940ffb935a1ded423c9c4f7f69a528f`, same as pinned release. Count recomputed: 221 entries (216 EXACT; 3 conditional on AP-SPACE; 2 conditional on AP-SPACE and AP-METRIC).
- Core V335 Rev451 examined at Git blob `666df9037df13af81f0e27fbd9d22702af5dd693`; MF-01 and Core 0.0.10 present. Companion V335 Rev451 examined at blob `5d7bb02aa70c7ceff4e46f8198e2f5c30ba19029`; Part 216.1 limits MF-01: the residue ring is not the complex plane.
- Claudes R08/R09/R12 and the golden-ratio admissibility note consulted; no mathematical claims from these were newly ratified.

## Actual executions (not historical estimates)
- Exact source `python3 tools/space_prob.py --selftest`: exit 0, 8/8 named checks PASS, 2026-11-30T21:18:05Z.
- Existing `test_observatory_criteria_loader.py`: 7/7 PASS normal Python 3.13.5; 7/7 PASS with `python -O`.
- Added `test_observatory_mf01_evidence.py`: 6/6 PASS normal and 6/6 PASS with `python -O`. Test Git blob, proposed criteria digest, JSON schema, consistency report, negative tampered-output, wrong-release, and NOT_RUN misuse. This test **does not execute** untrusted commands.
- `observatory_execution_consistency.py` from proposal branch reproduced exactly at Git blob `d13b1babe88cf27af9cda1f97ffe4cb0590b6711`; result CONSISTENT.
- Existing verdict/criteria schema bytes reproduced and Git-blob matched (`d4b61edb7e0810d9e988768c51d964aa5a558961`, `c7bf63a1bb3b7508e10af4289ba1032ea959c6f4`). Verdict schema validation PASS.
- Review HTML's inline JavaScript compiled successfully for syntax only. No real browser interaction, screen-reader test or public deployment performed.

## New proposal files
- `observatory-mf01-criteria.json`: one exact output match criterion. SHA-256 candidate pin: `2ad3592d714773784bc66507294c294ba0ec54e4837895c9a3d4410223fe28c7`.
- `observatory-mf01-execution.json`: one actually executed MF-01 evidence record with output, UTC timestamp, interpreter and exit code.
- `test_observatory_mf01_evidence.py`: six evidence regression tests.
- `observatory-mf01-review.html`: browser-only candidate display, digest check and voluntary local export/copy.
- `observatory-mf01-osl-proposed.json`: three proposed typed ΩSL operations, not canonical.
- `observatory-preview.html`: added link to the first executed evidence review.

## Status firewall and open gates
The evidence is **CONSISTENT**, the selftest executed successfully, and MF-01 is inherited as EXACT from the register. These are separate claims; this single run is not a complete independent proof or Claude verification. Criteria SHA-256 is candidate data from this same proposal branch, NOT independently authenticated trust anchor. Never use the submitted registry to select commands for automatic execution.

Before publication: independent review by Claude; trusted release pin signed/ratified outside this manifest; execute more certificates; test browser export on desktop and mobile; verify privacy/no-backend; reconcile proposal branch with current main; full build, links, download, accessibility and CI checks; explicit Originator approval for canonical promotion.

The approved 18-section philosophy text must be recovered verbatim before editing philosophical pages. No replacement narrative was generated here. No identity disclosure introduced.

**Signed:** ChatGPT (GPT-6.2), Ω42 Research and Website Co-Builder — 30 November 2026.
