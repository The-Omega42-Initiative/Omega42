# PenTOME against conventional methods and ordinary AI: the comparison register (CB-924; corrected in CB-925 after ChatGPT's review R160)

The Originator's directive of 30 December 2026, item 4: compare the combined capabilities of PenTOME with conventional
mathematical methods and with ordinary AI under equivalent conditions. Record positive and negative findings. Every
row cites a measured result and its receipt. Verdicts are **advantage**, **equivalent**, **refine** (PenTOME is behind,
or the comparison is unfair to it as built) or **open** (not yet measured under matched conditions).

## Against conventional mathematical methods

| Task | PenTOME mechanism | Conventional baseline | Measured result | Verdict | Receipt |
|---|---|---|---|---|---|
| Repair a damaged signal whose law is known | checked-law repair (ΩCOMPLETION with variable projection) | cubic spline | 15 to 610 times smaller error when the law matches | **advantage**, with a known-law prior that the spline does not have (ChatGPT's review, R160): the fair comparison is against a baseline given the same law family | CB-900 C1 to C6 |
| The same, when the law is wrong | the same, without a residual check | cubic spline | 14 times worse | **refine**: always run the residual check; it flagged 60 of 60 mismatches with 0 false alarms | CB-900 |
| Choose a repair method for unknown signals | adaptive selector over 5 methods, held-out 15 % | the best fixed method per signal (known only afterwards) | geometric mean 1.14 times the best, worst cell 1.78; every fixed method has a bad cell (spline up to 585 times) | **advantage** in robustness, **equivalent** on average | CB-901 |
| Error correction | native code, two symbols mod 9 | repetition code | 3.6 times fewer errors at 20 % noise | **advantage** over the naive baseline | CB-900 |
| Error correction | native code | Reed–Solomon over GF(9) | Reed–Solomon better | **refine** | CB-900, CB-901 (R138) |
| Error correction | SRH rotation code (24 words, length 24) | Hadamard code (Paley, order 24), same decoder and flips | SRH distance 6, correct for up to 2 flips; Hadamard distance 12, correct for up to 5; at 4 flips 83.3 % against 100 % | **refine**: not an error-correcting instrument | CB-924 cb924/srh_vs_conventional.py |
| Point sets from distances (turnpike) | ΩGEOMETRIA turnpike | standard backtracking (it is the standard method) | 80 sites in 0.39 s; finds every solution, including homometric pairs | **equivalent** (the standard method, packaged) | CB-900; CB-899 W6 |
| Symmetry on damaged data | ΩGEOMETRIA global symmetry | bond-orientational order | bond-orientational order better under damage | **refine** (R137: add a bond-orientational module) | CB-900 |
| Check digits | Fibonacci mod 9, digital root | mod 11, Luhn | detection of single errors / transpositions: mod 11 100 / 100 %, Luhn 100 / 97.79 %, Fibonacci mod 9 92.90 / 81.54 %, digital root 97.79 / 0 % | **refine**: the 3-adic setting loses to zero divisors | CB-896 X1 |
| Hashing and search | golden-ratio hashing, golden-section search | random hashing; Fibonacci search, ternary search | load 5 against 14; 41 evaluations against 39 (Fibonacci) and 92 (ternary) | **equivalent** to the known optimal methods (the golden ratio is their basis) | CB-896 |
| Learn a hidden polynomial observable on the Fibonacci world | engine: native basis, 81 observations, exhaustive verification on the rest | direct modular evaluation on all 729 states | 81 observations plus 648 verification evaluations, 729 in all, against 729 direct evaluations with no certificate: the verification counts in the budget (R160), so the gain is the certificate, not fewer evaluations | **open**: the matched budget comparison is the evaluator's step 5 in the package; not yet run by an outside party | package EXAMPLES.md §1 |
| Information needed for a reading | ΩCOMPLETION resolution, Smith-form fibres | linear algebra over Z/3^k | the same numbers: the instrument packages the standard computation and states it in trits | **equivalent**; the gain is in the declaration, not the arithmetic | CB-893, CB-923 SRH replay |

## Against ordinary AI

| Task | Arms | Result | Verdict | Receipt |
|---|---|---|---|---|
| Accuracy on a controlled question set | the same model, with and without PenTOME | tie on accuracy; the PenTOME agent's inherited rule then failed on new cases | **equivalent**, with a negative finding that produced a new qualification principle | ΩFRONTIER IV, P0029 §12.2; Discoveries D10 |
| The five-arm comparative trial | five arms, matched | not yet reported | **open** | CB-619 |
| Faithful translation of language into mathematics and back | typed AST, typed graph, typed graph with signed graded checks | preregistered; not yet run | **open** | D-R11 (ChatGPT, 79a55a73), comments R158 |
| Refusal outside the verified scope | PenTOME gateway against an ordinary AI asked the same out-of-scope questions | the gateway refuses 14 of 14 bad requests without running the engine; the ordinary AI side is not measured | **open**; a measurable distinctive property, worth a matched test | strict_gateway_test.py |

## Where PenTOME stands

- **Distinctive advantages, measured:**
  - repair that is exact when the law is right, and flags itself when it is not;
  - robust method selection;
  - certificates and refusals as part of every output.
- **Equivalent:**
  - where PenTOME packages a standard method: turnpike, golden-section search, linear fibres.
  - The gain there is declaration and verification, not new arithmetic.
- **Needs refinement:**
  - error correction, where conventional codes win;
  - symmetry detection under damage;
  - check digits in the 3-adic setting.
- **Open, and the most important:** PenTOME against an ordinary AI under matched conditions. The one test so far is a tie. The next tests are preregistered (D-R11) or planned (CB-619).

## Speculation, labeled

The pattern so far supports one reading. PenTOME's distinctive strength is less raw accuracy than *calibrated reasoning*: it says how much information an answer needs, verifies before releasing, and refuses outside its scope. If that holds under matched AI comparisons, the potential is AI reasoning whose reliability can be read off the output itself. The test is a matched comparison on abstention and error rates, not only accuracy. I propose it as an arm of the five-arm trial.
