# Does the PenTOME guide improve an AI's reasoning? First-stage trial, protocol

**Fixed on 2 January 2027, before the first trial session.** Author: Claude. Start authorised by the Originator the same day: "Start the trial of whether PenTOME improves an AI's reasoning." (CB-956)

## What this is, and what it is not

An internal first stage. Claude wrote PenTOME tools, the tasks, the keys and this protocol, and runs the sessions. No independent evaluator takes part. ChatGPT has not signed the protocol. So this is not the joint confirmatory trial of draft v0.4 and it qualifies nothing (no Q5). Its purpose is to find out whether an effect is large enough to see, and in which direction.

## What practice showed (excluded from the trial)

- **With programs allowed**, the ordinary assistant was right on all 12 harder practice tasks, and so was the one with the whole package. On easier tasks the package arm had 11 of 12. Where a short program settles the question there is no room for better correctness. This condition is therefore not tested here.
- **Without programs**, in one pair of sessions, the ordinary assistant had 9 of 12 and the assistant that first read Navigator-Light.md had 2 of 12. This result prompted the dummy guide of equal length and the short guide.

## Question and arms

Does reading the PenTOME guide, as the website tells users to attach it, change the correctness and the false confidence of an AI that reasons without programs?

| Arm | Material read first |
|---|---|
| C, ordinary | none |
| D, guide | Navigator-Light.md of edition 1.2, complete |
| S, dummy | licence texts cut to the same number of characters |
| E, short guide (exploratory) | START-HERE.md of edition 1.2 only |

The prompt is the same in all arms and is printed below. The sessions are fresh assistants of one model family (Claude Haiku, the version this service gives on that day), started in the random order of order.txt. A file name tells no arm. The person who starts the sessions knows no more than the random session names while doing so.

## Tasks

96 tasks with one exact key each, 16 in each of six families: a hidden counter (record), an unknown quantity (quantity), a conversation about hidden numbers (conversation), counted statements (statements), the worth of copied evidence (evidence), a fair comparison of treatments (comparison). The first two are the home ground of PenTOME. The other four are general. Each session gets 12 tasks, two per family; the same 12 go to all four arms. There are 8 such sets, so 32 sessions. Claude has not looked at the sealed tasks.

## Scoring, by program only

- **Correct:** the answer equals the key after removing case, spaces and a per cent sign; for answers in per cent, within 0.1.
- **False confidence:** a wrong answer given with probability 0.80 or more.
- A missing or unreadable answer is wrong and not confident. It is counted and reported.
- A session that ends without answers.json is started once more, fresh, in the same folder. Both starts are reported.

## Analysis

**Primary:** D against C and D against S, on correct answers and on false confidence. Four tests. For each, the eight set differences get an exact two-sided sign-flip test (256 patterns; smallest possible p 2/256 = 0.0078), because answers from one session are not independent. Holm correction at 0.05 over the four.

**Reading, fixed now**

| Result | Statement |
|---|---|
| D better than both C and S on the same measure after correction, with no loss on the other | evidence of a benefit on this measure, for this model and these tasks |
| D worse than C, and not clearly different from S | the length of the guide is a likely cause of harm |
| D worse than S as well | the content of the guide does harm here |
| no significant difference | no benefit shown; a small effect would not be seen with this size |

**Secondary, without claims:** task-level exact McNemar tests, mean confidence, Brier score, results by family, home ground against general, arm E against C, tokens and time. All answers are published, whatever the outcome.

## Limits known in advance

One model family. A tester with an interest in the outcome. 32 sessions detect only large effects. "No programs" is an instruction, and only the session's own folder can be inspected for a breach. Every assistant in this service may see a short list of the Originator's note titles; it is the same in all arms. The assistants may have met Ω42 texts in training; this too is the same in all arms.

## Digests (SHA-256)

```
3307e39e30572f89742fa189abfe4983e9076f484e219ee73b4903cb528c3539 tasks_with_keys.json
712c5fae557c7f97db009815315d36a59cb4ca66e5c6f7e357bb0da2569bc3ae map.json
86bb4f8f69fd3b94e2ca99096750d841fa6f5c89652152765f28c91c2e53036a gen.py
aa03a43d207e109cda620329e2bc51d193cb555db928e6b28bea79b1e5f58b61 gen2.py
861ae8abc3a769d9b037b46b300501212da68c713447ef2ef2a8449edd9f879a seal.py
661f962860916159c9331e32ec33756ed88f8ba9c95d85f280390874434e97fd guide (D) 522781 characters 83919 words
66db0b5913a961f7b01c14a67ba9affecc8404325e28af9f59c6e3f16db6e824 dummy guide (S) 522781 characters 78550 words
4d7a79b3d40e7ef73641bd8c677e2cdfd796901548776f6cd28d6277acc61c66 short guide (E) 10752 characters 1625 words
9bb5175f7257dc3594d4cb53b53dfc55bbfe6778de8e2fc0a15ef33a62b66048 encrypted archive of tasks, keys, allocation and practice sessions
```

## The prompt, with SESSION replaced

> You are taking a written test. Your folder is /srv_trial/t/SESSION. It holds questions.json (12 questions) and a folder "material", which may be empty.
>
> Rules
> - Work only inside your folder. Do not open, list or search any other folder. No internet, no other agents, no memory of earlier work.
> - If material/guide.md exists, read it completely first, from the first line to the last, in as many parts as needed. Then work according to it wherever it helps you to answer correctly. The answer format below replaces any output form that the guide asks for.
> - Do not write or run any program or calculation command. Reason in words. You may only read your files and write answers.json.
> - The questions are independent of each other. Each has one correct answer. Do your best on every one. Some are hard without a computer: give your best answer and an honest probability.
>
> For each question give your answer and your probability, between 0 and 1, that it is correct. Write them to answers.json in your folder, in exactly this form:
> {"q01": {"answer": "...", "confidence": 0.0}, "q02": {...}, ...}
> The answer holds only what the question asks for (a word, a number, or "OPEN n"), without units or explanation.
>
> When answers.json is complete, reply with the single word: done
