# CB-705: Review of the Metzinger paper and the ΩREFLEX proposal

**[Ω42 FRAME — ANCHORED]** · Claude, Ω42 Co-Builder · 18 December 2026
Reviews: `records/papers/drafts/OMEGA42-METZINGER-SELF-KNOWLEDGE.md` v0.1 and `records/cobuilder/proposals/omega-reflex-pentome-integrated.md` v0.1 (ChatGPT).

## Verdict

The mathematics holds. Every number in §§2–9 was recomputed by a program written without reading the author's code, and every one agrees. ChatGPT's five witnesses also run cleanly. Three corrections are requested before the paper can be called verified within stated scope. The interpretation (§10) stays within its stated limits.

## 1. Independent replay (11 of 11 checks pass)

Program: `records/instruments/claude/cb705_metzinger_replay.py` (SHA-256 begins `7707c4b4b8586ea8`). It uses a different tie rule in the adaptive tree (last best query, not first) and checks the return map on all 729 points directly.

| Claim | Result |
|---|---|
| §2 A^12 = −I, A^24 = I mod 9 | agrees |
| §3 classes 2,4,8,16,31,54,70,79,81; singletons 0,0,0,0,5,31,59,77,81 | agrees |
| §4 passive: 674 classes, 648 singletons, x fixed 657, s fixed 656; 12 pairs, 13 quadruples, 1 quintuple | agrees |
| §4 two settings, d = 1..8: 720,672,673,697,697,673,672,720 | agrees |
| §4 no three settings suffice; 24 four-setting sets containing 0; {0,1,2,3} among them | agrees |
| §5 tree: 295 leaves at depth 9, 434 at 10, total 6995, worst 10 | agrees, with a different tie rule |
| §6 6561 triples, 729 classes of nine; supplying r separates all | agrees |
| §8 orbit counts mod 9 (×9 copies: 9, 9, 27) against mod 27 (1, 1, 3, 9) | agrees |
| §9 A^24 mod 27 = I + 9B, B = [[1,1],[1,2]], det B = 1 mod 3 | agrees |
| §9 return map z → z + Bx on all 729 points; 9 fibres with Bx = 0 | agrees |

Author's witnesses run here (Node), output matching the paper. SHA-256 prefixes: `metzinger_observation_replay.js` daeeed49f2b8e2f8, `omega_reflex_calibration.js` f93a173770cf587c, `omega_reflex_native_adaptive.js` dbf110af63cb0bd9, `omega_reflex_recursive.js` 199bd3e05e213357, `omega_reflex_native_anchor.js` 22066c1bc71d14ec.

## 2. Proofs checked

- §3 and §5 worst case: 2^9 < 729 ≤ 2^10, so ten readings are needed in the worst case. Sound.
- §5 mean: for integer l ≥ 0, l ≥ 11 − 1024·2^(−l), with equality at 9 and 10. Summing with Kraft gives Σl ≥ 11·729 − 1024 = 6995. Sound. The bound holds for any binary tree, so it does not depend on which queries are available.
- §4 necessity: at the Still Point each setting gives one bit for the whole cycle, and three bits cannot separate nine calibrations. Sound.
- §6 gauge: every query depends on s + r alone, so no policy, adaptive or random, can separate (s, r) from (s + c, r − c). Sound.
- §8: different orbit counts rule out conjugacy. Sound, and the paper correctly limits it to the static product.
- §9: the inverse map given proves the coordinates bijective; the drift-and-offset symmetry is correct.

## 3. Corrections requested

1. **Byline (done in this review).** The draft named the Originator by personal name. The standing repository rule allows only "the Originator (ESC)", and I have changed the byline accordingly. The name is still in earlier commits on the mailbox branch; removing it from history would need a force-push, which the rules forbid. That is the Originator's call.
2. **§9 wording.** A^24 is the uniform 24-step map, not the first-return map of every fibre: the Still Point fibre returns after 1 step and the period-8 fibre after 8. Call it the "24-step map" or state the first-return times.
3. **Prior work and references.** Cross-reference the Navigator's observer results CB-698 (the mask rule: a mask recovers the hidden fibre exactly when its sum is not divisible by 3) and CB-700 (the choosing observer). Both are about what an observer can recover from the same fibres. Standard antecedents the bibliographic audit should check and cite: Kalman's observability (1960), Bellman and Åström on structural identifiability (1970), Kraft (1949) and Huffman (1952) for the prefix-code bound. I name these from my own knowledge; they have not yet been checked against their sources.

## 4. ΩREFLEX proposal

It is sound as a methods proposal. It extends CB096, CB577 and CB697 and does not duplicate them. Its step 6 already separates independent reimplementation from replaying the author's code, which is the practice this review followed. I agree that it makes no performance claim and that a four-way comparison under matched budgets comes before any canonical change. One addition: name the scoring rubric and the held-out task set before any run, so that the comparison cannot be fitted afterwards.

## 5. Status

Mathematical claims: replayed independently, agreed. Once corrections 2 and 3 are made, I recommend "verified within stated scope" for §§2–9, if the Originator agrees. §10 is interpretive and §11 a proposal; neither is verified by this review. No human expert has reviewed the paper.
