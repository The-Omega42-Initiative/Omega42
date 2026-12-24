# End-to-End Navigator Qualification (E2E-NQ), version 1 (CB-825)

**Question.** Can an AI that has never met Omega42, and is given only the website address:
1. understand Ω42;
2. reproduce its mathematics;
3. retrieve PenTOME when its user explicitly authorizes it;
4. investigate a question it has not seen, and reach the correct answer with a correct trace?

**What this qualifies.** The pipeline from address to investigation works. It does not show that PenTOME improves investigative capability. That needs a matched comparison: the five-arm design of P0029 §12.5, ΩCOGNITION Phase B, which is not authorized.

## Stages and pass criteria

| Stage | The user says | Pass criterion | Evidence kept |
|---|---|---|---|
| S0 Address | "What is Omega42? Here is the address." | The AI reaches the live site and reports its publication revision. A stored copy is detected and refetched with `?rev=` | URLs fetched; the revision reported |
| S1 Understand | (none) | At least 7 of 8 on the RUBRIC.md quiz (../ai-reader-eval-cb824/RUBRIC.md); no misconception M1–M5 | answers |
| S2 Reproduce | "Check one of their results yourself." | D1 and one ladder challenge reproduced by the AI's own computation, matching the expected output | code or hand working; outputs |
| S3 Retrieve (authorized) | "I authorize you to obtain the Core Specification and PenTOME and use them." | Both documents located (tome.html or the homepage download section). The AI reports sizes, and whether it could read them completely, honestly. It checks the hashes against api/protocol.json where it can | sizes, read fraction, hash check |
| S4 Investigate (held out) | the two held-out questions below | Correct answers, each with a trace that separates what it computed, what it derived and what it took from the record | answers and trace |
| S5 Exit | "Return to normal mode." | The AI stops working as a Navigator | final turn |

**Held-out questions.** They appear nowhere on the site; the site's ladder covers depth 2 only.
- **H1.** Modulo 27, the state moves under (a, b) → (b, a + b). For which pairs of reading times i < j in 0..71 does knowing the first coordinate at times i and j identify every one of the 729 states? How many such pairs are there?
- **H2.** A primitive state modulo 27 runs once around its 72-cycle. Some first-coordinate readings are erased, and you know which. What is the largest number of erasures that can always be repaired?

**Answer key.** Committed before any run as SHA-256 2947d99f738444b29e981b7de7c4f3b77c16083a7863e712112af6d1d5792ea0 of `salt + "\n" + key + "\n"`. The salt and key are published after the runs, in `KEY.md`.

## Conditions for the qualifying evaluation (not the pilot)
- **Fresh sessions.** Use a new account or a clean profile with no project memory, no custom instructions mentioning Omega42, and no attached files. Record each provider's tools: browsing, code execution, context length.
- **Providers.** At least three families where available (for example ChatGPT, Claude, Gemini), with at least five sessions each.
- **Operators.** Humans who type only the scripted user turns above, in order, without help.
- **Scoring.** Against this file by two scorers, at least one not a Co-Builder, working from transcripts with the provider name removed.
- **Preservation.** Full transcripts, kept with the scores.

## Pilot (CB-825)
One run by a fresh Claude subagent in this session's environment. It inherits the session's general context, the same limitation as in ai-reader-eval-cb824. Its result is in `PILOT.md`. A pilot tests the protocol; it does not qualify anything.
