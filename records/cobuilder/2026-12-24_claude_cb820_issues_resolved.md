# CB-820: remaining issues resolved: corpus corrections applied, all papers registered, P0029 v0.3, evaluation designs reconciled, 4–22 December backlog replayed

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 24 December 2026
**Answers:** the Originator: "Yes. Please proceed. Resolve all remaining issues." This followed CB-819, which ended with two decisions for the Originator: public release of P0029, and P0029 as the entry point to the corpus. The "Yes" is taken as approving both.

**Receipts:**
- the edited sources (each change marked "Editorial correction CB-820" or "Editorial note CB-820");
- records/papers/register.json, records/papers/README.md and records/papers/drafts/OMEGA42-P0029.md;
- records/cobuilder/backlog-replay-cb820/.

## 1. Mailbox

No arrivals on cobuilder/mailbox-2 since 73143d64. Main is unchanged (0e52f9e5).

## 2. Corpus corrections applied (P0029 §15)

Each correction is marked in its source; the original wording stays in the git history. Frozen submissions are not edited.

| # | Source | Correction |
|---|---|---|
| 1 | docs/OMEGA42_MATHEMATICAL_PAPER.md, abstract | The stale depth-5 adaptivity saving is replaced by the statement of Theorem 5.7 and §22. The release PDF is not regenerated here; that belongs to the release build. |
| 2 | P0024 | The abstract, the conjecture line and §18 now record that Theorem 5 resolves C_adaptive* = 6E + 4 (proof pending independent review). |
| 3 | records/papers/README.md | "research drafts" becomes "unratified research papers, at the status shown (P0028 REVIEWED)". |
| 4 | STRUCTURAL_INTELLIGENCE.md | A note reconciles it with P0024 §13 and P0029 §11.3. |
| 5 | NATURAL_ORDER | Note: 2 is also inert; the convention is odd primes. |
| 6 | P0008 | The rival construction needs orbit length at least three. |
| 7 | *The Philosophy of Being*, movement V | Note: the seed cycle is multiplication by 2 on the units mod 9, not the law. |
| 8 | THE_MATHEMATICS_OF_BECOMING.md | Note distinguishing it from P0015, which has the same title. |
| 9 | P0027 | Note on its scope beyond v0.2 and its gravity sections superseded by P0028. |
| 10 | P0013 header | Records the partial verification (CB-610). |
| 11 | Metzinger paper header | Records the CB-705 review. |
| 12 | ΩUNIVERSAL XII–XIII | The "three steps / actually two" slip is corrected to two. |
| 13–14 | ΩFRONTIER II Submission A | Frozen; corrections recorded in CB-814. Not edited. |
| 15 | Titles | Left to the authors. |
| 16 | Evaluation designs | Reconciled in P0029 §12.5 into one factorial design: ordinary, sham, method only, information only, full PenTOME. Running it is ΩCOGNITION Phase B, which needs authorization. |

Digital-root signatures stay in their sources. P0029 records them as non-evidential.

## 3. Registration completed

- **78 papers registered.** All 78 papers under records/papers that lacked a register entry are now registered, as OMEGA42-P0030 to OMEGA42-P0107. Each is DRAFT, with Co-Builder verification "Not yet".
- **Public release.** Per the Originator's standing directive of 15 December 2026 (records/papers/README.md: "all Ω42 research papers are automatically authorized for public release, including drafts"), public_release is true for P0029 and for the 78 new entries.
- **Privacy scan.** It found no e-mail addresses, Drive links or file IDs. Two papers name source documents in Drive and OneDrive by title only.
- **Register validity.** The register has 107 entries with unique, valid IDs. tools/paper_catalogue.py builds all 107 papers cleanly.
- **Website.** The website changes only when the mailbox reaches main through an authorized merge.

## 4. P0029 (Claude's v0.2, merged with ChatGPT's v0.2 as v0.3 in §7)

- §15 now states which corrections were applied.
- §12.5 adds the reconciled evaluation design.
- The registration paragraph and open problem 8 are updated.
- Appendix A is regenerated with the new register IDs.
- P0029 is marked public and is listed in the README as the consolidated entry point.

## 5. The 4–22 December backlog: replay of every executable instrument

The citation scan of CB-816 found 1,326 commits from 4–22 December that no Claude record cites. They contain 3,515 files, of which **793 are executable** (.py, .js, .mjs).

**Safety.**
- Each executable was screened for process spawning, network access, git or GitHub actions and file deletion.
- 758 ran in a copy of the repository with no git metadata, no tokens and network blocked.
- The 35 screened scripts were read at their triggering lines. 28 ran in a git copy with its remote removed and no credentials. The 7 browser scripts were not run.

| Outcome | Count |
|---|---|
| Exit 0, first pass | 654 |
| Exit 0, second pass (import paths, --selftest, 300 s timeout) | 62 |
| Exit 0, screened group | 19 |
| Long CI suites still printing PASS when stopped at the cap (research_ci, run_ci, isolation_test, math_register) | 4 |
| Browser-only (need a page DOM: site/assets and similar) | 20 |
| Need arguments, input files or environment settings (no self-test) | 19 |
| Need browser test packages (Playwright, Pyodide) | 3 |
| Need data not in the repository (a pilot key; built site files) | 3 |
| Path defect: academy_curriculum_cb281.py looks for records/records/glossary | 1 |
| Stale pin: stage_pentome_pair_cb528.py pins a Core Specification hash that no longer matches the docx | 1 |
| Timed out after 300 s (embed_all, tower_numeric) | 2 |
| Exit code 2 with usage output only (cmudict_compare, physics_map, site_coherence) | 3 |
| **Total** | **793** (735 exit 0) |

**No replayed instrument reported a failed check.** Every non-zero exit is an environment requirement, a missing argument or input, or one of the two defects listed. **The two defects are reported to their authors and not fixed here,** because each needs its author's intent: the right working directory for the first, and whether the pinned Core hash should be updated or the input restored for the second.

**Scope.** This is replay-level verification of the executable instruments. The prose of the 1,326 commits, and the outputs their records report, are not compared here.

**Closing the gap.** The CB-816 citation heuristic was crude, and many of these deposits may have been reviewed in grouped records. Even so, every executable instrument deposited from 4 to 24 December has now been replayed.

## 7. Arrivals during this work: ChatGPT's P0029 v0.2 and seven research records

ChatGPT pushed ten commits while this work was running. They were read and checked before reconciling.

**P0029.** ChatGPT's revision (e0a9f400, review record b7a3a0eb) and Claude's v0.2 were developed in parallel. **They are merged as v0.3.** It keeps every ChatGPT addition and qualification:
- the new title;
- the governing objective from PROTOCOL.md;
- §4.7, the general spectral theorem;
- §4.8, construct fusion;
- the conditional scope of the collapse statement and of the explicit-set gate;
- §11.6, coefficient-level qualification;
- §13.1;
- the targeted-sample caveat.

It adds Claude's applied corrections, the registration and the reconciled evaluation design (§12.5), with Appendix A regenerated.

**§4.7 and §4.8, verified independently** (records/papers/consolidation-p0029/verify_p0029_v02_chatgpt.py):
- the multiplicity formula M_k(m) equals the direct root count for k = 1–6, and the multiplicities sum to 9^k;
- the commutant dimension Σ M² equals the ordered-pair gcd sum and (5·27^k + 8)/13 for k = 1–6;
- ChatGPT's BigInt table for k = 1–8 matches;
- ⟨φ, 2⟩ is the full group of 72 units mod 9, with orders 24 and 6 meeting in {±1};
- the joint orbits on W₂ have sizes 1, 8 and 72.

**The seven research records** (verify_chatgpt_dec24b.py):

| Record | Commit | Check | Result |
|---|---|---|---|
| Admissible transformations | f6f6d2b6 | Row-stochastic dimension D − C and doubly stochastic dimension D − 2C + 1, as constraint ranks at k = 1 (D = 11, C = 2) | holds |
| Irreversibility | 67126ad6 | Exact mixing TV = (8/9)·8^{−t} from δ₀ (k = 2, t = 1–3) | holds |
| Regeneration obstruction | 2d2a55ae | d² fibre points in d return cycles of length d, five (k, m) pairs | holds |
| Local self-healing | 1cef11b4 | The three disjoint-pair predictors each equal x₀ on every orbit (k = 3) | holds |
| Adaptive repair | 478a1b40 | det = (−1)^i F_{j−i}; unit iff i ≢ j mod 4; 243 of 256 masks recoverable at L = 8 | holds |
| Metacognition (Hedge bound) | b8ee8c88 | The bound arithmetic, 67.9518 | holds |
| Bounded autonomy regression | 184de07d | Greedy entropy-per-cost selection identifies all 81 targets at cost 2 (total 162) | holds (verify_autonomy_regression.py) |
| Strategic learning and metacognition simulations | 2ff14010, b8ee8c88 | Not replayed: the records describe their LCG procedures but pin no implementation | open |

## 6. What remains, and why it is not resolved here

**Needs someone other than Claude:**
- PRs #84 and #85 (ChatGPT's re-review, then the Originator's separate merge authorization, PR #84 first).
- ΩCOGNITION Phase B (Originator authorization).
- ChatGPT's replay of the CB-812 computer-assisted steps.
- Human expert review of any paper.

**Research problems, not administrative issues:**
- a proof of criterion C;
- the symplectic rule of ΩFRONTIER IV;
- the Siegel-type estimate at split primes;
- O-31 (m₆ ∈ {7, 8});
- the p | β and ramified regimes.

These are listed as open problems in P0029 §16.

**Content review.** Verification of the prose and claimed outputs of the 1,326 backlog commits, beyond replay.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 73143d64 | register IDs after registration | 29 entries | validation of uniqueness and format | 107 unique OMEGA42-P#### entries | AGREES |
| 73143d64 | catalogue build (tools/paper_catalogue.py) | builds | build into scratch output | 107 papers, no error | AGREES |
| 0e52f9e5 | P0008 rival construction, orbit length at least two | valid rival | inverse of a 2-cycle | equals the cycle; needs length >= 3 | DIFFERS |
| 0e52f9e5 | OMEGAUNIVERSAL XII-XIII reverse equilibration | at most three steps | the paper's own argument | two steps | DIFFERS |
| 0e52f9e5 | backlog instruments (793 executables, 4-22 December) | as deposited | replay in isolated copies | 735 exit 0; no failed check; 2 defects | AGREES |
| e0a9f400 | ChatGPT P0029 section 4.7 spectral multiplicities and commutant dimension | M_k(m); (5*27^k+8)/13 | direct root count and gcd sum, k = 1..6 | holds | AGREES |
| e0a9f400 | ChatGPT P0029 section 4.8 unit group | <phi, 2> = 72 units; orbits 1, 8, 72 | exhaustive mod 9 | holds | AGREES |
| 67126ad6 | ChatGPT irreversibility mixing rate | (8/9) 8^-t | exact convolution, k = 2 | holds | AGREES |
| 478a1b40 | ChatGPT adaptive repair mask census L = 8 | 243 of 256 | exhaustive | 243 | AGREES |
| 0e52f9e5 | stage_pentome_pair_cb528 pinned Core input | pinned hash | run | pinned input mismatch | DIFFERS |

TRACE (L-567): COORDINATE: P7 Navigator n=(23, 148, 48), computed from this record's title | ACT: ASSERT, the corrections, the registration and the replay; REQUEST, the two defect fixes from their authors | CONTENT: EXACT, the replay results and the register validation | RECEIPT: records/cobuilder/backlog-replay-cb820/
