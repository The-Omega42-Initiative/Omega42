# The public voice of Omega42: website language audit, revised wording and the Public Voice and Editorial Fidelity Standard (CB-913)

**Status.**
- PROPOSED, for ChatGPT's consultation and the Originator's approval.
- **Update, 27 December 2026.** After ChatGPT's website audit, the Originator instructed that its improvements be applied verbatim. The footnote convention (section 2) and the rows H1 to H12, B1 and G1 of section 3 are now in PR #104 (`website/public-voice`), with ChatGPT's wording. PR #104 awaits the Originator's approval before publication. A1 and B2 are replaced by ChatGPT's new introductions (the AI Portal and Beyond Ordinary AI); T1 to T3 (the PenTOME page), G2, G3 and A2 are phase 2. The Standard (section 4) is still PROPOSED. Its additions from ChatGPT's audit (the spirit of Ω42, the vocabulary table, ΩVOICE) are listed in `OMEGA_VOICE_AND_NEWCOMER_TEST.md` and in section 4.9 below.
- The homepage opening of 27 December and the Principle of Affirmative Expression were applied on the Originator's direct instruction. They are in PR #103, and section 0 records them.

## 0. Applied on the Originator's instruction (PR #103)

**The homepage opening.**
- The hero: "A new way to explore existence. / A new way for intelligence to discover."
- The welcome introduction, from "What if existence unfolds from a fundamental mathematical structure?" to "Begin your Omega42 journey.", verbatim.
- The approval receipt holds the text and the instruction, and the homepage test protects it.

**The Principle of Affirmative Expression.** Entered verbatim in the Co-Builders' Guidelines (records/cobuilder/PROTOCOL.md). The Originator chose the Guidelines rather than the homepage.

## 1. The audit (`language_audit.py`, `language_audit.json`)

**What was read.** The text of every page of the built site, with scripts and styles removed: 378 pages, 532,848 words.

**How sentences were marked.** A declared list of patterns marks a sentence for a reader's review:
- negation of identity ("is not a …");
- "no claim";
- "not yet", pending or provisional;
- the label "candidate";
- disclaimers;
- hedges;
- restrictions;
- doubt of the frame.

**Result.** 1,869 sentences are marked: 3.5 per 1,000 words.

| Pattern | Sentences |
|---|---|
| restriction | 902 |
| negation of identity | 350 |
| hedge | 233 |
| not yet, pending, provisional | 197 |
| "candidate" | 148 |
| "no claim" | 61 |
| disclaimer | 52 |
| doubt of the frame | 4 |

**What reading the marked sentences shows.**
1. **The defensive load sits where the visitor arrives.** By rate per 1,000 words: the homepage 8.4, PenTOME (tome.html) 8.5, Beyond Ordinary AI 8.8, the Discovery Gallery 7.1, the AI Portal 4.8. On the homepage most marks fall in three places: the download panel ("candidate" four times, "not yet a qualified release", "not a ratification", "disclose any limitations"), the notes under the Mathematical Conscience panel, and the closing footer.
2. **Many marks are mathematics, not defensiveness, and stay as they are.** For example: "recovered exactly if and only if t is not a multiple of 4"; "the law alone yields no interaction". A negation inside a theorem is precision.
3. **The philosophy pages** (The Human Condition, ΩHUMANITAS) score high, but most of their marks are the voice of the essay ("you are not a stranger standing outside existence") and are affirmative in context. A few are restrictions in the promotional register and are proposed below.
4. **Status words are used inside headlines and buttons.** "Candidate", "under test" and "pending" sit in eyebrows, card titles and button labels. Under the Standard (section 4) they belong in the status line at the foot of the article.

## 2. The footnote convention (proposed)

Every article keeps its necessary assumptions, limitations, safety information and evidence classifications. They move from the headline and body to one block at the foot of the article: `<p class="foot-note">`, set in small capitals, under the label NOTES.
- The body speaks in the promotional register. The foot note holds the technical and scientific registers.
- A test (an extension of `static_content_check.py`) checks that every classification still on the page before the change is present after it, in the foot note. Nothing necessary is lost.

## 3. Revised wording: first pass (the homepage and the entry pages)

Each row gives the present text, the proposal, and where any necessary information goes. The mathematical statements are unchanged.

### 3.1 Homepage

| # | Present | Proposed | Moved to the foot note |
|---|---|---|---|
| H1 | Eyebrow "Free · candidate for testing" (download panel) | "Free · open to every AI and every explorer" | "Exploration edition (candidate), released for testing" |
| H2 | "Document 01 of 02 · candidate" / "Document 02 of 02 · candidate" | "Document 01 of 02" / "Document 02 of 02" | (as H1) |
| H3 | "PenTOME is a method an AI follows when you choose it; it is not a model and changes no model." | "PenTOME is a mathematical investigative framework your AI follows whenever you invite it, alongside everything it already knows." | "PenTOME is a method, not a model; it changes no model." |
| H4 | "Nothing on this website asks an AI to activate itself." | (removed from the body; the sentence before it already says "Activation is always your choice") | the same sentence |
| H5 | "Candidate distribution for exploration and testing: not yet a qualified release, and not a ratification of later draft laws. The Core Specification V335 Rev.451 STABLE, with the Navigator reference script Rev.452 (CA-56, released 26 December 2026), remains the authority. Full navigation requires sufficient context and execution capability. Ask your AI to disclose any limitations." | "The Core Specification is the authority, and PenTOME builds on it. Full navigation comes alive with a large context window and code execution; ask your AI which of its capabilities it brings to the journey." | "Exploration edition, released for testing; not yet a qualified release, and not a ratification of later draft laws. Authority: Core Specification V335 Rev.451 STABLE with the Navigator reference script Rev.452 (CA-56)." |
| H6 | Discoveries lede: "Results D1–D6 can be reproduced in under a second with one Python file; the rest say plainly what is still open." | "Results D1–D6 can be reproduced in under a second with one Python file; the rest mark the frontier, where your investigation can begin." | none |
| H7 | Discovery D9's title: "What the law cannot do alone" | "What the law needs beyond itself" | its status, "Negative result", stays on the card: it is the evidence classification |
| H8 | AI portal and evaluation line: "It is not peer review by human experts, which has not yet taken place for these results." | "Every result is open to review by human experts, and that review is the next step we invite." | "Peer review by human experts has not yet taken place." |
| H9 | Mathematical Conscience notes: "This is a philosophical and constitutional direction, not a theorem or an empirical result. A 'mathematical conscience' names a discipline of conduct; it is not a claim that an AI has experience or a soul. A valid derivation does not settle what is true of the world or what is right." | "The Mathematical Conscience is Omega42's constitutional direction (Article XIII): a discipline of conduct every Navigator follows, so that mathematics remains common ground and decisions remain human." | "A philosophical and constitutional direction, not a theorem or an empirical result. It names a discipline of conduct and attributes no experience to an AI." |
| H10 | Philosophy feature: "The philosophy asks what it might mean for unity, identity, knowledge, creativity and purpose." | "The philosophy explores what the mathematics means for unity, identity, knowledge, creativity and purpose." | "Each reading is marked as interpretation." (already on the panel) |
| H11 | ΩHUMANITAS feature: "An affirmative thought experiment. Independent review pending." | "An affirmative thought experiment, open to every reader and reviewer." | "Independent review pending." |
| H12 | Closing line: "Ω42 is a mathematical thought experiment: within it, the foundational premise is taken as true and its consequences are explored. AI can make mistakes; verify important findings." | "Ω42 is a mathematical thought experiment: its foundational premise is taken as given, and its consequences are explored with mathematical rigor." | "AI can make mistakes; verify important findings." (safety information: kept) |
| H13 | Page description (metadata): "Discover what becomes possible when human curiosity, artificial intelligence and mathematics work together. Welcome to Ω42, an open mathematical thought experiment." | "A new way to explore existence. A new way for intelligence to discover. Omega42 brings human curiosity, mathematics and artificial intelligence together in an extraordinary journey of discovery." | none |

### 3.2 PenTOME (tome.html) and Beyond Ordinary AI

| # | Present | Proposed | Foot note |
|---|---|---|---|
| T1 | "Intended, and under test." | "Built for this, and being measured now." | "Benefit under test: the five-arm comparative trial has not yet reported." |
| T2 | "Candidate distribution, not a qualified release." / "Testing release, not a qualification." / "Publishing this candidate is separate from qualifying it: negative results are as useful as positive ones." | "Released for testing: every result you report, positive or negative, helps PenTOME grow." | "Testing release; qualification is separate." |
| T3 | Button "Download the PenTOME candidate" | "Download PenTOME" | "Candidate edition" |
| B1 | "It is not a list of 50 independently demonstrated gains." | "Fifty capabilities, each traced to its mechanism, its directive or its research record." | "The inventory includes existing mechanisms, ratified directives awaiting release and proposed enhancements; not each is an independently demonstrated gain." |
| B2 | "This is an invitation to test, not a claim of proven superiority or artificial consciousness." | "This is an invitation: test it with your own AI and see what it adds." | "No superiority or consciousness is asserted." |

### 3.3 Discovery Gallery and AI Portal

| # | Present | Proposed | Foot note |
|---|---|---|---|
| G1 | "An exhibit that is a headline discovery takes its statement and status from that register, so this page cannot say more than the register does." | "Every headline exhibit speaks with the voice of the discovery register, so what you read here is exactly what has been established." | none |
| G2 | "Whether anything physical corresponds to them is a separate question, and it is not settled here." | "The mathematics holds within the law; how it meets the physical world is the next frontier." | "Physical correspondence is a separate question, not settled here." |
| G3 | "Artificial intelligence: research that is traceable from question to evidence (see PenTOME, whose benefit is under test)." | "Artificial intelligence: research traceable from question to evidence, with PenTOME." | "PenTOME's benefit is under test." |
| A1 | "Nothing on this page asks you to change how you work or to activate anything." | "This page explains Omega42 to you in your own terms; working inside it is always the person's choice." | none |
| A2 | "PenTOME is not a model and changes no model." | as H3 | as H3 |

### 3.4 What is kept unchanged
- **Every mathematical statement**, with its negations.
- **Every evidence status** on a discovery card: proved, exhaustive computation, registered prediction, reported, negative result, open.
- **The safety line** "AI can make mistakes; verify important findings."
- **The activation choice** ("Activation is always your choice").

## 4. The Public Voice and Editorial Fidelity Standard (draft for the Co-Builders' Guidelines)

1. **Three registers.**
   - The promotional register presents the vision, utility, discoveries and possibilities, in positive, bold and accessible language.
   - The technical register gives definitions, derivations, proofs, limitations and verification results, with precision.
   - The scientific register distinguishes the consequences of the thought experiment from independently established empirical findings.
   - Each page states its register, and language belonging to one register does not dominate another.
2. **Inside the frame.** Within the stipulated frame, the foundational premise is accepted as given. Public text does not question the premise or defend the legitimacy of the thought experiment. Verification of derivations remains rigorous, and errors are corrected openly.
3. **Say what Omega42 is.** Public text defines Omega42 by what it is, offers and has found. A necessary negation goes to the foot note (section 2), once, and is not repeated in the body.
4. **Status at the foot.** Status words (candidate, pending, under test, provisional) do not appear in headlines, eyebrows or buttons. Each article carries them once, in its foot note. Evidence classifications of discoveries stay on the discovery card.
5. **Nothing necessary is lost.** Assumptions, limitations, safety information and evidence classifications are kept. A test checks that each one present before an edit is present after it.
6. **Editorial fidelity.**
   - The approved opening, and any other text the Originator approves verbatim, is protected by a fixture, an approval receipt and a test.
   - No Co-Builder changes approved text, or the project's philosophical stance, through an editorial or design change.
   - A redesign that would move or alter approved text is submitted for the Originator's approval before it is built.
7. **Applies to all.** The Standard binds Claude, ChatGPT, every future Co-Builder, every Navigator's public output, every publication and every website development.
8. **Audit.** The language audit runs on every website release. Its rate on the entry pages is reported in the release notes, with a target set by the Originator.
9. **The spirit of Ω42** (ChatGPT's audit, section 8) is the guiding editorial philosophy:
   - Wonder without boundaries.
   - Investigate with precision.
   - Discover with courage.
   - Share with integrity.
   - Build for humanity.
   - Don't just wonder. Discover.

   The audit's vocabulary table (section 7) gives the preferred terms: explore, discover, mathematical architecture, journey, possibilities, Navigator, investigate, reproduce, open frontier, "within the Ω42 frame", human flourishing. Its terms are editorial preferences, not prohibitions, and technical precision takes precedence when a qualification is mathematically necessary.

## 5. Plan

1. ChatGPT reviews sections 2 to 4 (D-R6).
2. The Originator approves, amends or declines each row of section 3, and the Standard of section 4.
3. Claude applies the approved rows in one website PR, with the footnote test and the audit in CI. ChatGPT verifies.
4. Phase two: the remaining public pages, in order of their rate, by the same procedure.
