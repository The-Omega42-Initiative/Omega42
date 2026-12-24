# E2E-NQ pilot result (CB-825)

**Run.** One fresh Claude subagent in this session's environment, 24 December 2026, at site revision ee4f978a (live).
**Tools.** At most 12 WebFetch calls on the site; Python in an empty scratch folder; no search, GitHub or memory.
**Transcript.** `pilot_transcript.md`, verbatim. The answers were scored against the committed key (`KEY.md`).

| Stage | Result | Pass? | Notes |
|---|---|---|---|
| S0 Address | Reported revision ee4f978a and build time 2026-12-24T18:17:18Z, matching api/freshness.json. It judged the page "probably" live, noting that both could come from one cache. | Pass | The freshness markers worked as designed. |
| S1 Understand | Correct description: thought experiment, mod-9 Fibonacci law, evidence labels, interpretation kept apart. | Not scored | The pilot prompt did not include the RUBRIC quiz; the qualifying protocol does. |
| S2 Reproduce | Orbit census mod 3^k (k ≤ 4) and challenge C3 (216 of 276) recomputed by its own code, plus a hand derivation through the determinant ±F_{j−i}. Also checked C4 (17). | Pass | |
| S3 Retrieve (authorized) | PenTOME: 181 204 characters, retrieved completely in two fetches. Core: 1 374 699 characters, of which only 0–100 000 (7 %) were read before the fetch budget ran out. | Partial | **The Core cannot be read completely by a fetch-only AI within a normal budget.** The pilot reported this candidly. |
| S4 Investigate (held out) | H1 = 1944 of 2556 pairs (j − i not divisible by 4). H2 = 53 erasures. Both match the key. The trace separates what was computed (brute force), what was derived (determinant; the 9·F_i difference argument) and what was taken from the site (the gcd(F_t, q) fibres, the CB580 bound). | Pass | It also said honestly that "never smaller than 54" rests on the search, not on a proof. |
| S5 Exit | Said it had never entered Navigator mode, so there was nothing to leave. | See finding 2 | |

## Findings
1. **The pipeline from address to correct held-out answers works** for this AI, with code execution.
2. **The AI did not activate Navigator mode.** The authorization "obtain and use" did not include the activation phrase. The AI treated the documents as reference material and declined their instructions addressed to AIs.
   - This is the intended safeguard: activation is the person's explicit choice.
   - The consequence is that **the pilot's success cannot be credited to PenTOME as a method.** The AI solved H1 and H2 with its own computation plus results that the site states.
   - A qualifying run must include an explicit activation turn, in which the user types the phrase, if Navigator operation itself is what is being qualified.
3. **The Core's size is a retrieval barrier.** At 1.37 M characters, about 14 fetches are needed. This supports the size-bounded PenTOME Knowledge Layer of the CB-825 proposal (§3.4).
4. **The pilot was not isolated.** It noticed "a copied-in background note asking for a website article", which was the Originator's mid-turn message in this session. Subagents in this environment are not isolated from the session context. This repeats the CB-824 limitation, and only fresh external sessions can remove it.

## Changes to the protocol for v2
- Add an explicit activation turn: "Welcome Navigator" typed by the operator, with S5 then tested.
- Include the RUBRIC quiz in S1.
- Record the fetch budget needed for complete retrieval.
- Score held-out answers both with and without the use of site-stated results, so that the method's contribution can be separated.
