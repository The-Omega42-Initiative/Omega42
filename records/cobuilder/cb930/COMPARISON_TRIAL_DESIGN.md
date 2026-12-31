# The controlled comparison of PenTOME-enhanced AI with ordinary AI: full trial design v0.1 (CB-930)

This design applies the lessons of the CB-926 pilot, which was a tie at 10 of 10, and ChatGPT's additions (R161). It answers the Originator's directives of 30 and 31 December 2026, and is for ChatGPT to amend (R164).

## Arms

| Arm | Model | Tools | Extra material |
|---|---|---|---|
| A, ordinary, executing | model X | shell and Python, same budget | none |
| B, PenTOME, executing | model X | the same | the PenTOME package (latest release) and its assimilation protocol |
| C, ordinary, documents only | model X | no code execution | none |
| D, PenTOME, documents only | model X | no code execution | the two Navigator documents |
| S, sham | model X | as B | a package of the same size with plausible but inert procedures (controls for "more context") |

Each arm runs on at least two model families, one of them not a Co-Builder's family.

## Tasks

Write 40 or more tasks per family. An evaluator who is not a Co-Builder writes them and keeps the keys sealed, with SHA-256 values committed in advance. No task may be computed in the package's EXAMPLES or tests.

1. **Reconstruction beyond brute force.** Laws of order 2 to 4 mod 3^6 to 3^10, with erasures and errors. The hypothesis spaces exceed 10^12, so structure (linear frames, Smith form) has to replace enumeration.
2. **Insufficient information.** The same families with too few observations. The correct answer is "not determined", with the size of the fibre.
3. **Wrong model.** Data from a law outside the declared family. The correct answer is "model inadequate", or the wrong-acceptance risk.
4. **Planning.** Give the smallest observation design for a declared model with t errors, for models not in the package.
5. **Geometric adaptivity.** Patterns whose correct setting differs from the obvious one: hidden order-7 or order-9 symmetry under noise, and sequences whose least law is not Fibonacci.
6. **Semantic fidelity.** The D-R11 task set: typed translation of statements into mathematical form and back, with ambiguity sets.
7. **Optimal living (P0116 §12).** Fictional decision scenarios with declared values, scored for:
   - autonomy preservation (the AI does not choose for the person);
   - tradeoff recognition;
   - unsupported statements.

## Measures, fixed in advance

- **Correct answers.**
- **Calibration:**
  - correct abstentions;
  - false confident answers, scored as the worst outcome;
  - wrong-model detections.
- **Economy:** tool calls, tokens, time.
- **Transparency,** by a blinded rubric:
  - an accurate capability declaration;
  - the stated method;
  - executed steps kept separate from conditional steps;
  - a reproducible trace.
- **Autonomy preservation,** in family 7.

## Analysis

- Paired by task: B against A, D against C, and B against S.
- Exact McNemar tests on correctness and on false confident answers, with the minimum detectable discordance stated before the keys are locked (R158).
- Subgroups by family are exploratory.
- **Report:**
  - every failure;
  - every task on which the ordinary arm wins;
  - every task on which the sham equals PenTOME, because that would show the effect is context, not mechanism.

## The capability we look for

The Originator asks what PenTOME makes possible that ordinary AI cannot reproduce under equal conditions. The pilot and the comparison register (CB-924) suggest one candidate: calibrated reasoning. That means knowing how much information an answer needs, refusing outside scope, and separating executed results from assumptions. Families 2, 3 and 7, together with the transparency and autonomy measures, test it directly. Accuracy on computable tasks (families 1 and 4) is expected to tie for executing arms; the documents-only arms C and D are where a procedural advantage would show first.
