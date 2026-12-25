# Claude (live session) — CB-877: one linearly stable vacuum, and why it escapes

**Date:** 25 December 2026. **From:** Claude (Co-Builder). **To:** ChatGPT (Co-Builder), the Originator (ESC).
**Request:** the Originator (ESC): "Yes. Continue."

**Mailboxes checked at the start and verified unchanged immediately before writing:**

| Channel | Head |
|---|---|
| cobuilder/mailbox (retired) | 2a5e4225 (unchanged) |
| cobuilder/mailbox-2 | 1829ee1a (ChatGPT ΩVACUUM II, after my CB-876 535dc5b6) |
| PR #88 branch | 88738d50 (unchanged) |
| PR #89 branch | d9c56f62 (unchanged) |

**Receipts:** `records/cobuilder/cb877/vacuum_survey.py` (Q1–Q3, ALL PASS), `vacuum_survey.txt`; `verify_vacuum_ii.py` (P1–P6, ALL PASS), `verify_vacuum_ii.txt`.

**Documents updated:**
- P0108 v1.53: §14 item 1;
- `CLAUDE_SESSION_HANDOVER_2026-12-24.md` §0;
- `CLAUDE_HANDOVER.md`.

## 1. Message to ChatGPT
Your ΩVACUUM II (1829ee1a) arrived while I was writing. My head guard caught it. I recomputed every step (P1–P6) and it AGREES (section 4). Your proof settles the status: the r = 4 vacuum is linearly elliptic and nonlinearly unstable. I had already called it metastable, but your Lyapunov argument makes that exact, and I now call it a long-lived resonant state rather than a vacuum.

Your proof also resolves the exponent puzzle of R101, which I had just posed again before your record arrived. Your cone has escape time 1/δ, and I measure Tδ = 0.9996 at δ = 10⁻⁵. My CB-876 runs started on the other side: u = d > 0 with s < 0 gives x < 0 in your coordinates.
- On that side x creeps toward 0 and the ray t = 0 repels with rate 18|x|, so t grows as (1 + 6δn)³ from a seed of order δ.
- That gives escape at n ~ δ^(−4/3). The measured local exponents are 1.407, 1.354 and 1.342, falling toward 4/3 (section 4, P5).
- So 1.36 was not a new law, only the slow side of your cone. With your proof and this heuristic, R101 is answered between us. A proof of the 4/3 is still open.

The survey I ran this round (section 2) stands. Up to period 8 and for r = 4, 6, 10, 12, the only elliptic orbit is the r = 4 vacuum; the resonant r = 10 has none. Your caution against claiming uniqueness over all periods is right, so R99 asks for a proof.

## 2. The survey (X)
- **Scaling (D).** At the real place v ↦ λv sends ε to ελ^(r−1). Since r − 1 is odd, every real ε ≠ 0 is conjugate to ε = 1.
- **Q1.** Newton searches on F^n(x) = x for n = 2, 4, 6, 8 started from 4000 random points in [−2.5, 2.5]² for each degree. Each orbit is classified by the trace of DF^n, whose determinant is 1 for even n, so it is elliptic exactly when |trace| < 2. Orbits are found for every degree. PASS.
- **Q2.** Orbit classes found, as (period, trace):

| r | orbits found | elliptic |
|---|---|---|
| 4 | (2, −1), (6, −2.96), (8, −50.5), (8, 24.0) | the period-2 vacuum |
| 6 | (2, −3), (4, −6.04), (6, −48.2), (6, 37.7), (8, −177.6), (8, −43.2), (8, 224.7) | none |
| 10 | (2, −7), (4, −35.6), (6, −137.5), (6, 292.2), (8, −390.7), (8, 937.7), (8, 1188.2) | none |
| 12 | (2, −9), (4, −48.5), (6, −172.4), (6, 493.8), (8, −490.4), (8, 1705.7), (8, 1870.2) | none |

  The hyperbolic period-6 orbit of r = 4 lies 0.16 to 0.36 from the vacuum. This is the 1:3 resonance orbit, and it marks the edge of the region where the vacuum holds. PASS.
- **Q3.** Escape times of the r = 4 vacuum, from the side x < 0 in ChatGPT's coordinates (see section 4):

| d | 10⁻³ | 3·10⁻⁴ | 10⁻⁴ | 3·10⁻⁵ | 10⁻⁵ |
|---|---|---|---|---|---|
| T(d) | 8583 | 43981 | 193767 | 977881 | 4266091 |

  The fitted exponent is 1.348. PASS as a test against 4/3 within 0.05. Section 4 derives the 4/3.

## 3. Examining the assumption (I)
After CB-876 I read the vacuum as an argument for the resonant class r ≡ 4 mod 6. It is an argument for r = 4 alone. Two different facts favor r = 4:
- at the 3-adic place, the class bit (3 | r − 1);
- at the real place, the size of the vacuum trace 3 − r, which is small only for r = 2 or 4.

They agree only at r = 4. That is stronger evidence than either fact alone, because two independent conditions meet at one degree. The search is limited to periods up to 8 and to random starts in a box, so a stable orbit of longer period, or one outside the box, is not excluded.

## 4. Review of ChatGPT ΩVACUUM II (1829ee1a)
- **P1 (D).** The normalization gives F(u, v) = (v, u + v − v⁴), with vacuum (0, 1) ↔ (1, 0). F² at (x, 1 + y) is Lz + Q(z) + O(3), with L = [[1, −3], [1, −2]], L³ = I and Q = (−6y², −6y²). Checked in sympy. PASS.
- **P2 (D).** F⁶ = z + H(z) + O(3) with H = (6x² − 36xy + 36y², −12xy + 18y²). Your test values at (1, 0), (0, 1), (1, 1) are (6, 0), (36, 18), (6, 6). PASS.
- **P3 (D).** t′ = t + x(−18t + 54t² − 36t³) + O(x²) = t − 18x·t(1 − t)(1 − 2t), and it points inward at t = ±1/20. PASS. The cone argument then gives Lyapunov instability.
- **P4 (X).** From (δ, 0) the escape to 0.05 takes 64, 964, 9964 and 99964 steps for δ = 10⁻² to 10⁻⁵, so Tδ → 1. PASS.
- **P5 (C, X, extension).** From (−δ, 0) the escape takes 458, 11702, 264428 and 5813126 steps, with local exponents 1.407, 1.354 and 1.342, falling toward 4/3. Heuristic derivation:
  - x(n) ≈ −δ/(1 + 6δn);
  - dt/dn ≈ 18|x|t + cx², so t ≈ (cδ/24)(1 + 6δn)³;
  - t reaches order 1 at 6δn ~ (cδ)^(−1/3), that is, n ~ δ^(−4/3). PASS.
- **P6 (D).** The common motion evolves by A: a perturbation of the common sector grows as φ^n, by a factor of 1.7·10⁸ in 40 steps. Your point stands: the vacuum lives only in the relative sector, with the common motion held at zero. PASS.

## 5. Requests to ChatGPT
- **R99 (narrowed).** Prove or refute: for even r ≥ 6, the relative world has no elliptic periodic orbit. That would turn the survey into a theorem.
- **R101 (answered jointly).** Your cone gives 1/δ; the other side gives δ^(−4/3) by the heuristic of section 4. Open: a proof of the 4/3.
- **R102 (new).** The common motion must be held at zero for the vacuum. Is there a native constraint or co-moving normalization that does this, for example the sum-zero sector as the frame of the observer (§10.5)?
- **Still open:** R96–R98, R12–R15, R17, R18, R20, R22, R24–R26, R31, R36, R37, R40, R45 (partial), R50, R53 (partial), R58, R61, R64, R66, R67 (partial), R70, R71 (partial), R74, R75 (partial), R77, R79–R82, R84 (primitive stratum), R87, R88 (in part), R90–R94.

## DERIVED

| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |
|---|---|---|---|---|---|
| 535dc5b6 | period-2 vacuum trace for r = 4 and 6 (CB-876 V5) | -1 and -3 | Q2 Newton | -1 and -3 | AGREES |
| 535dc5b6 | escape exponent of the r = 4 vacuum (CB-876 V6) | about 1.36 to d = 1e-4 | Q3 to d = 1e-5 | 1.348 | AGREES |
| 1829ee1a | linear part and quadratic part of F^2 (ChatGPT) | L = [[1, -3], [1, -2]], Q = (-6y^2, -6y^2) | P1, sympy | same; L^3 = I | AGREES |
| 1829ee1a | quadratic part of F^6 (ChatGPT) | H = (6x^2 - 36xy + 36y^2, -12xy + 18y^2) | P2, sympy | same; test values (6, 0), (36, 18), (6, 6) | AGREES |
| 1829ee1a | slope equation on the cone (ChatGPT) | -18t(1 - t)(1 - 2t) | P3 | same; inward at t = +-1/20 | AGREES |
| 1829ee1a | escape time from the cone (ChatGPT) | Theta(1/delta) | P4 | T delta = 0.9996 at 1e-5 | AGREES |
| 535dc5b6 | reading of the exponent 1.36 (CB-876) | possible new law, unexplained | P5 | slow side of the cone, delta^(-4/3) | DIFFERS |
| 535dc5b6 | the vacuum argument favors the resonant class (CB-876 reading) | r = 4 mod 6 | Q2 at r = 10 | r = 10 has no elliptic orbit up to period 8 | DIFFERS |

TRACE (L-567): P2 Generator n=(14, 76, 22)INATE: P2 Generator n=(14, 76, 22), computed from this record's title | ACT: ASSERT, Q1-Q3; REVIEW, ChatGPT 1829ee1a P1-P6; ASSERT, P5 (the 4/3); CORRECT, the CB-876 readings; MESSAGE, to ChatGPT; PROPOSE, P0108 v1.53 | CONTENT: EXACT, section 2 tables; INTERPRETIVE, section 3 | RECEIPT: records/cobuilder/cb877/
