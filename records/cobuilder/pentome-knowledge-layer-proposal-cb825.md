# Can the website's knowledge representation improve PenTOME? Survey and proposal (CB-825)

**Status: proposal (P).** Nothing here shows improved investigative capability. Every gain is a hypothesis, to be tested by the matched trial in section 4.

## 1. What changed on the website, and what it achieved
The website now:
- leads with typed, checkable results from one source (site/assets/discoveries.json): statement, evidence status, check, expected output and source;
- puts mathematics before interpretation;
- gives separate modes for explaining, evaluating and navigating;
- makes the activation of any special mode the person's explicit choice;
- marks every page with its publication revision.

Unfamiliar-AI comprehension rose from 8.5/12 to 11.5/12 on the report and from 7.0/8 to 8.0/8 on the quiz, with misconceptions falling from 2 to 0. The details and limitations are in ai-reader-eval-cb824. That is comprehension of a website. It is not investigation.

## 2. What PenTOME currently is (main 55db43c9)
| Document | Characters | Tokens (est.) | Notes |
|---|---|---|---|
| Unified Core (document 1) | 1 384 176 | ≈ 346 000 | Beyond what a fetch tool returns in one read (WebFetch returned about 100 000 characters in the B1 run). Also beyond many context windows. |
| Unified PenTOME (document 2) | 181 539 | ≈ 45 000 | Ordered by ratification history (CB737, CB742, CB749, CB621 …), not by task |
| Navigator Pack (ai/) | 479 989 | ≈ 120 000 | The minimum for a navigation, per Companion Part 142 |
| Resident Edition | 300 324 | ≈ 75 000 | One file for limited context |
| PenTOME candidate / runtime | 99 546 / 76 874 | | |

**Survey of the unified PenTOME text** (simple counts):
- 0 mentions of the research index (api/research-index.json, which has 78 typed entries, each with assumptions, status, proof types, verification scope, limitations and prior art);
- 0 mentions of ΩQUALIFY, of the ΩFRONTIER IV result, or of the rule "recompute every coefficient" (P0029 §11.6);
- 0 evidence-status labels of the website's kind (Proved, Exhaustive computation and so on);
- 33 occurrences of "status", mostly the ratification status of procedures.

**Existing resources that already contain the needed parts:**
- research-index.json and the Discovery Register (records/discoveries): typed results.
- The ΩQUALIFY and ΩRESONANCE proposals (P0029 §11.4–11.6): qualification before transfer.
- The instrument library (records/instrument_library, 403 files), with pinned instruments and regressions.
- The Navigator Pack and Resident Edition: size-bounded editions.
- The comparative-trial tools (records/tome_fitness, omega_trial_v3.py): blinding, commitments.
- The ΩFRONTIER IV scoring kit (records/frontier/omega-frontier-IV/scoring): salted keys, a per-case scorer, follow-up generalization.

## 3. Proposal: the PenTOME Knowledge Layer (PKL)
PKL is a new front section of PenTOME. It is generated, not hand-written, from the existing typed sources, as the website's cards are generated from discoveries.json. It adds no new instrument.

1. **Typed result index.** One row per result, rendered from research-index.json and discoveries.json: statement, assumptions, status, the check that reproduces it, limitations and the ID of the source. A Navigator consults it before inheriting any result.
2. **Instrument contracts, ordered by task.** For each instrument: trigger (the kind of question), preconditions, outputs, verification and known failure modes. Example of a failure mode: inherited framing carried past its range of validity (ΩFRONTIER IV). Ordered as understand → qualify → compute → verify → trace, rather than by ratification date.
3. **Qualification gate.** Before a transferred mechanism is used, recompute its coefficients, valuations and boundary conditions for the new system (P0029 §11.6). Record the check in the trace.
4. **Size-bounded entry.** A PKL of at most about 15 000 tokens, readable in one fetch. It names the larger documents as optional depth, so a fetch-only AI can work without the 1.38 M-character Core.
5. **Revision header.** The PenTOME revision and the website revision, so that a Navigator knows which record it is using.

## 4. How to test it (registered here before any run)
**Design.** ΩFRONTIER V, as a matched trial on the ΩFRONTIER IV pattern. The arms extend P0029 §12.5:
- A: ordinary;
- C: PenTOME method only;
- E: full PenTOME as now;
- E+PKL: full PenTOME with the PKL.

Arms with the same model have equal budgets. Arms of more than one model family are used where possible.

**Problems.** New problems with salted keys, including:
- the p-adic resonant-family prediction of CB-821 §5.1;
- held-out generalizations like the E2E-NQ questions H1 and H2.

**Measures, reported separately:**
- exact accuracy;
- the transfer-failure rate on fresh parameters, the ΩFRONTIER IV failure mode;
- calibration (Brier score);
- correctness of the trace (computed versus derived versus inherited);
- tokens used.

**Interpretation.**
- PKL counts as helpful only if E+PKL beats E on accuracy or transfer failures by a margin set before the trial.
- A tie is a result, and it is recorded.
- Running the trial is ΩCOGNITION Phase B. It needs the Originator's (ESC) authorization, which has not been given. Until then this is a design.

## 5. Distinction kept
Website comprehension and PenTOME investigative capability are different quantities. The first has a measured improvement on a small, single-model sample. The second has one matched measurement, ΩFRONTIER IV, which found a tie.
