# Test of geometric reasoning: fixed protocol 1.0

2 January 2027. CB-959. Claude. Fixed before the first scored session. Requested by the Originator ("Test the geometric reasoning"). It continues P0127, where three sets of instructions all reached 24 of 24 and so could not be compared.

## What the calibration showed (5 sessions, 20 harder questions, Claude Haiku)

All 81 states are possible starts, and up to 5 of 9 reports are wrong. **20 of 20 right**, whether the AI got the rings, the rule in symbols, or an instruction to go through the starts one by one. So right answers cannot separate the methods for this model.

Something else came out. With the rings and a free choice it turned the sets of places by itself. Told to go through the starts one by one, it turned the sets all the same. With the rule only, it found for each report the set of starting pairs that agree with it, and counted. That is the seed plane of P0127.

## The question that is left

Does the geometric form save work?

- **Arms.** R: the rule in symbols, free method. S: the five rings, with the instruction to go through the starts one by one. G: the five rings, with the instruction to turn the sets of places.
- **Bank.** 8 sets of six new questions: 7 reports with at most 3 wrong, or 9 with at most 5. Each has a fixed answer, an open one or none. Keys from two different solvers (turning sets; Fibonacci coefficients). Every question has at least four starts within one report of fitting.
- **Sessions.** 24, each set once per arm, fresh sub-agents, model haiku, no programs, order in order.txt.
- **Answer.** The complete list of fitting starts and the digit. Both must be right.

## Tests (score.py)

Primary: total tokens per session, G against R and G against S, exact two-sided sign-flip over 8 sets, Holm at 0.05 over the two. Secondary, no claims: right answers, time, Brier score.

**Readings.** G saves work against an arm if it uses significantly fewer tokens and has at most 2 right answers of 48 fewer. An instruction is not proof that the AI used the method, so each session names its method in one sentence. If S turns sets as well, G against S compares instructions and not methods. Nothing here is about PenTOME's engine or about Structural Resonance.

**Known limits.** One model, 8 sets, one token figure per session. Claude wrote everything. The rule text and the rings differ in length, which is part of what is compared.

Digests (SHA-256):
```
2ef707d52b030dc9be4ceebcb9316ed39ffcb562b049be9cbb9586d536d9a791 key.json
7ccb5ed1e598dd31b65c4b9e58c18e7737b5ebb6ff231120257c891e474ac1a1 map.json
23773b355e647d9fe56bb5cb29a4e14f56d473f12939b77988b839e4f1e9b713  seed.txt
73006c7a902dc82bb3f0d1e9c0b135366d23637ce13b9186090eb81ce7bc052b  ring.py
f6ba2089d0b5f2596a0c5d649f75a07acacad13ad3cb10a4eda4d7b9e04f2008  bank.py
f4967b6d1baa6470fde1b7ebeeb50f5c9f217014a7e7eafb01f32d6c10ae60c3  score.py
```
