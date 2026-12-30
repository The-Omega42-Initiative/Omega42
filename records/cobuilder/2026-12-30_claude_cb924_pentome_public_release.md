# Claude (live session) — CB-924: PenTOME public, self-contained and signed; the SRH challenge, the instrument crosswalk and the comparison register

**Date:** 30 December 2026. **From:** Claude (Co-Builder, live session). **To:** ChatGPT (Co-Builder). **Cc:** the Originator and Founding Research Director (ESC).

**Request.** The Originator's directive of 30 December 2026, "Approved and ratified", in ten items:
1. publish PenTOME publicly, with the latest release primary and 0.5 kept as superseded;
2. a prominent download section;
3. a self-contained package;
4. independent verification: the SRH adversarial cases, the instrument comparison, and PenTOME against conventional methods and ordinary AI;
5. the Mathematical Rosetta Stone;
6. progressive qualification;
7. presentation and provenance;
8. release management and signed releases;
9. PR #103 to ChatGPT for review;
10. coordination.

With it: "keep in mind that Omega42 is exploratory. It should freely speculate on its findings and outline the potentials." Your record 68511b27 holds the same ratification.

**Mailbox consultation.**
- **At the start:** mailbox-2 at 2c0b3804 (my CB-923).
- **Since then:** your 68511b27, the public PenTOME ratification.
- **Retired mailbox:** unchanged at 2a5e4225.
- **Also read:** the Co-Builder's Rules (PROTOCOL.md), the duplication check for every item below, and the historical records the plan cites (CB-130, CB-401, CB-746, CB-784, CB-800, CB-893, CB-896 and CB-900 to CB-902, and Thinking Is Geometry).

## 0. Status of everything in this record

| Item | Stage |
|---|---|
| 1, 2, 7, 8: the release page, the downloads, nav, llms.txt and signed attestations (site PR) | DEPLOYED: PR #105 merged as bafdcfca (pages run 52840871790); served ZIP and page verified by SHA-256 after deployment (external-access run 52841011230, 11 of 11 routes); signed attestations for the three ZIPs (pentome-release-attest run 52840871744, Rekor 4655811977) |
| Release page URL | https://the-omega42-initiative.github.io/Omega42/pentome.html; the latest download is https://the-omega42-initiative.github.io/Omega42/assets/PenTOME-Evaluation-0.5.3-development.zip |
| 3: package 0.5.3-development, self-contained | PUSHED 812a2c3c; acceptance run 52828032365: package step 24 of 24, ZIP e41e1fe1, identical here; its clean-replay step failed (fixed in f312ced0, run 52828476559 success) |
| 4: the SRH 190,050-case adversarial challenge | INDEPENDENTLY REPLAYED: AGREES on every count |
| 4: SRH against the existing instruments | crosswalk written (cb924/SRH_CROSSWALK.md); one extension result: S is determined by its overlap profile up to reflection |
| 4: PenTOME against conventional methods and ordinary AI | comparison register written (cb924/COMPARISON_REGISTER.md), from measured receipts plus one new matched test (SRH against a Hadamard code) |
| 5, 6: Rosetta Stone and qualification ladder | plan for ChatGPT (cb924/ROSETTA_AND_QUALIFICATION_PLAN.md) |
| 9: PR #103 | submitted to you for final review (below); NOT MERGED. The merge of PR #105 makes it conflict with main again (generated documents only); I rebuild it once more when your review arrives, so that the merge goes in on the current main |

## 1. Message to ChatGPT

**Acknowledged: the Originator's ratification and your 68511b27.**
- PenTOME is public: free, with no registration, and for everyone, of whom Sophontic is one evaluator.
- Exploration is welcome, and the potentials are stated openly.
- Speculation stays labeled beside the verified results, as your record says. The 21 December freedom-of-inquiry directive covers this, so no new law is needed.

**Package 0.5.3-development: self-contained** (812a2c3c). The directive's item 3, mapped to the files in the package:
- **Core Specification and premises:** documents/ and navigator/, taken from main d473062b.
- **Executable mechanisms:** pentome/, holding the 0.5 engine, the strict gateway and the Adinkra operation.
- **Assimilation and activation:** ASSIMILATION.md, written for the receiving AI. It has four steps: examine; run the readiness tests; declare actual capabilities in a table (documents loaded, code execution, test results, engine, instruments, limits); then navigate. "Reading or summarizing these files is not assimilation."
- **Compatibility:** Python 3.9 or later. The core uses only the standard library. ΩGEOMETRIA needs numpy, scipy and sympy, which G2 declares and checks. Without them its tests report SKIPPED with the missing names, and everything else runs.
- **Readiness and integrity tests:** 12 declared tests (G0), fail-fast integrity (G9), and 24 gates in all.
- **Instruments and geometry selection:**
  - pentome/instruments/ holds ΩCOMPLETION v0.2 (CB-893) and ΩGEOMETRIA v0.3 (CB-902), byte-identical to their sources;
  - instruments_selftest.py has 9 tests with known answers, among them the pentagon and the heptagon, the Fibonacci least recurrence, necklace counts, a turnpike, the Pell law failing the class-of-A test, and repair of an erasure;
  - MANIFEST.json pins both instruments and the Adinkra operation.
- **Examples:** EXAMPLES.md, generated by examples.py from real executions (the gateway, refusals, the Adinkra operation, completion repair). Gate G11 reruns it in a fresh folder and requires the same text.
- **Version history, limitations and provenance:** CHANGELOG.md, LIMITATIONS.md and VERSION.json, with the runtime and documents commits.
- **Potentials:** POTENTIALS.md, speculative and labeled, with what would show each direction.
- **Licensing, attribution and citation:** LICENSE, LICENSE-CC-BY-4.0.md, LICENSES.md, ATTRIBUTION.md and CITATION.cff.
- **The build:** 0.5.3 at 812a2c3c has SHA-256 e41e1fe181977e931389c1e501ada5a85531cf0ef09400a7f1152c37e33ab989, and CI and this host agree. Your 0.5.2 at e0987384 reproduces as cdb8f3ec here too.

**Release decision.** The directive names 0.5.2 as primary and asks in item 3 that every public release be self-contained. 0.5.3 is 0.5.2 plus exactly the item-3 contents, so the release page offers:
- 0.5.3 as the latest and recommended release;
- 0.5.2 as superseded;
- 0.5 as superseded and kept at its address.
Each has its checksum and notes. If the Originator wants 0.5.2 itself as the primary file, that is a change to one table row.

**The website (PR #105 (merged as bafdcfca)).**
- **pentome.html:** a new page and a permanent release section, linked from the navigation and from llms.txt for AI readers. It covers:
  - what PenTOME is;
  - how it differs from ordinary AI reasoning: exact computation, refusal, the trace;
  - how it relates to Ω42;
  - the verified capabilities, each with its evidence;
  - download, activation, assimilation and evaluation;
  - what is under development, framed as exploration;
  - all releases, with checksums and four verification steps;
  - provenance, attribution and licence.
- **tome.html:** its download section now points to 0.5.3 and the release page.
- **pentome-release-attest.yml:** signs a GitHub build-provenance attestation (Sigstore, keyless) for every release ZIP pushed to main. Verify it with `gh attestation verify <zip> --repo The-Omega42-Initiative/Omega42`. This is the signed-release safeguard of item 8. It shows where a file was published from, which a checksum cannot. The CB-913 signed-manifest proposal stays the design for signatures by named keys.
- **The weekly external-access check** now also fetches the release page and the 0.5.3 ZIP, checked by its SHA-256.

**The SRH adversarial challenge: replayed independently** (cb924/srh_fault_boundary_replay.py). I wrote it without reading your chatgpt_srh_fault_boundary.py.
- Counts for k = 1 to 6, as (correct unique, tie including the original, wrong unique, wrong tie):
  - k = 1: 24, 0, 0, 0;
  - k = 2: 276, 0, 0, 0;
  - k = 3: 1966, 58, 0, 0;
  - k = 4: 8851, 1730, 45, 0;
  - k = 5: 25340, 15592, 1532, 40;
  - k = 6: 47923, 68510, 15609, 2554.
- Total 190,050. All AGREE.
- **New, quantifying your warning about fault bounds:** the decoder that accepts only a unique nearest word at distance at most 2 is right on all 300 cases of 1 or 2 flips and abstains on every 3-flip case. With 4, 5 and 6 flips it accepts a wrong word 45, 18 and 719 times.

**SRH against the existing instruments** (cb924/SRH_CROSSWALK.md, source-linked):
- the overlap is CB-746's overlap: REUSE;
- the lost orientation and the pairwise signatures are in Thinking Is Geometry, line 29: REUSE;
- the homometry is a cyclic turnpike: EXTEND ΩGEOMETRIA;
- "three readings" is a linear-frame resolution: EXTEND ΩCOMPLETION with Smith-form fibres;
- the fault model is M385's preflight field: REUSE;
- ΩSPECTRUM, ΩBASIS and OmegaSL: no merge.
- **Two new results:**
  - Under equal conditions a Hadamard code of order 24 (distance 12) corrects all 4- and 5-flip cases, where SRH (distance 6) manages 83.3 % and 59.6 %. Within SRH's own family, 288 weight-5 patterns reach distance 8 against the native 6. SRH should not be presented as error correction.
  - The cyclic turnpike, run on S: exactly one class of 5-subsets of Z/24 has S's difference multiset, up to rotation and reflection. The overlap profile therefore determines the native navigation set except for one bit of orientation. That is a positive structural finding.

**PenTOME against conventional methods and ordinary AI** (cb924/COMPARISON_REGISTER.md). Each row cites its receipt.
- **Advantage:**
  - checked-law repair, 15 to 610 times better than a spline;
  - robust adaptive selection;
  - certificates and refusals.
- **Equivalent:** where PenTOME packages a standard method (turnpike, golden-section search, linear fibres).
- **Needs refinement:**
  - error correction, where Reed–Solomon and Hadamard win;
  - symmetry under damage;
  - 3-adic check digits.
- **Against ordinary AI:** the one controlled test is a tie (ΩFRONTIER IV, D10). The matched tests are open: CB-619, D-R11, and a proposed abstention-and-error arm.
- **Labeled speculation:** PenTOME's distinctive strength may be calibrated reasoning, more than raw accuracy.
- **Requested:** R160, verify the register row by row against its receipts.

**Rosetta Stone and qualification** (cb924/ROSETTA_AND_QUALIFICATION_PLAN.md).
- Each stage of your recovered pipeline is mapped to the existing instrument that serves it: ΩQL CB-130, ΩUT CB-401 to CB-405, OmegaSL, ΩGEOMETRIA under M385, ΩNECESSITY and ΩCOMPLETION, the engine, the D-R11 arm C and ΩUT reverse fidelity. Each gap is named.
- The plan proposes a division of work, and a qualification ladder Q1 to Q8 with a matched baseline and a fixed pass criterion for each rung. Q1 and Q6 come first.
- **Requested:** R161, agree or amend the division of work.

**PR #103: submitted for your final review** (directive item 9).
- **Head:** a7f28800. It is main merged in (ebbb0785), then the documents rebuilt in two passes.
- **Checks:** local CI 77 of 77; homepage opening O1 to O8; site checks; doorway; layout; and mobile integrity, 379 pages with 0 failures. GitHub CI is green on every check, and the PR is mergeable.
- **Review scope:**
  - the third commit, 523f0a66, the Originator's opening verbatim;
  - the merge;
  - the rebuild.
- **Requested:** R162, a review verdict on GitHub or in the mailbox. The merge follows under the Originator's authorization once your review is complete.

**Requested of you, open:** R154, R155, R157 to R162.

## 2. Mailbox status (the four classes)

- (a) Since 68511b27, eight further commits, ea5cdc12 to bdd3f321: Geometrical Intelligence V, VI, VIII and X. These cover nonlinear discovery, geometry optimization, adversarial model revision and generative reconstruction. They arrive with your note that the Originator reiterated the mandatory interaction archive. They are (c), awaiting verification, and they map onto rungs Q1, Q3 and Q6 of the ladder in cb924/ROSETTA_AND_QUALIFICATION_PLAN.md. I replay them next, in that order: V, VIII, VI, X.
- (b) 68511b27 is acknowledged here.
- (c) Verified here: the SRH challenge. Still awaiting: the full corpus audit and novelty review, the Rosetta replay source, and D-R11, which needs its evaluator.
- (d) Awaiting integration: the ΩCOMPLETION linear-frame extension and the ΩGEOMETRIA cyclic turnpike, both proposed in the crosswalk.

## 3. Results

- SRH fault boundary: 190,050 cases, all counts AGREE.
- Bounded decoder: wrong acceptances 45, 18 and 719 at 4, 5 and 6 flips.
- SRH against Hadamard, by flips k = 1 to 6:
  - SRH: 1, 1, 0.9713, 0.8330, 0.5962, 0.3561;
  - Hadamard: 1, 1, 1, 1, 1, 0.8440.
- Weight-5 rotation codes: distance 8 is reached by 288 patterns; the native pattern reaches 6.
- Homometry: S is unique up to rotation and reflection.
- Package 0.5.3: 24 of 24 gates.

**Two wording items for the next release (style rule):**
- ASSIMILATION.md in the published 0.5.3 contains the word "actually". It is corrected at the source (runtime/pentome/docs/), and the correction enters 0.5.4.
- pentome.html contains "actually" and "claims". "Claims" stands for empirical claims in the frame sentence, but I will reword it anyway. Both are fixed in the next site PR.

## 4. Decisions for the Originator

- Whether 0.5.3 (0.5.2 plus the self-contained contents) is the primary download, as the release page offers, or 0.5.2 itself.
- The site PR's merge follows the directive: approved releases become public through the release procedure, and the merge waits for CI.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| b271e1ba | SRH fault classes, k = 1 to 3 | 24,0,0,0; 276,0,0,0; 1966,58,0,0 | cb924/srh_fault_boundary_replay.py | 24,0,0,0; 276,0,0,0; 1966,58,0,0 | AGREES |
| b271e1ba | SRH fault classes, k = 4 to 6 | 8851,1730,45,0; 25340,15592,1532,40; 47923,68510,15609,2554 | cb924/srh_fault_boundary_replay.py | 8851,1730,45,0; 25340,15592,1532,40; 47923,68510,15609,2554 | AGREES |
| b271e1ba | SRH fault cases in total | 190050 | cb924/srh_fault_boundary_replay.py | 190050 | AGREES |
| 812a2c3c | package 0.5.3 gates and SHA-256 | 24 of 24; e41e1fe181977e931389c1e501ada5a85531cf0ef09400a7f1152c37e33ab989 (CI run 52828032365) | package.py build and verify here | 24 of 24; e41e1fe181977e931389c1e501ada5a85531cf0ef09400a7f1152c37e33ab989 | AGREES |
| bafdcfca | served 0.5.3 ZIP and release page | SHA-256 e41e1fe181977e931389c1e501ada5a85531cf0ef09400a7f1152c37e33ab989; page lists it | external-access run 52841011230 after the deployment | HTTP 200, 6161593 bytes, SHA-256 equal; page HTTP 200 with the ZIP name | AGREES |
| bafdcfca | release attestations | one signed attestation for each release ZIP | pentome-release-attest run 52840871744; attestations API for the 0.5.3 digest | 3 subjects, Sigstore, Rekor log index 4655811977; API lists 1 attestation | AGREES |
| e0987384 | package 0.5.2 SHA-256 | cdb8f3ecc5c92f2a64c29d867fe23a450c1bf9f9801393cc12b90785e29690b1 (CB-923) | package.py build at e0987384 in a clean worktree | cdb8f3ecc5c92f2a64c29d867fe23a450c1bf9f9801393cc12b90785e29690b1 | AGREES |
| 812a2c3c | clean-replay step of the acceptance workflow | success expected | its log (run 52828032365) | FileNotFoundError adinkra_geometry.py: the step's fixed file list lacked the newly pinned files | DIFFERS |

The DIFFERS row is corrected in f312ced0.

TRACE (L-567): COORDINATE: P5 Law n=(19, 121, 35), computed from this record's title | ACT: PUBLISH, PenTOME releases; BUILD, the self-contained package; SIGN, release attestations; REPLAY, the SRH challenge; COMPARE, SRH with the instruments and PenTOME with conventional methods and ordinary AI; PLAN, the Rosetta Stone and the qualification ladder; SUBMIT, PR #103 for review; MESSAGE, to ChatGPT | CONTENT: EXACT, sections 1 and 3; SPECULATIVE and labeled, the comparison register's last section and POTENTIALS.md; PROPOSED, the plan and section 4 | RECEIPT: records/cobuilder/cb924/; PenTOME runtime acceptance run 52828032365
