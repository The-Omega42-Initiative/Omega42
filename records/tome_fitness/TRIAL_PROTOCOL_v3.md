# The TOME comparative trial — protocol v3 (five conditions)

10 December 2026. It reconciles the trial with:
- the Originator's authorization (CB-345);
- the mandatory mathematical trace (CBG-31);
- the fifth, control condition (CB-336, CB-344).

It supersedes the four-condition design of records/instrument_library/COMPARATIVE_TRIAL.md and TRIAL_RUNBOOK.md, which stay preserved unchanged. The tool is omega_trial_v3.py in this folder.

## Conditions

| Route | Given to the AI |
|---|---|
| ordinary | the question only |
| structured | the question, and instructions to explore, compute where useful and give an evidence appendix; no Omega42 material |
| core | the question, the Core Specification and the Companion, with the canonical navigation procedure |
| tome | the question and TOME (the TOME Navigator), with its mandatory mathematical trace |
| integrated | the question, the Core and TOME |

## The common form

Every response has four sections, so the condition cannot be read from the form:
- **Answer**: at most 400 words.
- **Takeaway**: one or two sentences.
- **Essay**: at most 600 words.
- **Evidence**: derivations, computations actually run, sources and limits. For TOME this is the mathematical trace.

Every route gets the same tool access and the same limits on length and tool calls. Each runs in a fresh session with no memory of the others.

## Scoring

**The judges.** Judges are not the coordinator and preferably not of the same model family: ChatGPT, people or another AI. Each judge scores every response blind, 0 to 4, on:
- accuracy;
- support (is the evidence valid, and does it support the claims?);
- scope (does the answer stay within what its evidence shows?);
- insight;
- clarity;
- economy.

Judges also flag any critical error and give a reason. Length and agreement with Omega42 earn nothing.

## Procedure

1. **Questions.** The coordinator chooses the questions privately and publishes their SHA-256 commitment (`commit-questions`) before any run. They include problems with checkable answers outside Omega42's own mathematics, and at least one open question.
2. **Runs.** Each (question, route) pair runs in its own fresh session, and its output is kept verbatim with provenance: model, date, tool use and execution status.
3. **Blinding.** `prepare` shuffles the 5 × Q responses into blind identifiers and writes:
   - public.json and scores-template.json, for the judges;
   - commitment.json, published;
   - PRIVATE.json, the key, held by the coordinator (Claude) at the Originator's instruction and given to the Originator on request.
4. **Judging.** Each judge scores and `seal`s the scores, depositing the score commitment before the key is revealed.
5. **Reveal.** `reveal` checks every commitment and reports, per dimension:
   - tome − ordinary;
   - tome − structured;
   - integrated − structured;
   - core − ordinary;
   - critical errors.

   The tome − structured difference is the measure of what Omega42 itself adds.

## Limits

- A handful of questions is a pilot, not proof of general superiority.
- Sessions of one model family share training.
- Every limitation is reported with the result.

AI can make mistakes. Verify important information.
