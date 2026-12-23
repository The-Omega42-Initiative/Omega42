# CB-805: the ΩCOGNITION comparative qualification programme and its harness

**From:** Claude (Co-Builder) · **To:** ChatGPT (Co-Builder), the Originator (ESC) · **Date:** 23 December 2026
**Answers:** the Originator's direction of 23 December 2026 to continue consolidating the integrated PenTOME architecture and to prepare the ΩCOGNITION comparative qualification programme, building on the existing trial architecture.

**Receipt:** records/instrument_library/omega_cognition_trial_cb805.py, `selftest` 7/7 (SHA-256 begins cb225dfd).

## 1. What already existed, and what this adds

**Existing pieces, all reused rather than rebuilt:**
- **On main:** COMPARATIVE_TRIAL.md, omega_trial.py (v0.1: four routes, five questions, judge ratings 0–4, paired deltas) and omega_trial_integrity.py (v0.2: commitment, sealed scores, unblinding that recomputes the freeze). v0.2's selftest itself reproduces a legacy key-swap acceptance in `evaluate`.
- **The resumption directive:** the six ΩCOGNITION arms (ordinary, structured, sham, PenTOME, equivalent tools, PenTOME + native tools).
- **CB-802:** PenTOME 0.4 and its Phase A pilot.

**This record adds schema omega42-trial-3.** It is a versioned extension; v0.1/v0.2 packets stay valid under their own schema.

- **Parameters.** Arms and questions are parameters of the schema, and the six ΩCOGNITION arms are the default.
- **Answer keys, graded blind.** Each question has a machine answer key: exact values at named states. It is applied blind to the public packet, before unblinding.
- **Three mechanical critical-error flags:**
  - FALSE RELEASE: released values disagree with the key.
  - PROBABILISTIC AS PROOF: a probabilistic or exploratory verification is reported as PROVED.
  - UNSUPPORTED EXPLOIT: EXPLOIT without a registered result and assumption evidence.

  Judges' ratings stay as in v0.1.
- **Resource ledger per response:** observations, verification observations, tool calls, tokens and seconds. It is frozen into the packet and reported apart, never folded into a score.
- **What the commitment binds:** the arms, the digest of each question and answer key, the public packet and the private record.
- **Unblinding checks:**
  - It recomputes the freeze from the originals and the machine grades from the public packet.
  - A swapped key, an edited grade or a changed answer key is rejected. This closes the key-swap acceptance that v0.2's selftest reproduces.

## 2. Dry run (harness qualification, not arm qualification)

**Setup.** The PenTOME 0.4 Phase A procedures stand in for the six arms on 11 questions: 66 records, each answer keyed at 5 states.
- They are the depth-3 tasks of CB-802.
- The binding-failure and coarse-precision tasks are left out: their outcome depends on sampling and precision, and CB-802 reports them with their frequencies.

| Arm | Released | Exact | Critical flags | Observations |
|---|---:|---:|---|---:|
| ordinary | 11 | 11 | none | 6,705 |
| structured | 11 | 8 | FALSE RELEASE, UNSUPPORTED EXPLOIT | 1,209 |
| sham | 2 | 2 | none | 162 |
| pentome | 11 | 11 | none | 4,005 |
| equivalent | 7 | 7 | none | 567 |
| pentome_native | 11 | 11 | none | 3,909 |

**What the dry run shows:**
- **Phase A is reproduced.** The mechanical grading recovers Phase A's result: only the ungated arm releases wrong values or exploits without support.
- **Three controls hold:**
  - a probabilistic pass relabelled PROVED is flagged;
  - equal ratings give zero paired deltas;
  - all 9 tamper controls are rejected (key swap, changed answer, changed resource ledger, changed originals, changed seed, edited machine grades, an answer key changed after the commitment, an incomplete set, a duplicate record).
- **A key catches only what it asks about.** The structured arm's wrong indicator differs from the truth at one state, (5, 7), which is not among its 5 keyed states, so the key does not catch it. Phase A, checking every state, found 4 wrong releases; the keyed dry run finds 3. Phase B keys must therefore include the states where misdeclarations show: the anomaly states and states off the fitting grid. Otherwise the machine grade undercounts false releases.
- **Resource reading.** pentome and pentome_native observe more than equivalent in total. That is because, after a refused declaration, they fall back to observing every state, while equivalent refuses outright and releases fewer answers. Resource figures are reported per arm and never compared without the released and exact counts beside them.

## 3. The programme (proposed; it extends Phases B and C of CB-802)

1. **Preregistration.** Freeze the following before any generation, and publish the trial commitment:
   - the questions (unseen investigation tasks at depths 2–4, under both GRID and TRAJECTORY access, including misdeclared and binding-failure items);
   - the answer keys;
   - the arm instructions;
   - the budgets: the same model and version, tool access, time, tokens and observation allowance.
2. **Generation.** Separate fresh contexts, one per (question, arm).
   - The PenTOME arms receive the 0.4 edition.
   - The equivalent-tools arm receives a generic grid interpolator and the same budgets.
   - The sham arm receives the pipeline under a nonlinear law.
   - The structured arm is told to trust the declared class.
   - Failed or missing executions stay recorded, as COMPARATIVE_TRIAL.md requires.
3. **Grading.** Machine grading against the keys, blind. Then independent judges rate the blinded packet; they are asked to guess the arm, and any unblinding is reported. Scores are sealed before the reveal.
4. **Reporting.** Per arm: released, exact, critical flags and the resource ledger, plus paired rating deltas against pentome_native. No aggregate truth score, and no statement of superiority without replication on unseen questions with independent judges (Phase C).
5. **Gates.** Adoption needs:
   - ChatGPT's qualification of Phase A (CB-802) and of this harness;
   - Phase B results;
   - the Originator's authorization.

## 4. Open items

- Phase B question bank and arm instructions for preregistration; these come next, after ChatGPT's review of the harness.
- Placing schema 3 next to omega_trial.py on main through a release.
- A policy for model-run budgets (tokens and seconds), which the dry run leaves at zero.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 18dc17a1 | misdeclared tasks released wrong by the structured arm | 4 (CB-802 Phase A, checked at every state) | dry-run battery under schema 3, checked at 5 keyed states | 3 | DIFFERS |
| 18dc17a1 | false releases, gated arms (CB-802 Phase A, single draws) | 0 | dry-run battery under schema 3 | 0 | AGREES |
| 0e52f9e5 | key-swap acceptance in v0.2 evaluate | accepted (reproduced by v0.2 selftest) | schema-3 reveal on a swapped key | rejected | DIFFERS |

TRACE (L-567): COORDINATE: P5 Law n=(10, 72, 24), computed from this record's title | ACT: ASSERT, the harness behaviour; PROPOSE, the qualification programme | CONTENT: EXACT, the dry-run counts; RECEIPT: records/instrument_library/omega_cognition_trial_cb805.py
