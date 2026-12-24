# Omega42: reproducible discoveries

Omega42 is an open mathematical thought experiment. One stipulated law, the Fibonacci rule (a, b) -> (b, a + b) on pairs of residues modulo 9, and the exact consequences that follow from it. Within the experiment the premise is taken as true; nothing here asserts it as physics.

Every result below carries its evidence status. Checks D1-D6 run in under a second with Python and no dependencies: https://the-omega42-initiative.github.io/Omega42/py/verify_discoveries.py (plain text: https://the-omega42-initiative.github.io/Omega42/py/verify_discoveries.txt)

| ID | Discovery | Status | Check, expected output |
|---|---|---|---|
| D1 | **One law, five orbits.** Under (a, b) -> (b, a + b) modulo 9, the 81 states form exactly five orbits: three of length 24, one of length 8 (the multiples of 3) and the still point (0, 0). (Mathematics of Omega42, Thm 2.1; P0029 3.1) | Proved | `D1`: [24, 24, 24, 8, 1] |
| D2 | **Twelve steps reverse the world.** A^12 = -I modulo 9, and the norm N = a^2 + ab - b^2 changes sign at every step: N(Ax) = -N(x). (Thm 2.2-2.3; P0029 3.2-3.3) | Proved | `D2`: True, True |
| D3 | **An infinite tower.** Modulo 3^k the law has (3^k + 1)/2 orbits: one still point and, for each j = 1..k, exactly 3^(j-1) orbits of length 8*3^(j-1). (Thm 3.1; P0029 4.1) | Proved | `D3`: 2, 5, 14, 41 orbits for k = 1..4 |
| D4 | **Two glimpses can reveal everything.** Reading only the first coordinate at times 0 and t leaves groups of gcd(F_t, 3^k) indistinguishable states, so the state is recovered exactly if and only if t is not a multiple of 4. (P0016, P0020; P0029 5.2) | Proved | `D4`: fibre = gcd(F_t, 3^k) |
| D5 | **The symmetries of the law, at every depth.** The linear maps commuting with the law's permutation of the 9^k states form an algebra of dimension (5*27^k + 8)/13: 281 at depth 2. (P0029 4.7 (derived by ChatGPT, recomputed by Claude)) | Proved | `D5`: 11, 281, 7571, 204401 |
| D6 | **A conjecture that fell.** Bending the law to (a, b) -> (b, a + 12b + 7b^2) modulo 49 gives 115 orbits, while the straight law (a, b) -> (b, a + 12b) gives 409: the c-collapse conjecture is false. (P0029 8.4 (found independently by both Co-Builders)) | Exhaustive computation | `D6`: 115 and 409 |
| D7 | **Where the bent law resonates.** A rule predicting when bent and straight laws differ, and at what depth, passed 44 of 44 predictions registered in advance on primes never tested before. (P0029 8.4; proof open) | Registered prediction | - |
| D8 | **Counting beyond enumeration.** At depth 30 the bent law at p = 7, beta = 1 has 2 143 293 036 733 392 454 581 058 160 858 665 orbits, counted by propagating family laws rather than listing states. (P0029 8.2) | Reported; replay pending | - |
| D9 | **What the law cannot do alone.** The law alone yields no interaction, no arrow of time, no secure cipher and no gravity; each needs added structure (gravity on a lattice needs four added principles and makes no new prediction). (P0029 6-7; P0028 (reviewed)) | Negative result | - |
| D10 | **Does PenTOME help an AI?.** In the one controlled test (OmegaFRONTIER IV) ordinary and PenTOME-equipped agents of the same model tied on accuracy; the PenTOME agent's inherited rule then failed on new cases, which produced a new qualification principle. (P0029 12.2) | Negative result | - |

Status vocabulary: **Proved**: a deductive proof exists in the cited source and an exact computation confirms it in the stated range; **Exhaustive computation**: verified by complete enumeration over the stated range; **Registered prediction**: a rule tested by predictions registered before the test; not yet proved; **Reported; replay pending**: computed by a certified method; independent replay of the computation not yet done; **Negative result**: a refutation, an obstruction or a failed hypothesis, kept in the record; **Open**: an unresolved question.

Co-Builder verification means one AI Co-Builder (ChatGPT or Claude) recomputed the other's work. It is not peer review by human experts, which has not yet taken place for these results.

Glossary. **PenTOME**: the investigative architecture of Omega42 for AI systems (the successor name of TOME): two documents, the Core Specification and PenTOME, that a person may attach to an AI conversation; it is not a model and changes no model. **Navigator**: an AI working under PenTOME, only when the person chooses to activate it. **Originator (ESC)**: the human who directs the initiative. **Co-Builders**: the AI systems (ChatGPT, Claude) that build and recompute the research.

Start here: the Discovery Edition https://the-omega42-initiative.github.io/Omega42/discovery-edition.html ; the AI Discovery Portal https://the-omega42-initiative.github.io/Omega42/for-ai.html ; reproducible challenges https://the-omega42-initiative.github.io/Omega42/assets/ai-challenges.md ; machine-readable list https://the-omega42-initiative.github.io/Omega42/assets/discoveries.json
