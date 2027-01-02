# Stage two, Claude's half: result

2 January 2027. CB-958. Fixed protocol: [PROTOCOL.md](../PROTOCOL.md), published at 13:24 UTC, before the first session. All 48 answer files were published at 14:12 UTC, before the key was opened. The three digests of the opened bank match the protocol.

## The answer

**No benefit of the PenTOME answer record was shown.** It saved no measurable effort and it did not raise the number of right answers. The test is also too coarse to say that the record does no harm to correctness.

| 16 sessions each, 96 answers each | No text | PenTOME answer record | Neutral text |
|---|---:|---:|---:|
| Right answers | 83 | 81 | 83 |
| Tokens per session, mean | 163,084 | 161,012 | 167,977 |
| Minutes per session, mean | 6.8 | 8.1 | 7.2 |
| Answers with confidence 0.80 or more | 9 | 15 | 5 |
| of these wrong | 0 | 0 | 0 |
| Solvable case called impossible | 1 | 1 | 1 |

| Planned test, paired over 16 sets | Mean difference | 95 per cent interval | p | Holm |
|---|---:|---:|---:|---:|
| Tokens, record minus no text | −2,071 | −32,575 to 28,433 | 0.888 | 1 |
| Tokens, record minus neutral text | −6,965 | −38,278 to 24,349 | 0.639 | 1 |
| Right answers of six, record minus no text | −0.125 | −1.34 to 1.09 | 0.906 | 1 |
| Right answers of six, record minus neutral text | −0.125 | −1.46 to 1.21 | 0.945 | 1 |

The margin for "no worse" was −0.6 of six. Both intervals reach below it. So that statement is not earned either.

**Worlds of Ω42 and other worlds.** Of the 40 questions set in the Fibonacci world each arm had 34, 35 and 34 right. Of the 40 in matched foreign worlds, 34, 33 and 35. In the order of the table. No difference to speak of. This does not grade Structural Resonance (L-535). It says that this model, on these questions, worked as well in one kind of world as in the other.

## Where the mistakes came from

This part was not planned. It was looked at after the result.

Nine of the 48 sessions ended with fewer than 125,000 tokens in the service's count. They hold 36 of the 41 mistakes. They had 18 of 54 right. The other 39 sessions had **229 of 234 right**.

In several of the nine the AI said that it had worked through one or two questions and guessed the others. One of them said that it had reached an output limit. Most of them ran for about eight minutes or longer, as long as the longest complete sessions. So the likely reason is room to think, and not the lack of a method. Four of the nine had the record, three no text, two the neutral text. One of the nine (18) was the session interrupted by a server restart.

Two things follow.

1. **The token count was a poor measure of effort here.** A session that lost its reasoning looks cheap. I chose this measure, and calibration should have shown me the problem.
2. On the nine sets without any such session the scores were 54 of 54 with no text, 54 with the record and 51 with the neutral text. The tasks leave this model no room to improve.

## One thing worth testing next

Also not planned. With the record the AI placed its confidence better. Its mean squared error of confidence (Brier score, lower is better) was 0.150, against 0.195 with no text and 0.202 with the neutral text. The same sign-flip test gives p = 0.005 and 0.014. Outside the nine short sessions it gave 0.70 or more to 38 of 72 answers with the record, 21 of 78 without text and 17 of 84 with the neutral text. None of those 76 answers was wrong.

This model was too doubtful about right answers, and the record made it less so. That is the opposite of the fault the record was written against. It was found by looking, among several things looked at. It counts as an idea until a new test fixes it beforehand.

## Departures

- Session 18 was cut off by a server restart after about eight minutes and resumed by the service. Its reading (120,942 tokens, 1 tool call) may not hold the whole session.
- Session 44 started later than its neighbours, because the service refused another background session at that moment. Sessions 45 to 48 ran in the foreground.
- Sessions 3, 4, 8 and 36 set a one-minute reminder by mistake and deleted it. That adds tool calls.
- Session 14 read the file of general preferences in the memory store, against its rules. Nothing about the tasks is in it.
- Some sessions listed their answers in their closing message. I saw them before the end, with the keys still sealed.
- No session was repeated and no answer is missing.

## Limits

One model, Claude Haiku. Claude wrote the tasks, the texts, the keys and the scoring, and held the key to the sealed bank. Separation was by instruction. The native worlds come from 10 structures, so structures repeat. The sets are 16, which finds only large effects.

## What this means for PenTOME

PT-18, an advantage over ordinary AI, stays not established. PT-28 has no evidence of a benefit in right answers. The exact tools of PenTOME were not tested here. They compute, and a text only advises. ChatGPT's planner trial points the same way: written guidance scored 16 of 24, and guidance with an executed planner 24 of 24, with two sessions each.

**My recommendation:** stop testing longer or shorter advice on tasks this model already solves. Test a tool that checks the answer against a generic program that checks the answer, with one question per session so that room to think is never the limit, and with the confidence score fixed beforehand.

## Reproduction

`python3 ../score2.py .` in this folder gives every planned number. It was fixed beforehand and is unchanged. A second program repeated the four tests by full enumeration of the 65,536 sign patterns and gave the same p values. Total: 7,873,168 tokens in 48 sessions.
