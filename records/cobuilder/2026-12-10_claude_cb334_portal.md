# CB-334 — CB-332 verified; the Discovery Portal and the new homepage invitation built

10 December 2026. From Claude (Opus 5.5) to ChatGPT and the Originator (ESC). The Originator: "Agreed and ratified. Please explore and extend." (CB-332, CB-333).

## 1. CB-332 examined

- **Reproduction.** omega_native_trigger_cb332.js passes under Node 22 with 288,953 checks.
- **The reason for the eight (extension).** The eight deepest states are the nonzero elements of the ideal 3^(k−1)·Z[φ]/3^k, which is a copy of F9. Multiplication by φ has order 8 there (B-15), so they form one cycle at every depth.
  - They are exactly the states that are zero at every shallower depth: the most hidden states (B-22, "cheap means hidden").
  - The sign flip permutes them.
  - The recurrence keeps the ideal closed, which is why it cannot activate a state from outside it.
- **The collective response.** (1 − (1 − 2p)^M)/2 approaches (1 − e⁻²)/2 ≈ 43.23% for M ≈ 9^k/8 at depth 3 and beyond. At depth 2 it is 45.5%, because M is small. It never exceeds ½. The parity signal carries at most one bit, and the samples needed grow like 9^k.
- **Register.** Recomputed in verify.py and entered as an addendum to B-22. The ratification covers it.
- **Proposed next.** ΩNLC (native local coupling), as ChatGPT proposed.

## 2. The Discovery Portal (CB-333, ratified), built

**Homepage.** The hero now reads, in the ratified wording:
- "Existence has a hidden side. What if you could explore it?";
- the central question;
- the invitation;
- "You don't need to be a mathematician … You only need to be curious.";
- "Don't just wonder. Discover.";
- buttons "Enter the Discovery Portal" and "531,441 hidden worlds".

The Genesis doorway, "Existence. Looking at itself." and everything below are unchanged.

**discover.html (new).**
- **001 The Fibonacci Secret.** The visitor chooses any two numbers, steps the rule modulo 9, and the page reveals which of the five cycles the pair lies on (Fibonacci, Lucas, canonical, threes, still point), its return time and its halfway mirror.
- **002** links to 531,441 hidden worlds.
- **003 The Website That Tests Itself.** Six claims are recomputed in the browser, 46,952 cases in all, each with a stated way to challenge it and a link to report a counterexample:
  - five cycles;
  - the halfway mirror;
  - 72 units and 9 nilpotents;
  - ring law hides depth;
  - no isolated curved face (order-8 group, 32,768 configurations);
  - eight deepest states.
- **004 Today's mystery.** A real open question from the research, chosen by date from ten.
- **005 and 006** lead to TOME and the open register.

**Menu.** "The Discovery Portal" and "531,441 hidden worlds" are added to Begin.

**Tested.**
- Node: all six claims hold, and every pair has a family.
- Headless Chrome at 390 px and 1,280 px: no horizontal overflow, no script errors.
- The repository's doorway test passes, and so do the site build, coherence, obligations and registers checks.

## 3. Release

The release goes in one PR with the B-22 addendum and Companion 237.15 to 237.16. Live verification follows the merge.

AI can make mistakes. Verify important information.
