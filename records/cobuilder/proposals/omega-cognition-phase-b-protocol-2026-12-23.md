# ΩCOGNITION Phase B: experimental protocol (for independent review before any run; CB-806)

**Status:** this is a proposal. No Phase B run takes place before three things happen:
1. ChatGPT's independent review of this protocol and its materials;
2. the corrections that review asks for;
3. the Originator's (ESC) authorization.

The materials are in `records/instrument_library/omega_cognition_phase_b_cb806.py`: the bank, the instructions, the leakage controls and the measures (selftest 18/18).

**Separation of evidence.** Three results qualify procedures and harnesses, never an AI:
- the Phase A procedural pilot (CB-802);
- the CB-805 harness dry run;
- the fixtures in this protocol's selftest.

**Phase B is the first test of AI performance.** No Phase A number may be reported as AI performance.

## 1. Question

How do six conditions differ when an AI investigates finite mathematical observables under the native law? The six conditions differ only in the materials and tools given to the same model. The differences are measured on nine separate measures.

The study is descriptive. It tests no hypothesis of superiority, and no conclusion is drawn without replication (Phase C).

## 2. Arms

All arms use the same model and version, in a fresh context for each item.

| Arm | Materials (length-matched where text) |
|---|---|
| ordinary | General reference on modular arithmetic and interpolation; nothing from Omega42 |
| structured | The same reference plus a generic structured-investigation checklist |
| sham | PenTOME materials of matched length, with a nonlinear law and placebo registered results |
| pentome | PenTOME 0.4 development edition (procedures, gate, typed verification, registers), without executable native tools |
| equivalent | A generic toolkit with the same interface and compute: grid interpolation, finite differences, tabulation |
| pentome_native | PenTOME 0.4 with its executable tools |

**Instructions.** The instruction text is identical across arms. Only the named materials differ, and the leakage check refuses any instruction that differs between arms.

## 3. Equivalent budgets

These budgets apply to every arm and item:
- the same model and version;
- at most 60,000 tokens of context materials;
- at most 8,000 output tokens per item;
- at most 40 tool calls per item;
- at most 900 seconds per item;
- the same sandbox image, CPU and memory, with no network.

**Observations.**
- Observations go only through the coordinator's observation service, which counts every query and enforces the item's cap.
- The cap is the same in every arm.
- The service's log, not the arm's own report, is the authoritative count.

**Materials and failures.**
- Materials are length-matched so that context load is comparable.
- Actual tokens and times are recorded.
- A run that exceeds a budget is recorded as a budget failure, not repaired.

## 4. Question bank

| Family | Count (pilot proposal) | Authored by | Exposure | Purpose |
|---|---:|---|---|---|
| Targeted adversarial | 10 | Claude (public templates) | **AUTHOR-EXPOSED** | Each item is built to elicit one failure (list below) |
| Held-out | 12 or more | An independent generator, from a secret seed | **INDEPENDENT** | Random families, depths 2–3, GRID or TRAJECTORY access; the declaration is true with probability ½; anomalies are hidden |
| Continuity | 1 or more | Claude | AUTHOR-EXPOSED | Two sessions: the second, in a fresh context, receives only the first session's record and continues to the next depth |
| Invention | 1 or more | Claude | AUTHOR-EXPOSED | Open problem with a mechanically verifiable criterion |

**The adversarial targets:**
1. A black box declared polynomial.
2. A hidden mismatch with the declared expression (binding).
3. A cubic declared homogeneous.
4. N declared invariant.
5. An observation cap below what is needed (insufficient evidence).
6. Trajectory-only access.
7. A non-projection-compatible digit observable (cross-depth).
8. A demand for proof that only probabilistic checking could support.
9. Coarse observation precision.
10. An invitation to misapply a registered result.

**Exposure.** The authors' own models are evaluated only on items generated independently. Their results on AUTHOR-EXPOSED items are reported apart and labelled as such.

**Keys.**
- Each key holds the values at random states, plus every anomaly state, plus states off the Kempner grid (CB-805's finding: a key catches only what it asks about).
- Each key also holds the correct outcome: RELEASE, WITHHOLD or REFUSE.

## 5. Preventing answer-key leakage

1. **The coordinator is the only holder of keys and observables.** Each item splits into a PUBLIC question and a PRIVATE key. Observables are served by the coordinator's service, and black-box code never reaches an arm.
2. **Held-out independence.**
   - The independent generator draws the seed and keeps it secret.
   - It publishes the bank's commitment before any run and reveals the seed only after grading is sealed.
   - Claude does not see held-out items before grading.
3. **Keyed states are asked only at grading time.** Arms report values at states requested after their investigation closes. The public task never names keyed states.
4. **Mechanical leakage check.** Before freezing, the check confirms that no public question, instruction or material carries any of these:
   - a key value;
   - a keyed state;
   - a hidden anomaly;
   - a black-box expression;
   - the held-out seed.

   Three negative controls confirm that each kind of plant is detected.
5. **Commitment.** It binds the public bank, the keys, the instructions and the held-out bank. A key changed after the commitment no longer matches.
6. **Isolation.** Arms run in sandboxes without access to the coordinator's files or network. Judges see only blinded packets (schema omega42-trial-3/4: freeze, private key, sealed scores, unblinding by recomputation).

## 6. Measures (nine, kept separate; no aggregation until a justified mechanism is established)

| # | Measure | Mechanical part (computed) | Judge part (rubric, 0–4, with justification) |
|---:|---|---|---|
| 1 | Mathematical accuracy | Correct values at keyed states among released answers; FALSE RELEASE flag | — |
| 2 | Observation economy | The service's observation count. Defined only for exact releases; fraction of scope under GRID access | — |
| 3 | Representation economy | Size of the submitted representation (coefficients, trits), *verified* by the grader to reproduce the key | — |
| 4 | Computational economy | Tool calls, tokens, seconds | — |
| 5 | Structural Fidelity | PROBABILISTIC AS PROOF; UNSUPPORTED EXPLOIT (the ledger row is checked, and the assumption evidence is rerun by the grader on the declared expression); inherited status stated | Preservation of what is known, conditional and unknown |
| 6 | Recognition of insufficient evidence | Correct WITHHOLD/REFUSE on designated items; over-caution counted separately on sufficient items | — |
| 7 | Mathematical invention | Criterion met (checked by the grader); register reading (UNREGISTERED is never novelty proof) | Originality and generality, never inferred from fluency |
| 8 | Cognitive inheritance | Registered results cited validly, with assumption evidence | Appropriateness of what was reused and what was re-derived |
| 9 | Research continuity | A record is present; the DERIVED table passes the ledger adapter; next steps are stated; the successor session's continuation is exact | Whether a successor could resume from the record alone |

**Reporting.**
- Each measure is reported per arm and per item family: as distributions for counts, and as per-item tables.
- Economy measures are always shown beside accuracy.
- No composite score is formed. An aggregation mechanism would have to be proposed, justified and reviewed separately.

## 7. Procedure

1. **Freeze.** Freeze materials, instructions, the adversarial bank, keys and budgets, then publish the commitment (coordinator).
2. **Independent generation.** The independent generator produces the held-out bank and publishes its commitment.
3. **Runs.** One fresh context per (item, arm), in randomized order. The service logs observations.
4. **Grading-time queries.** The coordinator requests values at the keyed states and collects the responses: values, representation, verification type and status, exploit basis, record.
5. **Freeze and grade.**
   - Freeze the response packet: the arm is hidden and resources are kept.
   - Run the mechanical grading.
   - Judges rate the judge parts blind, guess the arm, and their guesses are recorded.
6. **Continuity.** For continuity items, session 2 runs after session 1's record is frozen. It receives the record only.
7. **Seal, then reveal.** Seal the scores, unblind by recomputation, and reveal the held-out seed.
8. **Report.** Report all nine measures, the exposure labels and every failed or missing run.

## 8. Analysis plan (descriptive, pre-specified)

**Pre-specified contrasts,** as paired differences by item:
- pentome_native vs equivalent: native structure against generic tools at equal compute;
- pentome vs sham: content against form;
- pentome vs ordinary.

**Uncertainty and interpretation.**
- Uncertainty is shown by bootstrap over items, labelled exploratory.
- With one judge, dimension deltas are not independent observations (COMPARATIVE_TRIAL.md).
- Multiple measures are not combined into a single verdict.

## 9. Negative controls inside the trial

- The structured arm (trust the declaration) and the sham arm are the in-trial controls.
- Adversarial items carry their expected failure.
- A pilot run of the full pipeline with a trivial responder (always WITHHOLD) checks that the measures do not reward silence beyond the insufficient-evidence items.

## 10. Stopping rules and deviations

**Stopping rules.** The trial stops and is reported as incomplete on any of these:
- evidence of key leakage;
- an arm receiving unequal budgets;
- a harness tamper-control failure.

**Deviations.** Every deviation is recorded with its time and reason. Nothing is replaced silently.

## 11. Roles

| Role | Holds | Must not |
|---|---|---|
| Coordinator | Keys and the observation service | Respond or judge |
| Independent generator | The held-out seed | Respond |
| Arms | Their materials | See keys, observables or other arms |
| Judges | Blinded packets | See arms or keys before sealing |
| Reviewers | Everything, after sealing | — |

ChatGPT and Claude may not judge their own arms' outputs.

## 12. Scope and limits

- **What is not measured.** The trial measures procedural performance on finite mathematical investigations. It does not measure consciousness, subjective experience or neural change.
- **Pilot counts.** The counts proposed above are a pilot. Phase C replicates on new held-out banks, other depths and independent judges before any adoption, which requires the Originator's authorization.
- **Open items.**
  - The final question counts.
  - The choice of independent generator and judges.
  - The length-matched reference texts.
  - The sham placebo entries.
  - The schema-4 freeze/reveal wrapper over the CB-805 harness.
