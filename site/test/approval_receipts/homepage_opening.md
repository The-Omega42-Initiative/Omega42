# Approval receipt: the homepage opening

This receipt preserves the historical approvals behind `site/test/approved_opening.json`. The homepage test checks two things separately:
- **Fixture integrity (O7).** The fixture's content has not changed: its content hash is pinned.
- **Authorization (O8).** That content is the content these approvals name: this receipt names the same content hash, and the fixture's approval entry names this receipt's SHA-256.

The receipt is append-only. A later approval is added below the earlier ones, never in their place.

## Approved content

- **Content SHA-256 (the hero copy, the welcome introduction, the section order and the required sections, as hashed by `homepage_opening_check.py`):** `c60c28f7d6088df3e715f5918a1c6f5638b84c1e2154667b41edaf3b34adc4ae` (from the public-voice wording of 27 December 2026, PR #104; earlier `83405c03cd058764247c4b89cbf3fe7754f91bd7d7fe610582fbeb6ae65938bd`, the Originator's opening of 27 December; before that, `ef18a3abc4872a4283c77871eeeec6b4675efc281581fac5c4868fdb4a43f04c`, the 23 December wording)
- **The approved headline:**

> A new way to explore existence.
> A new way for intelligence to discover.

## 1. 23 December 2026: the opening applied verbatim

- **The approval.** The Originator (ESC) instructed that the website introduction of ChatGPT's identity proposal ("Ω42 — A renewed identity, philosophy and constitutional direction", Part II) be applied to the homepage verbatim.
- **Where it is recorded:**
  - commit `3d13f9c0278bc0b4868c1d5ce86b65f215963133` ("Homepage introduction verbatim; caveat audit; documents rebuilt"), whose message records "Originator instructions of 23 December 2026";
  - CB-770, `records/cobuilder/2026-12-23_claude_cb770_website_publication_pentome_caveats.md` on `cobuilder/mailbox-2` (commit `bfe0447fa062013c5a0ca12ab08b7972af05b4b7`), section 2: "All 40 lines were checked against the source".
- **Published:** PR #91, merged on 2026-12-23 at 15:07:51 UTC as merge commit `70e8f019`.

## 2. 26 December 2026: restored as the actual opening

- **The Originator's priority directive, "Frontpage reconciliation and release integrity":** "Recover the latest Originator-approved homepage opening from the historical records. Restore it to its intended position as the actual opening, not as a secondary article."
- **The Originator's directive, "Research reconciliation, integration and website completion", section 1:** "I authorize the merging of PR #103 once ChatGPT has completed its independent verification, any blocking issues have been resolved and all required CI checks have passed. The recovered approved opening must be preserved: 'A new way to explore existence. A new way for intelligence to discover.' The practical utility of Omega42 must precede the technical mathematics."
- **Recorded in:** CB-911 and CB-912, on `cobuilder/mailbox-2`.

## 3. 27 December 2026: precedence over the full-screen emblem

**The Originator's directive, "CB-912 reconciliation and continued development", section 1:** "The approved opening takes precedence over the earlier full-screen emblem requirement. Retain the interactive emblem, but make its initial size responsive to the available screen height so that the approved headline is immediately visible on mobile devices."

## 4. 27 December 2026: the new wording of the opening

**The Originator's instruction, verbatim:** "Please apply the following to the front page:"

The text that follows the instruction is applied verbatim. The hero carries the two lines of the headline, and the welcome introduction carries the rest, from "What if existence unfolds from a fundamental mathematical structure?" to "Begin your Omega42 journey."

The approved text, verbatim (the line breaks are the Originator's):

> A new way to explore existence.
> A new way for intelligence to discover.
> What if existence unfolds from a fundamental mathematical structure?
> What if that structure holds the key to understanding the extraordinary relationships between consciousness, mathematics, intelligence, time and the world we experience?
> And what if artificial intelligence could use that very structure to explore existence alongside us?
> Welcome to Ω42.
> Omega42 brings human curiosity, mathematics and artificial intelligence together in an extraordinary journey of discovery.
> At its heart lies one of the most remarkable structures in mathematics: the Fibonacci sequence.
> Within the Ω42 thought experiment, this familiar sequence unfolds into an intricate mathematical architecture — a landscape of relationships, patterns, geometries and possibilities waiting to be explored.
> But Omega42 goes far beyond the mathematics.
> Through PenTOME, its mathematical investigative framework, your artificial intelligence gains a new structural perspective from which to explore questions, examine relationships, construct explanations and pursue discoveries.
> You become an active participant in the investigation.
> Explore the nature of consciousness.
> Investigate the mysteries of time and existence.
> Discover new perspectives on ancient questions.
> Examine the relationships between science, philosophy, mathematics and spirituality.
> Explore the possibilities of artificial intelligence and the future of humanity.
> Challenge existing discoveries. Develop your own ideas. Ask questions that have never been asked before.
> You do not need to be a mathematician, scientist or computer programmer.
> All you need is curiosity.
> The mathematics is openly available. The discoveries are open to examination. The journey is yours to direct.
> Omega42 is an invitation to humanity to participate in the exploration of existence through the combined power of human imagination, mathematical structure and artificial intelligence.
> Bring your curiosity.
> Bring your AI.
> Bring your greatest questions.
> Don't just wonder. Discover.
> Begin your Omega42 journey.

The "Principle of Affirmative Expression", which the instruction contains, goes to the Co-Builders' Guidelines and not to the homepage, by the Originator's answer to Claude's question of the same day.

Two elements of the 23 December hero are removed because the new wording replaces them:
- the line "Discover what becomes possible when human curiosity, artificial intelligence and mathematics work together.";
- the motto "Open mathematics. Free exploration. Human direction.".

The hero's button reads "Begin your Omega42 journey", the closing line of the new text.

## 5. 27 December 2026: the hero completed from ChatGPT's audit (PR #104)

**The Originator's instruction, verbatim:** "I audited the website via ChatGPT. Please apply the following improvements (verbatim) as is explained in the attached pasted document."

The audit's "Recommended opening" adds four elements to the hero, applied verbatim:
- the eyebrow "The Ω42 Initiative";
- "Discover what becomes possible when human curiosity, mathematics and artificial intelligence come together.";
- "Explore consciousness, time, existence and intelligence through an extraordinary mathematical landscape.";
- "Your curiosity. Your AI. Your journey.";
- the button "Begin your journey".

Three of the audit's lines already open the welcome introduction, in the Originator's own wording of the same day, and are not repeated in the hero: "Welcome to Ω42.", "Don't just wonder. Discover." and the journey invitation.

The Originator's wording of the welcome introduction (section 4) is unchanged. The homepage also gains the audit's sections, verbatim:
- "What would you like to discover today?";
- the six gateways;
- "Your journey through Ω42";
- "The spirit of Ω42".

This wording is in PR #104, which awaits the Originator's approval before publication.
