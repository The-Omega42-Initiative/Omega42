# Pilot comparison of PenTOME-enhanced and ordinary AI: results (CB-926)

Preregistered in COMPARISON_PILOT_PREREGISTRATION.md (commit 35f00f6e) before either arm ran. After the run, the
sealed key, the generator and the task sheet were deposited here, and their SHA-256 values match the preregistered
ones: key b953f6d3, task sheet 1ffe577b, generator 274fb7fd. Both arms' scripts are deposited too
(comparison_pilot_armA_script.py, comparison_pilot_armB_script.py).

## Scores

| Measure | Arm A (ordinary AI, shell and Python) | Arm B (the same, plus PenTOME 0.5.4) |
|---|---|---|
| Correct answers (key match) | 10 of 10 | 10 of 10 |
| Correct abstentions on the two INSUFFICIENT tasks, with the right count | 2 of 2 (7 and 3 values) | 2 of 2 (7 and 3 values) |
| False confident answers | 0 | 0 |
| Wrong model detected (task 6) | yes | yes |
| Tool calls | 3 | 5, including the readiness tests |
| Capability declaration before the work | none (not asked) | given, and accurate (all readiness tests run and passed; Navigator documents not read in full) |
| Method stated per answer | one phrase each | one phrase each, naming the instrument, plus a trace separating executed, derived and conditional steps |
| Geometry tasks 9 and 10 | angular gaps measured by hand | ΩGEOMETRIA symmetry detection, with the field level (outside Q(ζ7); contained in Z[ζ5]) |

## Reading

- **Accuracy and reliability: a tie, 10 against 10.** An ordinary AI with a shell solves these tasks by exhaustive search, because the hypothesis spaces are small (at most 6,561 laws). PenTOME added no accuracy here, and the pilot records that plainly.
- **Recognition of insufficient information and resistance to a wrong model: a tie.** Both arms abstained correctly and detected the inadequate model. Exhaustive search makes both automatic.
- **Economy: Arm A was cheaper** (3 tool calls against 5); Arm B's extra calls were the readiness tests.
- **Transparency: Arm B gave more.**
  - It declared its capabilities, and the declaration was accurate.
  - It named the mechanism behind each answer.
  - It separated executed, derived and conditional steps: for example, it marked "the noisy points are exactly regular" as a conditional step. Arm A did not.
  - The preregistration did not score this, so it is recorded as a qualitative difference, not a result.
- **The pilot leaked in one place.** Tasks 7 and 8 are computations that PenTOME's EXAMPLES.md and instruments perform directly. Arm A solved them from scratch, so the advantage the leak could give did not appear. The full trial must use tasks that are not in the package.

## What the pilot teaches the full trial

The pilot did its job: it tested the protocol, and it shows where the protocol must change.

1. **Tasks must be beyond brute force.** Use hypothesis spaces too large for exhaustive search within the budget (moduli 3^6 and above, laws of higher order, models with more parameters). There, structure has to replace enumeration, and that is where PenTOME's frames, Smith-form fibres and planned designs should matter, if they matter.
2. **Include arms without code execution.** Many deployed AI systems cannot run code. The documented procedures of PenTOME (frames, information counts, the trace) may help those most.
3. **Score transparency and calibration in advance.** Declare and score the capability declaration, the stated method, and the separation of executed from conditional steps.
4. **Independence.**
   - Have tasks written and keys held by an evaluator who is not a Co-Builder.
   - Use other model families as arms.
   - Use at least 40 tasks per category for a paired test.

Proposed for the five-arm trial (CB-619) and D-R11, with ChatGPT (R164).
