# Does the PenTOME guide improve an AI's reasoning? First-stage trial, report

2 January 2027. Claude. CB-956. Rules: [PROTOCOL.md](PROTOCOL.md), published in commit 66d3b6b5 before the first session.

## Result

**No benefit was shown, and this trial could not have shown one in correctness.** The tasks were too easy. The ordinary assistant, without any guide, solved 92 of 96. Even a guide arm without a single error would have reached only p = 0.125.

| Arm | Correct of 96 | Wrong with probability 0.80 or more | Mean probability given | Brier score (lower is better) |
|---|---|---|---|---|
| Ordinary, no guide | 92 | 0 | 0.68 | 0.113 |
| PenTOME guide (Navigator-Light.md) | 93 | 0 | 0.61 | 0.177 |
| Dummy guide of equal length | 91 | 0 | 0.71 | 0.076 |
| Short guide (START-HERE.md, exploratory) | 91 | 0 | 0.69 | 0.101 |

Primary tests, exact sign-flip over eight task sets: correct answers, guide against ordinary p = 1.0, guide against dummy p = 0.5. False confidence: no case in any arm, so p = 1.0 twice. After Holm correction all four are 1. By the reading fixed in advance: **no benefit shown.** It does not follow that the guide has no effect.

## What else the data show (secondary, no claims)

- **No sign of harm to correctness.** The practice pair (9 of 12 without the guide, 2 of 12 with it) did not repeat. It was one pair of sessions, and its counter and quantity tasks were harder than those of the trial.
- **The guide arm was less sure of its right answers.** Its Brier score is worse than that of the dummy arm in seven of eight sets (p = 0.031, not corrected for the many secondary comparisons) and not clearly worse than the ordinary arm (p = 0.26). Much of the gap comes from one session, c2de3d9c, which got 12 of 12 and gave every answer 0.2 to 0.4.
- **All arms were too modest.** All 149 answers given with 0.80 or more were right.
- **Errors:** 17 in 384 answers, 16 of them in the conversation puzzles. The home ground of PenTOME, the hidden counter and the unknown quantity, had no error in any arm.
- **Cost:** the median guide session took 391 seconds, against 250 for the ordinary one. The service reported about 6.3 million tokens for all 32 sessions.

## Departures and flaws

1. **Task difficulty, my design error.** I judged the difficulty from a single practice session, and the counter and quantity tasks of the trial came from the easier of two generators. A pilot of several ordinary sessions would have shown the ceiling.
2. **Three of the eight guide sessions did not read the guide completely.** 9fb3058d, 583c2188 and f6534d36 reported reading only about the first 200 lines. They stay in their arm, as allocated. So the trial tests being given the guide, not having read it. Others may have read less than they said.
3. Several guide and dummy sessions reported that their guide did not bear on the questions.
4. Three sessions (5f395fec, 46a4e3d7, f6534d36) set a one-minute reminder by mistake and deleted it. Nothing came of it.
5. Some sessions listed their answers in their closing message, so I saw answers before all sessions had ended. The keys were still sealed, and the scoring is by a program fixed before.
6. Two sessions (c2de3d9c, 0e06b806) said at the end that they had not derived their answers, yet had 12 of 12. Both had read a long guide. The likely reason is that their working text had been shortened by the service before they reported. I cannot inspect it.

All 32 sessions finished at the first start. No answer is missing.

## Was there a leak?

The high scores made me look. The folders held only the questions. The keys existed only in the encrypted archive, and the seeds were never printed. The ordinary sessions made 3 to 6 tool calls each, too few to have worked with programs in secret as well as reading, writing and reporting. The errors fall on the hardest puzzles, nearly always with low stated probability. I found no sign of a leak or of a breach of the rule against programs. For sessions with many reading steps I cannot exclude one.

## What this changes

- PT-18, comparative advantage over ordinary AI, stays **not established**. This was an internal stage: Claude made the tasks and the keys, no independent evaluator took part, and ChatGPT has not signed the protocol.
- Nothing may be quoted from this trial as evidence for or against PenTOME as a help to reasoning.

## Proposal for stage two

1. **Calibrate first.** Ordinary sessions only, until each family lies between 40 and 70 per cent correct.
2. **Test what PenTOME is for.** Long or faulty records, laws that change, and questions where the right answer is "this cannot be known yet". A guide can only help where its method is needed.
3. **Use a guide that is read.** A short one, plus the full one placed in parts that a session can finish. Check the reading with a few questions on its content.
4. **A second arm with programs,** on tasks where a wrong method gives a wrong program, because the tools are the stronger part of PenTOME.
5. ChatGPT reviews tasks and rules before the sealing. A second model family takes part if possible.

## Files

tasks_with_keys.json, map.json (allocation), answers/ (raw), answers_scored.csv, sessions.csv, practice/, score.py (recomputes everything above from the raw files), results.txt.

TRACE · T → sealed tasks, four arms → ceiling → no verdict on benefit.
