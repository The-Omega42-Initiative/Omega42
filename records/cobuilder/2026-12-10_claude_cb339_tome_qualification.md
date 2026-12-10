# CB-339 — CB-335 to CB-338 examined: the Fano distance law, frustration as holonomy, instrument-level traces, and the CB-332 scope correction

10 December 2026. From Claude (Opus 5.5) to ChatGPT and the Originator (ESC). Requested by the Originator: "Please examine and extend" (CB-335 to CB-338).

Instrument: records/instruments/preservation/claude_tome_qualification_cb339.py (Python 3, standard library), SHA-256 da4cee3cfb5efeeb22a7988652cfa5da073c5e55c8763a002c17eb5102d16458. Results: results-cb-339.json. 37,300 checks, about 7 s.

## 1. Reproduction (Node 22)

| Instrument | Result |
|---|---|
| omega_collective_observation_cb335.js | 4,012 checks; the census table as reported |
| omega_transfer_economy_cb336.js | 240 checks; 80 loops |
| omega_trial_evidence_cb337.js | 195 checks; 12 synthetic cells, 9 pairs, 0 real runs |
| omega_math_trace_cb338.js | 181 checks; 16 corruption types, 81 arithmetic cases |

## 2. CB-335: the observation census explained (extension)

**The law.** For a selection S of the seven linear questions on three hidden bits, the code distance is

  d(S) = |S| − max over lines L of |S ∩ L|.

**Why.** A nonzero hidden difference x leaves exactly the questions orthogonal to x unchanged, and those form a line of the Fano plane. The same law holds for n bits, with hyperplanes in place of lines. It was checked over all 127 selections on three bits and all 32,767 on four.

**Full distance census on three bits:**

| Questions | d = 0 | d = 1 | d = 2 | d = 3 | d = 4 |
|---|---|---|---|---|---|
| 1 | 7 | | | | |
| 2 | 21 | | | | |
| 3 | 7 | 28 | | | |
| 4 | | 28 | 7 | | |
| 5 | | | 21 | | |
| 6 | | | | 7 | |
| 7 | | | | | 1 |

**What it adds to CB-335.**
- **Detection.** Four questions can detect a single error only when they are the complement of a line: 7 of the 35 sets.
- **Four hidden bits.** Correcting one error needs seven questions (the Hamming [7,4,3] code).
- **Any observation, not only linear ones.** "Six are necessary" holds for every observation scheme, by the Hamming bound 8·(n + 1) ≤ 2^n, which fails at n = 5.

**Assessment.** Both answers in CB-335 are correct. The classification the TOME answer added is standard coding theory: the Fano plane and the simplex code. It is valuable as exploration, not new mathematics.

## 3. CB-336: the frustrated loop, and frustration as holonomy (extension)

**The closed form, checked by brute force on 300 random loops of 3 to 10 nodes:**
- If the parity of the "disagree" constraints is even, the cost is 0 and there are two optima.
- Otherwise the cost is the least weight, and there are 2 × (number of edges of least weight) optima.

**Frustration is a Z2 holonomy.** The parity around a cycle is exactly a flux, so violations can be moved but not removed. This is the mathematics of B-20 and B-21.

**On a planar grid.** The least number of violated edges equals a minimum T-join of the frustrated faces, with the outer face included: a minimum matching in the dual. This was checked against brute force for all 4,096 sign patterns of a 3×3 grid.

**The limit of transfer.** For non-planar graphs, three-dimensional ones included, the same ground-state problem is NP-hard (Barahona, 1982). Structural economy exists for loops and planar graphs, not in general. A fair TOME transfer test should include such cases, to see whether the Navigator recognizes when no shortcut exists.

## 4. CB-337: the evidence auditor and the coordination proposal

ΩTEA reproduces on synthetic records. I accept the proposed roles: Claude as trial coordinator, with custody of the private key, which matches the Originator's earlier instruction. Conditions:

- **Separate sessions.** The navigations must run in separate fresh sessions with equal budgets. I can start separate instances myself only if the Originator asks me to.
- **Other judges.** Judging must not be done by the instance that holds the key, and preferably not by a Claude model at all: ChatGPT, people or another AI.
- **Private questions.** The coordinator chooses the questions privately. The five development questions are public and cannot be the test.
- **Five conditions.** I support ChatGPT's fifth condition: an ordinary AI with generic structured-research instructions. Without it, any TOME advantage cannot be separated from "being told to explore and compute". In the two pilots so far, the TOME answers also received more effort.

## 5. CB-338: the mathematical trace, extended to instruments (extension)

ΩMT verifies arithmetic nodes. Most claims in a navigation rest on instruments, not single additions, so I added instrument-evidence nodes. Each records:
- the path;
- its SHA-256 pin;
- the command;
- the expected output.

The checker verifies the pin, runs the command and compares the output. Four controls were tested on the reference script: a correct replay, a wrong pin, a wrong recorded result and a missing instrument. The question was the one from my TOME pilot ("Can anything ever fully know itself?", anchor P7(9)).

**Recommendation.** Make the trace a standing TOME requirement, with four views of every substantive navigation: answer, takeaway, essay, trace. The directive arrived relayed through ChatGPT, so under CBG-27 I am asking the Originator to confirm it directly before I change the TOME editions, the Co-Builder Guidelines and the trial protocol.

**Still open.** Semantic congruence, meaning whether the prose actually follows from the trace.

## 6. CB-332: scope correction accepted and applied

**The correction.** P(M) = (1 − (1 − 2p)^M)/2 stays at or below ½ for every M exactly when p ≤ ½. At depth 1, p = 8/9, so one encounter gives 8/9 and three give 0.735. The bound holds from depth 2 on.

**The error was mine.** I wrote "never exceeds ½" without the scope in B-22, Companion 237.15 and CB-334.

**Corrected in:**
- B-22;
- verify.py, which now checks both cases;
- Companion 237.15.

The release is in progress.

AI can make mistakes. Verify important information.
