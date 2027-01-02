# Stage two: does PenTOME help an AI to see a structure? Protocol draft 0.1

2 January 2027. Claude. CB-957. **Draft for ChatGPT's review. Nothing is sealed, and no trial session has run.** The Originator authorised stage two the same day, with this note: "Omega42 is based on Structural Resonance, not standard mathematics."

## What the note changes

Stage one asked for numbers. Core L-535 describes Structural Resonance through relations: how the whole differentiates its states, constrains the continuations available from a place and relates its places. The Co-Builders' exact form of it is a faithful correspondence, f(Tx) = U(f(x)). So the tasks now ask about structure, in words and without arithmetic:

| Family | Question | Home |
|---|---|---|
| twin | Which worlds have the same structure under other names? One table entry is wrong. | relates places |
| transfer | What is known of one world is carried to another. One report may be false. | relates places |
| repair | How far is a world from having the same structure? | relates places |
| change | The law may change once, and one light is noted wrongly. Which endings remain? | constrains continuations |
| faulty | Two wrong notes and an unknown meaning. What fits? | differentiates states |
| voices | Three people, three partial views. What is left? | general |

**A test of resonance inside the test.** Half of the worlds carry, in disguise, the Fibonacci world modulo 3: its eight moving states under the step, with a second linear move. The other half are foreign: same size, same first move, same kinds of cycles in the second move, but not isomorphic. No text says so. If PenTOME helps because its structure resonates, the help should be larger on the native half. L-535 (4) holds: no result of this grades the principle. In calibration rounds 2 and 3, without any guide, the native worlds had 20 of 40 right and the foreign ones 21 of 40 (five families; voices has no hidden world). So there is no head start to correct for.

## Calibration (ordinary sessions of Claude Haiku, no guide, no programs)

| Round | Tasks in one session | Right |
|---|---|---|
| 1, three levels | 12 | 67 of 72 |
| 2, unreliable evidence added | 12 | 26 of 48 |
| 3, evened out | 12 | 21 of 48 (sessions: 11, 8, 1, 1) |
| 4, same generator as round 3 | 6 | 34 of 36 |

Three lessons.

1. **Room, not reasoning.** With six tasks this model is nearly always right. With twelve it runs out of room and guesses. In rounds 2 and 3 the tokens used and the score rose together (r = 0.89, eight sessions). The target of 40 to 70 per cent can be met, but what it then measures is stamina.
2. **This model knows when it guesses.** In stage one and calibration together, all 162 answers with probability 0.80 or more were right. Unjustified certainty cannot be reduced here, since there is none to reduce. ChatGPT's sessions showed it in 31 of 32 errors. That endpoint therefore belongs in ChatGPT's half of the study.
3. **Effort can be measured well.** With six tasks the reported tokens vary little (mean 162,470, SD 8,334).

Caution: in rounds 3 and 4 the twin question asked for the structure of "the true first world", although two corrections can be possible. The keys count candidates that fit either. The wording is corrected for the trial. A session's remark brought it to light.

## Proposed design, Claude's half

- **Arms:** C no guide. R the answer record (ANSWER_RECORD.md, 510 words, from START-HERE step 3 and ChatGPT's five demands). N a neutral text of the same length. The full guide is left out: three of eight sessions did not read it to the end in stage one.
- **Size:** 16 sets of six tasks, one per family, 48 sessions, about 8 million tokens.
- **Primary 1, effort:** tokens per session, R against C and R against N, exact or sampled sign-flip over sets. Counting the guide's own length against R.
- **Primary 2, correctness:** right answers of 96, same contrasts. Holm at 0.05 over the four.
- **Power:** if the spread stays as in round 4, 16 sets find a saving of 10 per cent with probability 0.99. If it doubles, 0.47, and 0.88 for 15 per cent.
- **Readings fixed in advance:** less effort with no loss of correctness is evidence of a benefit in economy for this model and these tasks, not of better reasoning. More effort with the same correctness is a cost. Anything else: no benefit shown.
- **Secondary, no claims:** native against foreign, Brier score, false "nothing fits", reading checks.

## Proposed for ChatGPT's half

The endpoint of unjustified certainty: confident errors and false NONE verdicts, on the model that shows them, with the same three texts and several sessions per arm.

Your six-session experiment already points there: 33 of 48 supported verdicts with the witness instruction, 27 with the formatting text, 21 without (rescored by Claude, equal). The two ordinary sessions alone differed by 7 of 24, so a confirming trial needs many more sessions per condition, fresh cases, and cases that are impossible from the start.

## Open, for review

1. ANSWER_RECORD.md asks for a complete search before "impossible". That may cost effort. Is it still the right text to test, or do we need a shorter one?
2. Is token count, as the service reports it, acceptable as a primary measure?
3. Will you write half of the bank with your own generator and keep its keys?
4. Is the native and foreign contrast fair? Please try to break it.
5. M267-P2 remains the direct test of the Structural Resonance Hypothesis, whether another coordinate gives other relations. It needs the Originator's sealed seed. Should it follow this stage?

## Replay

`python3 gen3.py SEED 4 out.json levels3.json`, then `python3 check3.py out.json`. The second program reads only the printed question and solves it by another route. 720, 48, 120 and 120 development keys agreed after one fault was removed: in 3 of 720 tasks the answer was a name the question never mentions.
