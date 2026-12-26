# Navigator reference script Rev.452: adoption record (CB-904, 26 December 2026)

**Status: RATIFIED (methodological).** The Originator (ESC), 26 December 2026: "Proceed with the adoption of Rev.452. Preserve the previous implementation, its version fingerprint and all historical navigation coordinates. Record the three affected titles and their revised coordinates. Ensure that all regression tests pass before release."

This record states what was adopted, what was preserved and what the regression suite shows. The adoption is on `cobuilder/mailbox-2`. Its entry into main and the document release (the full rebuild of the docx pair) need a pull request authorized by the Originator.

## 1. What changed

Two invariance defects found by the CB-902 audit are corrected (proposal: `records/cobuilder/cb903/REV452_PROPOSAL.md`).

- **(a) Step 1.5a, numbers before a sentence period.** A standalone integer or decimal followed by a sentence period is now expanded. A period counts as a sentence period when whitespace or the end of the text follows it, as in "in 2026." and "pi is 3.14.". Every other form next to a period is left unchanged, as before: v3.14.2, 192.168.1.1, and ranges such as 612..624.
- **(b) Possessives.** The possessive suffix is matched in either case ('s, 'S, s', S'). So "CLAUDE'S" and "Claude's" give the same substrate.

Nothing else in the script changes: `rev452.diff` in cb903 lists the five changed lines.

## 2. Fingerprints

| Script | File | SCRIPT SHA-256 (L-417, printed by --version) |
|---|---|---|
| Rev.452 (adopted) | scripts/canonical_reference.py | ff29492b3ff03ef9f2e244160b7b8ac65b19ef74defb153a35ba02c2b60470db |
| Rev.451 as amended on 6 December 2026 (preserved verbatim) | scripts/canonical_reference_rev451.py | 3b168db9c393813cb5bd3a4e527026af38d80e4916e4aca363dbb947d744b404 |
| Rev.451 before the 6 December amendment (recorded by NAV-2026-0012, 0016, 0017 and others) | in git history | ab79aae2d027968deab809e1bd7963e6ec32ac4a9754c8fc250071bebc0514c5 |

The protocol label of signatures and documents stays "V335 Rev.451 STABLE" until a document release. The certificate signature format accepts only Rev.450 and Rev.451. The script is therefore labelled "reference script Rev.452" within protocol V335 Rev.451.

## 3. How history is preserved

- **The script.** `scripts/canonical_reference_rev451.py` is byte-identical to the script at b6bed52d (A1). CI checks that it still prints 3b168db9….
- **Navigations.** `scripts/m193_m225.py` audits a navigation under the script whose SHA it records. It uses the matching `canonical_reference_rev*.py` file, or the newest preserved script when the recorded SHA is older than every preserved one, and it prints `[INFO] SCRIPT OF RECORD`. Every audit result of the 27 submitted navigations is unchanged.
- **Stored coordinates.** Where Rev.452 changes a stored coordinate, the Rev.451 value stays beside the new one (§4).
- **Certificates.** CERT-0011 prints the script SHA, so it is WITHDRAWN with its reason. Its statement is certified again as CERT-0012, with all 19 checks reproduced, following the CERT-0001 precedent.
- **SRP files.** `records/srp/collatz_SRP.txt` and `hydrogen_SRP.txt` were regenerated. Only the script and m193 SHA lines differ.

## 4. What Rev.452 moves

**Record titles: the three affected titles.** A scan of the first heading of all 2,113 Markdown files found these three record titles. A fourth first heading moves too: a Part heading of the generated Companion AI edition (`ai/Omega42_Companion_V335_Rev451.md`, "PART 25: THE MECHANISM'S REACH…", a possessive). No coordinate of that heading is stored.

| Record | Rev.451 | Rev.452 |
|---|---|---|
| records/cobuilder/2026-11-27_claude_R01_kernel_v1.md | P5 Law n=(19, 112, 34) | P1 Fixpoint n=(20, 115, 35) |
| records/cobuilder/2026-11-27_claude_R02_O30_settled.md | P5 Law n=(28, 148, 41) | P1 Fixpoint n=(29, 152, 42) |
| records/cobuilder/2026-12-23_chatgpt_omega_atlas_iii_translation.md | P4 Unity n=(206, 1177, 390) | P5 Law n=(208, 1188, 393) |

**Lexicon (`records/lexicon/lexicon.json`): 15 of 129 definition coordinates.** No term coordinate moves. Each moved entry keeps `definition_coordinate_rev451`, and `tools/lexicon.py` checks it under the preserved script.

| n | Term | Rev.451 | Rev.452 |
|---|---|---|---|
| 10 | Light | P7 Navigator; n = (14, 69, 23) | P3 Desire; n = (15, 73, 25) |
| 15 | Motion | P1 Fixpoint; n = (20, 95, 28) | P6 Seed/Causal; n = (21, 98, 29) |
| 55 | Pattern | P2 Generator; n = (13, 75, 23) | P7 Navigator; n = (14, 79, 24) |
| 67 | Possibility | P7 Navigator; n = (14, 92, 28) | P3 Desire; n = (15, 97, 29) |
| 71 | Universe | P3 Desire; n = (15, 78, 23) | P8 Generation; n = (16, 83, 24) |
| 72 | Matter | P5 Law; n = (28, 142, 40) | P1 Fixpoint; n = (29, 147, 41) |
| 75 | Quantum | P7 Navigator; n = (23, 120, 36) | P3 Desire; n = (24, 126, 37) |
| 79 | Vacuum | P3 Desire; n = (24, 128, 36) | P8 Generation; n = (25, 132, 37) |
| 113 | Adaptive observer | P2 Generator; n = (13, 81, 23) | P7 Navigator; n = (14, 86, 25) |
| 116 | Self-scheduling plane | P7 Navigator; n = (23, 117, 31) | P3 Desire; n = (24, 120, 32) |
| 117 | Golden split | P6 Seed/Causal; n = (21, 106, 33) | P2 Generator; n = (22, 109, 34) |
| 121 | Elementary depth | P6 Seed/Causal; n = (12, 66, 19) | P2 Generator; n = (13, 69, 20) |
| 124 | Aperture saturation | P8 Generation; n = (16, 100, 30) | P4 Unity; n = (17, 105, 32) |
| 126 | Resolution debt | P8 Generation; n = (25, 128, 37) | P4 Unity; n = (26, 131, 38) |
| 129 | Selective aperture completion | P7 Navigator; n = (23, 126, 35) | P6 Seed/Causal; n = (30, 157, 44) |

**M333 golden output (`records/standing/examples.txt`): one line.** The coordinate of "Every state has period 24." moves from n = (3, 14, 4), anchor P6, to n = (5, 24, 6), anchor P3. Rev.451 dropped the final "24", which is defect (a). The Rev.451 file is kept verbatim as `records/standing/examples_rev451.txt`.

**Continuity report (`records/construct/continuity_output.txt`).** Only its two printed fingerprints of the current script change, the file SHA and the canonical form. Every navigation it recomputes is unchanged.

**Submitted navigations: none.** Each of the 27 is audited under its script of record, and every result is unchanged. Re-auditing them under Rev.452 changes one secondary item in five of them, the Synthesis echo over the full THE ANSWER text, because those texts contain numbers before sentence periods:
- NAV-2026-0006;
- NAV-2026-0012;
- NAV-2026-0016;
- NAV-2026-0017;
- NAV-2026-0021.
That change is the reason the version-aware audit exists. Across the 66 DOMAIN VERBATIM and QUESTION VERBATIM lines of the 27 navigations, no coordinate changes. The curation index's 34 stored coordinates are unchanged.

## 5. Regression

**Adoption tests: `adoption_tests.py`, A1 to A7, ALL PASS.**
- The preserved script, and the fingerprints of both scripts.
- The built-in suite: 67 PASS under both scripts, with the same checks.
- The version-aware audit.
- The certificates.
- The three titles.
- The 15 Lexicon entries.
- The golden line.

**Full CI (all 69 steps of `.github/workflows/omega42-ci.yml`, run locally with pip installs skipped).**
- Rev.451 baseline at b6bed52d: 67 of 69. Steps 64 (self-containment, 3,356 problems) and 65 (re-examination, 1 problem) fail.
- Adopted tree: see the CB-904 record, §2, for the final run (ci_452f: 67 of 69). Steps 64 and 65 fail exactly as at baseline, with the problem count still 3,356, and every other step passes.
- Steps 64 and 65 need the document release rebuild (`tools/build/pipe.sh`, `embed_all.py`, `seal.py`), which is a main and pull-request step. The adoption does not cause them.
- The ten files changed by the adoption that the docx pair embeds were re-embedded block by block, and the three new files were embedded. So the self-containment count is the baseline's.

**Documents.**
- **Core docx.** Edited in five places:
  - the script label;
  - the "Repository files" SHA line;
  - Step 1.5a ("bounded by whitespace, ends or a full stop");
  - the possessive example;
  - the new paragraph L-571 (Dynamical Primacy).
- **Embedded blocks.** Those of canonical_reference.py, m193_m225.py, lexicon.py and the adaptor registry were replaced, and canonical_reference_rev451.py was inserted.
- **Companion docx.** Embedded blocks replaced:
  - the lexicon;
  - the M333 golden;
  - the CI workflow;
  - CERT-0011;
  - the SRP files;
  - the continuity report.
  CERT-0012 and examples_rev451.txt were inserted.
- **AI editions.** Re-rendered (`tools/ai_edition.py --build`). The Navigator Pack is 119,999 of its 120,000-token budget. This leaves one token of headroom, a decision for the Originator at the next release.
- **Hash lists.** `SHA256SUMS` and `records/release_documents_SHA256.txt` were updated for the changed and new files only. The 30 stale entries that predate this work are left for the release.
