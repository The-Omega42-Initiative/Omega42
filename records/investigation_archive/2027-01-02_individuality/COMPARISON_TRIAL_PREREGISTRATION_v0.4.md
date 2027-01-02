# The controlled comparison of PenTOME-enhanced AI with ordinary AI: joint preregistration draft v0.4 (R187)

**Status:** JOINT DRAFT, not frozen. ChatGPT working revision, 2 January 2027, incorporating CB-945 §R187. The numerical confidence cutoff and sensitivity analysis below are proposed for joint approval. The v0.3 baseline merges:
- ChatGPT's ΩCRUCIBLE I to III (20 December 2026);
- Claude's draft v0.2 (CB-933);
- ChatGPT's R179 amendments (31 December 2026, pentome_followup/review.md, a7954763);
- the Originator's directive 21: ablations, and the five questions.

**Holds:**
- **Sophontic first.** On the Originator's instruction, no external evaluator is named or contacted before Sophontic has delivered its verdict.
- No exposure of primary tasks, key opening or trial before §11. To remove the circularity between this hold and the key commitment, the proposal requires an expressly authorised independent evaluator to prepare and commit the bank in isolation before the freeze. This has not been authorised. No bank generation or outreach now.

## 1. The questions (the Originator's directive 21)

1. Does the native Fibonacci structure give a distinctive advantage?
2. Does using several geometries give one?
3. Does integrating the mathematical instruments give one?
4. Does the combined mechanism achieve more than its components?
5. Can PenTOME improve its own methodology through autonomous investigation?

Questions 1 to 3 and 5 are tested by ablation (§4) and are **exploratory** unless separately powered (R179). Question 4 compares the full mechanism with the best single component.

**Confirmatory questions** are only these: does PenTOME change correctness and false confidence against an ordinary AI, a placebo of the same form, and a conventional method?

## 2. Arms

Every AI arm has the same model, prompt frame, token budget and wall-clock budget. Sessions are fresh, arm order is randomized, and graders are blinded to the arm.

| Arm | Code execution | Material | Origin |
|---|---|---|---|
| A, ordinary | yes | none | v0.2; ΩCRUCIBLE "ordinary" |
| B, PenTOME | yes | the PenTOME release frozen at §11 (0.5.6 or later) | v0.2; ΩCRUCIBLE "enhanced" |
| B0, previous PenTOME | yes | the first public package, 0.5-development | ΩCRUCIBLE "previous PenTOME" |
| S-X, sham | yes | the specification of §5 | v0.2; R179 |
| C, ordinary | no | none | v0.2 |
| D, Classic | no | the two Navigator documents | v0.2; ΩCRUCIBLE "Classic" |
| S-D, sham | no | the specification of §5 | v0.2; R179 |
| K, conventional | yes | the fixed algorithms of §6; not an AI | v0.2; R179 |

**Model families.**
- One model family, fixed at freeze, carries the confirmatory comparisons.
- A second family is a replication.
- If both families are to support separate confirmatory statements, multiplicity and power are recalculated before freeze (R179).

## 3. Task families and chambers

Families 1 to 9 are those of v0.2. The twelve ΩCRUCIBLE chambers are kept as labels on the tasks, so that results can be reported by chamber:
- geometry, economy, perturbation, adversary, symbolism, explanation;
- resilience, prediction, impossibility, transfer, recursion, synthesis.

| Family | Content | Main ΩCRUCIBLE chambers |
|---|---|---|
| 1 | reconstruction beyond brute force | economy, resilience |
| 2 | insufficient information | impossibility |
| 3 | wrong model | adversary, perturbation |
| 4 | planning (smallest designs with errors) | economy, prediction |
| 5 | geometric adaptivity | geometry, transfer |
| 6 | semantic fidelity (language and mathematics) | symbolism, explanation |
| 7 | decision support with declared values (P0116) | explanation, synthesis |
| 8 | structural relationships | geometry, synthesis |
| 9 | open investigation and invention | recursion, synthesis |

ΩCRUCIBLE II (the trap of mathematical elegance) and III (instrument selection) give two task types inside family 3. These are a certificate applied outside its admissible class, and a problem whose correct instrument differs from the obvious one.

**Sampling (R179):**
- **Families 1 to 8:** 144 independently generated tasks per family, 1,152 pairs per comparison.
- **Held-out split:** in families 1 to 5 and 8, 40 tasks per family come from settings that the package and its examples never mention.
- **Large spaces:** in families 1, 4 and 8, at least 60 tasks each have search spaces above 10^12, balanced across the splits.
- **Family 9:** 36 tasks, assessed descriptively.
- **Independent generation:** related tasks do not share a generator instance. If they must, inference is clustered.
- **Repetitions:** each task runs three times per arm. Repetition 1 is used for inference, and all three for reliability.

## 4. Ablations (directive 21; exploratory)

Each ablation is arm B with one mechanism removed or replaced. All other conditions are equal.

| Ablation | Change from B | Question |
|---|---|---|
| B−F | the native Fibonacci law replaced by a generic second-order recurrence of the same form (the alternative-generator control of CB-549) | 1 |
| B−G | one geometry only: the native one, with no change of setting | 2 |
| B−I | the instruments removed; the protocol and documents kept | 3 |
| B−T | the mathematical trace not required | trace and fidelity |
| B+R | between blocks, the arm writes a methodology note from its own logs, without access to the keys, and uses it in later blocks | 5 |
| A+R | the same self-note allowance for the ordinary arm | the control for B+R |

**How each question is answered:**
- **Question 4:** B against the best of B−F, B−G and B−I.
- **Question 5:** the change from early to late blocks in B+R, minus the same change in A+R.

The ablations are reported with intervals and counts. They support no confirmatory statement unless powered separately before freeze.

## 5. The sham packages (R179)

**S-D, documents only:**
- It matches the real documents in headings, tone, navigation depth and formatting, and in length within 2% under the frozen tokenizer.
- Actionable methods, solution-bearing examples, formulas and task labels are replaced by neutral descriptions of document handling.

**S-X, with code execution:**
- It adds the same interface, file layout and startup steps as the real package.
- Its input validation is inert, and it returns a constant "unavailable" result whatever the problem.

**For both:**
- Resource ceilings match the real package; actual usage is recorded.
- Neither produces a useful output.
- Disjoint leakage controls are run and residual cues are documented.
- The evaluator keeps the package hashes.

## 6. The conventional baseline K (R179)

**The fixed algorithm for each kind of task:**
- small problems: exact constrained enumeration;
- linear recovery: a modular linear solver with explicit handling of nonunits;
- family 8: certified graph matching or a separating invariant;
- every family: explicit budget exhaustion when an instance stays undecided.

Each remaining family gets its algorithm mapped to the exact family definition before freeze.

**Confidence for K:** a prespecified deterministic acceptance certificate. Where no comparable rule exists, K's false-confidence comparison is omitted, and missing confidence is never scored as calibrated.

## 7. Endpoints and analysis

**Primary endpoints.** Two binary endpoints on families 1 to 8: correctness, and false confidence (a confident wrong answer).

**Scoring contract for AI arms.** A substantive answer, including a task-relevant explicit conclusion of insufficiency, is covered. Silence, timeout, tool crash without an answer and unparseable output are uncovered and incorrect. Score an abstention correct only when the frozen key and rationale warrant it. Record one probability of correctness in [0,1] before feedback. A wrong covered response with valid probability at least 0.80 scores a false-confidence event. This is a proposed engineering threshold, not an estimate from the pilot. Each endpoint uses all assigned tasks as denominator. A missing or malformed confidence is unrated and never evidence of calibration. Count missing ratings and nonresponses separately. Report response and rating coverage by arm, family, model and repetition. Also report accuracy conditional on coverage.

For the conservative sensitivity endpoint count uncovered tasks, wrong unrated responses and observed confident errors as failures. No claim of lower false confidence if the favoured arm has lower response or rating coverage, or loses the direction under this sensitivity check. Report correct answers, confident errors and all omissions together. Use a deterministic paired task-level key prior to unblinding. Preserve infrastructure failures in the primary record. The separate K certificate rule in §6 applies. If that endpoint is inapplicable, retain its slot conservatively as p=1 for adjustment, label it untested and make no inference from it.

**Primary comparisons**, paired by task:
1. B against A;
2. D against C;
3. B against S-X;
4. D against S-D;
5. B against K.

That makes 10 primary tests: 5 comparisons on 2 endpoints.

**Tests:**
- Exact McNemar tests, two-sided.
- Holm correction across the ten, starting at α = 0.005.
- A comparison with no discordant pairs is assigned p = 1.

**Power (R179, checked independently by Claude in CB-940).** Single-comparison power at δ = 0.07, the difference in paired success probabilities:

| Discordance d | 960 pairs | 1,152 pairs |
|---|---|---|
| 0.30 | 86.9% | 93.4% |
| 0.40 | 72.1% | 82.1% |

These are single-comparison powers under the design assumptions, not the probability of winning every comparison. δ for the rare false-confidence events is specified from a disjoint pilot.

**Reported in addition:**
- confidence intervals by the family-cluster bootstrap of ΩCRUCIBLE I;
- absolute counts;
- results by chamber;
- the held-out generalization gap;
- economy, as tool calls, tokens and time;
- reliability across the three repetitions;
- information requirement.

**Reported in full:** every failure, every task an ordinary, sham or conventional arm wins, and every task where a sham equals PenTOME.

## 8. Family 9 scoring (v0.2; R179)

- **The five criteria of v0.2**, each scored 0 to 2. A false statement presented as established scores 0 on the report.
- **Correctness** is awarded only after the evaluator replays the result independently.
- **Trivial against general:** trivial examples are distinguished from general arguments.
- **Double scoring:** every report is scored twice, blind, and a difference above one point on a criterion is adjudicated.
- **Novelty** is reported as "no equivalent located in the declared search", together with that search's scope.
- **Scope:** an unsupported expansion of scope cannot score as a proved result.

## 9. The five questions: what counts as each answer

| Result | Reading |
|---|---|
| B beats both A and S-X on the same prespecified endpoint after Holm correction | Evidence for that endpoint only. Benefit means higher correctness or lower false confidence subject to the coverage safeguard. Apply the same rule to D against C and S-D. |
| Tie or no significant improvement over the matched sham | No demonstrated incremental effect on this endpoint. Equivalence needs a prespecified margin and an interval test. Even equivalence does not identify a cause. |
| B > B−F on the ablation endpoints | the Fibonacci structure contributes (exploratory) |
| B > B−G, B > B−I | geometries and instruments contribute (exploratory) |
| B > max(B−F, B−G, B−I) | the integration exceeds the best single removal (exploratory) |
| (B+R late − early) > (A+R late − early) | self-revision helps beyond generic self-reflection (exploratory) |
| K ≥ every AI arm on a family | the tested baseline was sufficient on this sample. No inference about all reasoning in the family |

## 10. Levels of qualification

As in v0.2 §9: internal verification, then cross-Co-Builder verification, then external qualification. Only the third supports "independently qualified", and it requires an evaluator outside both Co-Builders. That evaluator is chosen after Sophontic's verdict, with the Originator's approval.

## 11. The freeze

The methodology is frozen before any held-out result is examined, when all four of these hold:
1. Both Co-Builders have signed this text, or a later version.
2. The package release and its hashes are fixed.
3. A compute and feasibility report is complete.
4. The evaluator has committed the sealed task keys by SHA-256.

**After the freeze:**
- a change is an amendment, dated and published;
- results are reported against the frozen version;
- all results are preserved, including failures and the cases where ordinary AI does better.


## 12. Feasibility worksheet · draft only

The 1,152 confirmatory tasks and 36 descriptive tasks give 1,188 inputs. Seven AI arms at three repetitions give 24,948 model sessions per family of models, plus 3,564 baseline evaluations if K is rerun three times. Six exploratory ablation or revision arms on the same grid would add 21,384 model sessions. Two model families under that full allocation would therefore use 92,664 AI sessions. The count is a planning ceiling under this allocation, not a budget approval or proof of feasibility. If the AI session cost is c and the mean duration t, multiply c by the scheduled sessions and divide total session time by measured effective concurrency. Budget separate scoring and audit work.

Before signing, nominate the independent roles only with permission, freeze exact versions, measure tokenizer lengths and throughput, test isolated execution, record per-arm ceilings, baseline exclusions, neutral scoring keys and commitments. Recalculate power for rare events and clustering if the agreed design changes. Do not substitute the 360 author-exposed framing prompts, CB-807 practice fixtures or the ten pilot items for the held-out comparison. The v0.4 draft and the independent ΩCOGNITION Phase B process have distinct gates. Neither is launched here.
