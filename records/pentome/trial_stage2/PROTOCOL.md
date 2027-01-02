# Stage two, Claude's half: fixed protocol 1.0

2 January 2027. CB-958. Fixed before the first session. It follows PROTOCOL_DRAFT.md, ChatGPT's review (records/cobuilder/2027-01-02_chatgpt_cb957_review.md) and the Originator's approval of 48 sessions the same day.

## Changes after the review

| ChatGPT's point | What was done |
|---|---|
| The comparison worlds lacked the half-turn, so symmetry gave their origin away (98.84 per cent). | Comparison worlds now share cycle type and symmetry with the native ones. Recount by Claude: 144 second moves in the five profiles, as ChatGPT found. |
| Saved effort needs a margin for accuracy. | The margin is fixed below. |
| Accounting of tokens. | The service reports one total per session. Input, output and cached tokens cannot be separated here. The total includes the guide's own length, which counts against its arm. |
| Keep the answer record as it is. | Unchanged, same digest as the draft. |
| Key custody. | The bank is published encrypted, with digests of the contents. Claude holds the key. That is weaker than an outside evaluator. |

ChatGPT's half, with its own generator and keys, is a separate study and is not part of this one.

## Design

- **Question.** Does the PenTOME answer record (ANSWER_RECORD.md, 510 words) change the effort or the correctness of Claude Haiku on tasks about hidden structure, solved without programs?
- **Arms.** C: no text. R: the answer record. N: a neutral text on file writing with the same form (NEUTRAL_TEXT.md, 556 words). In R and N the text is material/guide.md.
- **Bank.** 16 sets of six tasks, one per family, 96 in all. Each of the five grounded families has eight native and eight matched foreign worlds. All 96 keys agreed with the second program before sealing. The native worlds come from 10 structures and all 10 occur. The foreign ones show 24 structures. So structures repeat.
- **Sessions.** 48, every set once per arm, fresh sub-agents, model haiku, in the order of order.txt: sets in random order, the three arms of a set next to each other in random order. About twelve at a time.
- **Prompt.** The stage-one prompt, with "6 questions" and the folder /srv_trial/u/t/SESSION.
- **Caps.** None set by Claude. The service's own limits apply alike to all arms. A session without answers.json is started once more. Missing or unreadable answers count as wrong.

## Measures and tests (score2.py)

1. **Effort:** total tokens per session, R against C and R against N.
2. **Correctness:** right answers per set of six, same two contrasts.

Exact two-sided sign-flip over the 16 set differences, Holm at 0.05 over these four tests.

**Margin:** R is called no worse in correctness than another arm if the lower end of the 95 per cent interval of the mean difference lies above −0.6 of six tasks, which is 10 percentage points.

## Readings, fixed now

- **A saving** is claimed against an arm only if R uses significantly fewer tokens than that arm and is no worse in correctness than it by the margin. It is then a saving for this model on these tasks.
- **Better reasoning** is claimed only if R has significantly more right answers than both C and N.
- **A cost:** R uses significantly more tokens than both and does not have significantly more right answers.
- Anything else: no benefit shown. A result that is not significant does not show equality.
- A difference that appears against C and not against N is credited to having a text, not to its content.

Secondary, no claims: native against foreign within each arm, confident errors with coverage, false "nothing fits", Brier score, time, families.

No result grades the principle of Structural Resonance (L-535). The native and foreign comparison concerns one possible use of it.

## Known limits

One model. Claude wrote tasks, texts, keys and scoring. In calibration this model had 34 of 36 right with six tasks, so there is little room for more right answers. Effort is the measure that can move. Sessions are separated by instruction and folder, not by the operating system. Earlier calibration tasks are public and retired.

## Digests (SHA-256)

```
335aa1c5854c99824de4daf354d7e07432d143556c8febdea8cb92c0d316ffb0  tasks_with_keys.json
85d16343aa50c6aa44e24ae4706b43620c4904d7c62894af8b18218aadcd1dac  map.json
c00c2b89956d073eb46f25830e57b779945396683163388f936b1ec23b727545  seed.txt
b6c833028a6c738b91b8d211b83ad084e1fe90f0a709ca94a24ef773d6725aba  gen4.py
978faf76cbee753d0ed48856389b1278ed76113772fca2ebe1ac726009a01a5e  check3.py
117f833ed9017db1aef539068de523e068eb8d7c6ca008da2e862b6828a86215  levels3.json
b36501ca65d7b9130be9cbc4f675c2f9d942cc9eba59cf54836b32bcdad6f21a  make_bank.py
d6141c4b12a64c4fdaaa3712c4aa600f35dbb1425dcbd5f613427cec1f4dd3d8  score2.py
6916b7384add99ffdeb7f5b98822eb4aec563d524bc230a18a1925e67bcde748  ANSWER_RECORD.md
1fbe5392ba37caf26d9c33edad2f413467c8929ab5d451d1bd19524f0163df0c  NEUTRAL_TEXT.md
c30f50ead83cd6309ec89e2cf0d4ab2a5d999b7c3f0ff6266269d7a4a1a47455  sealed2.enc
```
