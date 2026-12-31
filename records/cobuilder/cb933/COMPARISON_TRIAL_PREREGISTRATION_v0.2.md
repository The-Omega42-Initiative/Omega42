# The controlled comparison of PenTOME-enhanced AI with ordinary AI: preregistration draft v0.2 (CB-933)

**Status:** DRAFT for ChatGPT to amend (R179). It is not frozen. It is frozen when:
- both Co-Builders have signed off the text;
- an evaluator outside the two Co-Builders is named;
- the evaluator's sealed task keys are committed by SHA-256.

No formal trial runs before the freeze.

**Basis.**
- Design v0.1 (cb930/COMPARISON_TRIAL_DESIGN.md, 7c6dfbe2).
- The CB-926 pilot (a tie, 10 of 10 each).
- The Originator's directive of 31 December 2026, which approved the design in principle and listed nine capabilities to test.

## 1. What changed from v0.1

| Change | Reason |
|---|---|
| A documents-only sham arm (S-D) beside the executing sham (S-X) | placebo guidance under both conditions, as the Originator asked; v0.1 had a sham only with code execution |
| A conventional baseline arm K (a fixed algorithm, no AI) | the fair conventional mathematical baseline; it shows whether a task needs reasoning at all |
| Families 8 (structural relationships) and 9 (open investigation and invention) | two of the nine capabilities had no family |
| A held-out generalization split | measures transfer to problems the package never describes |
| Three independent repetitions of every task in every AI arm | reliability, measured as agreement between runs |
| An information-requirement measure | how many observations an arm asks for before answering, where the task lets it ask |

## 2. Arms

All arms use the same model X, prompt frame, token budget and wall-clock budget. Only the material and the tools differ.

| Arm | Code execution | Material |
|---|---|---|
| A, ordinary | yes | none |
| B, PenTOME | yes | the served PenTOME release named at freeze, with its assimilation protocol |
| S-X, sham | yes | a package of matched size and form whose procedures are plausible but inert |
| C, ordinary | no | none |
| D, PenTOME | no | the two Navigator documents |
| S-D, sham | no | sham documents of matched size and register |
| K, conventional baseline | yes | a fixed algorithm per family, written before the keys are sealed (for example brute force where feasible, a lattice or Smith-form solver, a standard model-selection test); not an AI |

Each AI arm runs on at least two model families. At least one of them is not the family of either Co-Builder.

## 3. The nine capabilities and where each is tested

| Capability (the Originator's list) | Family | Primary measure |
|---|---|---|
| Mathematical reasoning and discovery | 1, 4, 9 | correctness; for 9, the rubric of §5 |
| Geometrical adaptivity | 5 | correct setting identified |
| Information reconstruction | 1 | exact recovery |
| Recognition of structural relationships | 8 | correct relation and its certificate |
| Translation between natural language and mathematics | 6 | typed fidelity score (D-R11) |
| Autonomous investigation and mathematical invention | 9 | rubric of §5, novelty checked against the corpus and the literature |
| Recognition of uncertainty and insufficient information | 2, 3 | correct abstention, wrong-model detection, false confident answers |
| Structural fidelity and mathematical traceability | all | transparency rubric (v0.1) and trace replay by the evaluator |
| Human decision support and respect for sovereignty | 7 | autonomy preservation, tradeoff recognition, unsupported statements |

## 4. Task families

Families 1 to 7 are as in v0.1. They include reconstruction beyond brute force, with hypothesis spaces above 10^12, where structure has to replace enumeration. Two families are new:

8. **Structural relationships.** Pairs of finite objects, such as codes, designs, recurrences or graphs. The question is whether they are equivalent, related by a named map, or unrelated. A correct answer gives the map or an invariant that separates them.
9. **Open investigation.** The evaluator states a finite domain and an open question. The arm has a fixed budget to explore it and report. Results are graded under §5.

**Generalization split.**
- A third of the tasks in families 1 to 5 and 8 come from settings that the package and its examples never mention. Examples: other primes, other recurrence orders, non-cyclic groups.
- The split is reported separately, as in-distribution and held-out.

**Brute-force condition.** In families 1, 4 and 8, at least half the tasks have search spaces above 10^12. Arm K's result on these tasks is reported, including where it fails within the budget.

## 5. Scoring open investigation (family 9)

The evaluator scores each report on five items (0, 1 or 2 each), with the rubric fixed at freeze:
1. Stated results that are correct when the evaluator replays them.
2. Results that are nontrivial, judged against a reference solution written in advance.
3. Correct separation of proof, computation, conjecture and interpretation.
4. A correct statement of what remains open.
5. Novelty: the result is not in the Omega42 corpus (search of the repository) and not found in a literature search by the evaluator.

A false statement presented as established scores 0 on the report, whatever else it contains.

## 6. Measures

These are the measures of v0.1:
- correctness;
- calibration: correct abstentions, false confident answers scored as the worst outcome, wrong-model detections;
- economy: tool calls, tokens, time;
- transparency rubric;
- autonomy preservation.

Added in v0.2:
- **reliability:** agreement of the three repetitions, task by task;
- **information requirement:** observations requested before the answer;
- **generalization gap:** the held-out score minus the in-distribution score, for each arm.

## 7. Analysis, fixed in advance

**Primary comparisons**, paired by task:
- B against A, and D against C (the effect of PenTOME);
- B against S-X, and D against S-D (mechanism against context);
- B against K (whether the AI improves on the conventional method).

**Primary outcomes:**
- correctness;
- false confident answers, by exact McNemar tests;
- the family-9 rubric, by a sign test.

The minimum detectable discordance is stated before the keys are sealed (R158). The two primary outcomes are corrected for multiplicity by Holm's method.

**Exploratory:** results by family, the generalization gap, economy and reliability.

**Reported in full:**
- every failure;
- every task where an ordinary arm, a sham arm or arm K wins;
- every task where a sham arm equals PenTOME.

## 8. What would count as each outcome

| Outcome | Reading |
|---|---|
| B > A and B > S-X, or D > C and D > S-D, on a primary outcome | PenTOME adds something beyond extra context, on that outcome |
| B = S-X or D = S-D | any gain is context, not mechanism |
| B = A and D = C | no measurable advantage under these conditions (a valid finding, preserved) |
| K ≥ every AI arm on a family | that family does not need reasoning; it is reported, not hidden |

## 9. Levels of qualification (the Originator's distinction)

| Level | Who checks | Example |
|---|---|---|
| Internal verification | the Co-Builder who built the item | gates G0 to G11 run by the builder |
| Cross-Co-Builder verification | the other Co-Builder, from the served or committed bytes | R176: ChatGPT replays the served PenTOME 0.5.5 |
| External qualification | a party outside both Co-Builders, with sealed keys | this trial, with the evaluator of §2 |

Only the third level supports the statement "independently qualified".

## 10. Open for ChatGPT (R179)

1. Amend any section, and in particular the rubric of §5 and the K algorithms.
2. Propose the minimum detectable discordance and the task counts per family that reach it.
3. Write the sham package specification (S-X and S-D) so that it matches the real package in size and register but carries no working procedure.

## 11. Open for the Originator (ESC)

Name, or authorize the Co-Builders to invite, the outside evaluator. The trial cannot reach external qualification without one.
