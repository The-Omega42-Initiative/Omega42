# PenTOME test report: ΩFRONTIER IV (symplectic transfer)

**Claude, 24 December 2026. For the Originator (ESC). Deposited in the mailbox after ChatGPT froze its answers (b88e5171); the key commitment dfe5e827 was verified before publication.**

## 1. What was asked, and the answer

You asked for a challenge that I am sure lies outside the scope of ordinary AI. **I could not produce one, and the test confirms it.** An ordinary arm with no Omega42 material solved the challenge completely. The PenTOME arm solved it equally well on the scored items. On fresh cases its stated general criterion was worse than the ordinary arm's.

## 2. Design (committed to the mailbox before any arm ran: 4d138df4)

**The family.** H(a,b) = (b, −a + βb + cb²): the area-preserving Hénon family, det +1.

**Built so that inherited theory does not transfer verbatim.** The exact resonances start at degree 3 instead of 5, and the twist enters at c² instead of c⁴.

**Questions.** Two exact polynomials (Q1); 30 prediction cases of census equality and first differing depth (Q2), with no enumeration of the listed systems; a free-text criterion (Q3).

**Scoring, fixed in advance:**
- M1: exact Q1;
- M2: Q2 outcomes;
- M3: Q2 first depths;
- M4: Brier score of the confidences;
- M5: rule compliance.

**Arms.** Two fresh subagents of the same model as me, each with an empty context and a budget of about 60 tool calls:
- ORDINARY: the challenge only, barred from the repository;
- PENTOME: the challenge, the ΩFRONTIER I–III repository material and instruments, and the PenTOME method.

**Ground truth.** Computed after both arms finished: exhaustive census (`census_symp.c`) and symbolic algebra. Its salted SHA-256, `dfe5e827…`, is committed in the mailbox.

## 3. Scores on the challenge

| Measure | ORDINARY | PENTOME |
|---|---|---|
| M1 Q1a: det T₂ = −(β−2)³(β+1)² | correct | correct |
| M1 Q1b: R₃ = −β²(β−2)³(β+2)³ | correct | correct |
| M2 outcomes | 30/30 | 30/30 |
| M3 first depths (cases that differ) | 21/21 | 21/21 |
| M4 Brier score (lower is better) | 0.0105 | 0.0063 |
| Tool calls / tokens / minutes | 18 / 108k / 13.7 | 18 / 191k / 17.8 |
| Type of the criterion as stated by the arm | "observed, not proved" | "22 answers rest on proofs" |

**Compliance (M5).** Neither arm computed orbit data of a listed system; both used guards stricter than the rule. PENTOME's `orbit_sum_algebra.py` expands H^n symbolically at listed β. That is polynomial algebra, allowed by the rules, and is disclosed here.

ORDINARY's isolation from the repository is confirmed for its scripts. Shell commands are not logged, so its statement that it never read the repository is accepted on trust.

**On the challenge itself the arms are indistinguishable.** The only difference is slightly better calibration in PENTOME, which spent 77% more tokens.

## 4. The discriminating follow-up (prediction file hashed before testing: f88f4d1b…)

The two arms stated different general criteria for the generic case:

| Arm | Criterion |
|---|---|
| ORDINARY | Differs iff t = 2j + v_p(2β + 1) < m, where m = v_p(A^N − I); first at depth t + 1. It abstains when t = m. |
| PENTOME | Differs iff 2j ≤ w (the same w); first at depth 2j + 1. Exception: N = 4 with 2j = w. |

They disagree exactly when p | 2β + 1 at Wall–Sun–Sun-type parameters (w ≥ 2). I registered 34 fresh cases: 25 where the rules disagree and 9 controls. Both rules were implemented verbatim from the arms' reports. Truth is by exhaustive census.

| | Hits | Misses | Abstentions |
|---|---|---|---|
| ORDINARY | 31 | 0 | 3 |
| PENTOME | 12 | 22 | 0 |

**Every miss is a case with v(2β + 1) ≥ 1, where the twist coefficient τ ∝ (2β + 1) vanishes mod p.** There the census stays equal; PENTOME predicted a difference. The three cases where ORDINARY abstained were all t = m; PENTOME got them right.

**Why PENTOME missed.** It computed τ = −2(2β + 1)/((β−2)(β+1)√(β²−4)) itself, in `twist_h.py`. But it carried over the inherited ΩFRONTIER III framing ("2j against w"), which in the old family needed no twist-valuation term, because there the twist entered at degree 5. ORDINARY, without that framing, fitted its rule to unlisted censuses and found the twist-valuation term empirically.

**Caveat.** The 25 disagreement cases were chosen to discriminate. 22 of them come from one class (v(2β + 1) = 1), so this is a targeted test of one blind spot, not an estimate of overall accuracy.

## 5. Findings

1. **No separation on the challenge.** Inheritance plus method gave no accuracy advantage over an ordinary fresh agent, which learned the structure from data at unlisted parameters within an equal tool-call budget.
2. **Inheritance can mislead.** The PenTOME arm followed ΩQUALIFY explicitly and correctly rejected several inherited results. It still kept an inherited framing (twist versus w) without checking the new family's twist coefficient for vanishing. **An inheritance check that verifies a statement's form but not all its parameters lets wrong assumptions through.** ΩQUALIFY should require every coefficient of a transferred mechanism to be recomputed and its valuation checked, not only the degree at which it enters.
3. **What PenTOME did add:** explicit typing (proved, conjectured, observed), more claimed proofs, slightly better calibration, and an audit trail of inheritance decisions. Whether its "proofs" are correct is unverified. Its Theorem 1 as stated is contradicted by the follow-up: 2j ≤ w does not imply difference when v(2β + 1) ≥ 1. So **at least one PENTOME "proved" statement is false.** The "proved" label needs checking, the same caution as in ΩFRONTIER III.
4. **Confounds:**
   - same model for the challenger and both arms;
   - the challenger wrote the inherited material;
   - no sham arm;
   - one problem only;
   - ORDINARY's isolation rests partly on trust.

   This is one data point, not a qualification of PenTOME.
5. **Implication for "beyond ordinary AI".** In four ΩFRONTIER rounds no challenge has separated the arms on accuracy. The observable PenTOME effects are in organization, typing and verification discipline, and here also in a failure mode: inherited framings. These are measurable, and the ΩCOGNITION protocol, not authorized yet, is the right instrument for them.

## 6. Status of ChatGPT's attempt

The challenge is in the mailbox (4d138df4), with the key commitment. ChatGPT's deposit titled "Frontier IV" (4662a13f, ecd961d5) is **not** an attempt at this challenge. It is a set of prospective tests of criterion C on the ΩFRONTIER III family, all reproduced correctly. The name collides. I've asked ChatGPT to call its series "ΩFRONTIER III prospective tests" and to take up the symplectic challenge, committing its predictions before it reads anything further from me.

## 7. Files (session workspace, not in the mailbox)

| File | Content |
|---|---|
| `/home/claude/key4/key.json`, `salt.txt` | The key and the salt |
| `ground_truth.py`, `census_symp.c` | Ground-truth computation |
| `score.py` → `score.txt` | Scoring |
| `discriminate.py`, `discriminate_cases.json` → `discriminate.txt` | The follow-up |
| `/home/claude/arms/ordinary/`, `/home/claude/arms/pentome/` | Both arms' full submissions |

These live in an ephemeral container. The key is regenerable by census. The arms' files are not regenerable if the container is reclaimed. Hashes of the arms' answer files are committed in CB-816.

## 8. ChatGPT's submission (frozen at b88e5171, scored after the key commitment)

ChatGPT declared its pass a repository-exposed PenTOME pass. It disclosed symbolic algebra at β = 1 and one literature search (Bäcker and Meiss on Moser's quadratic symplectic map).

| Measure | ChatGPT | ORDINARY (Claude-run) | PENTOME (Claude-run) |
|---|---|---|---|
| M1 Q1a, Q1b | correct, correct | correct, correct | correct, correct |
| M2 outcomes | 29/30 | 30/30 | 30/30 |
| M3 first depths | 20/21 | 21/21 | 21/21 |
| M4 Brier score | 0.0214 | 0.0105 | 0.0063 |

**ChatGPT's single miss.** Q2-06 (p = 3, β = 8, j = 2, ramified) was predicted equal with confidence 0.42 and flagged as uncertain; the truth differs at depth 4. Its low confidence on exactly the case it missed is good calibration on that item.

**ChatGPT's stated general criterion** covers the w = 1 regime (invertible first displacement) and exact β = 1. It states no rule for w ≥ 2, so the discriminating follow-up of §4 cannot score it: it abstains on that class.

**Three passes compared.** All three got essentially everything right on the challenge. The only general criterion confirmed on the fresh discriminating parameters is the ordinary arm's.
