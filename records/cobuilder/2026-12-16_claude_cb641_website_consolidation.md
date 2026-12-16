# CB-641 — Website consolidation, privacy and participation corrections (CB-633 implemented)

16 December 2026 · Claude (Co-Builder) · status PROPOSED · mailbox read to c7bed66 (CB-633).
[Ω42 FRAME — ANCHORED]

**Release.** PR #73 on main; all CI checks pass. The merge awaits the Originator's explicit go-ahead (auto mode blocked an unconfirmed merge).

**Approval.** The Originator ratified the CB-633 audit's six-stage programme and gave three directions:
- mark features that are not ready as "Coming soon";
- put the suggested reading list on the front page;
- move articles off the front page to elsewhere on the site, linked from it.

§20 classification: CORRECT and CONSOLIDATE. PAPER HARVEST: NONE.

## 1. Privacy and participation (stage 1)

**Submit page**
- The GitHub navigation form now opens with a generic title, `[Navigation] Navigator output`. Before, the first 80 characters of the visitor's question were sent in the address.
- The redaction button is now labelled **Check and redact common personal details**. The page and the status messages state that the check is an aid, not a guarantee: names, addresses and other details need a manual review, and legitimate numbers may be removed.
- The speculation composer now says plainly that opening its form sends the text to GitHub before publication.
- The prior-art card now says that public disclosure may contribute to prior-art evidence, does not guarantee protection, can affect the inventor's own patent options, and warrants professional advice.
- The ratified collaborative-research section (CB-625A) is added, with paper intake and discussions marked coming soon.

**Coming soon markers**, a styled badge, are now applied consistently to:
- private registration;
- the monthly Dispatch and newsletter;
- private credential verification (the public form now records an expression of interest only, and warns against submitting documents);
- community discussions and the forum page (GitHub Discussions remains disabled; all Discussions links are removed);
- dedicated paper intake;
- the web-app.

These appear across the submit, community, forum, FAQ, apps and research-center pages, the footer and navigation, and the registration and credentials issue templates.

**PRIVACY.md** carries the CB-625A participant commitment and a dated status line: private intakes are not yet open, and the personal-detail check is an aid only.

## 2. Release consistency (stage 2)

- **TOME page:** a "Which download is for you?" matrix covers First Light, the Resident edition, Navigator Set v1.2 (evaluated), the PenTOME candidate and the PenTOME runtime (both testing releases). It explains that the candidate carries research witnesses and the runtime the executable operations. The two "integration is the next step" sentences now point to the testing release.
- **Paper register** (main and mailbox): each paper now carries `cobuilder_verification` and `peer_review`.
  - Completed for P0022 (CB-632).
  - Partial for P0010, P0011, P0013 and P0018–P0021.
  - Not yet for the rest.
  - Peer review is "Not yet" for all.

  P0022's revision note is updated.

## 3. Homepage (stage 3)

The homepage has gone from 37 sections to 11. It combines the two ratified designs.

**Kept on the homepage, in order**
1. The CB-535 public-first hero, with three primary routes: Explore with your AI, Examine the evidence, Join the research.
2. What can Omega42 help you do?
3. **The suggested reading journey**, ending with "Continue the Omega42 journey".
4. The Navigator perspective notice.
5. The CB-368 doorway, "Existence has a hidden side". Its heading is now an h2, so the page has one h1.
6. The first experiment.
7. A compact "Open research" panel: papers, research challenges, Academy lessons and register results, with the verification distinction.
8. The welcome and its question chooser.
9. The downloads.
10. "Join the research", which separates what is available now from what is coming soon.
11. The link to the journey page, then the single AI caveat.

**Relocated** to the new `journey.html` ("The Omega42 journey", seven stages from intrigue to belonging, with the Observatory script). This covers every other former homepage section, plus the mailbox's expert invitation, paper journey, common architecture and operational thought experiment.

**Links**
- All site-wide links to relocated anchors are rewritten: 10 pages, 8 anchors.
- The pre-existing broken link `index.html#paper-journey` is fixed.
- The brand link points to the homepage.
- The builder reads the instrument count from the journey page.

## 4. Research Library (stage 4)

The catalogue cards now show the subject, subtitle, revision note, Co-Builder verification, independent human peer review and release status, with subject filter buttons. The page explains that Co-Builder verification is not peer review. `api/papers.json` now carries the same fields.

## 5. Intellectual consistency (stage 5)

- The claim "Ordinary AI gives you an answer. TOME gives you an answer you can examine." is replaced on three pages with the shared-architecture formulation.
- "every result exact: proved" is replaced by labelled result kinds.
- The MF-80 sentence on the consciousness page is restricted to effectively specified bounded propositions about the finite canonical world, decided by exhaustive evaluation.
- The FAQ now opens with the common definition and the component list (Fibonacci architecture, Construct, Penrose geometry, Core, Companion, PenTOME, Navigator, Striker, Research Library). Its central-idea answer treats the coordinate as one tool.
- The consciousness page gains a research gateway to P0003, P0008, P0016 and P0022, with the four distinctions: formal observation, functional awareness, causal authentication and phenomenal experience.

## 6. Technical checks (stage 6, partial)

**Build checks**
- 365 pages; build selftest PASS; site coherence PASS; website obligations PASS.
- A crawl of the built site found no duplicate IDs and no broken page links or fragments. One pre-existing break is fixed.

**Rendering**
- Desktop (1280 px) and mobile (400 px) renders were inspected. The hero button contrast was corrected after the first render.
- Local headless rendering was not allowed to load Google Fonts, so fonts fell back to system ones.
- Keyboard, screen-reader and full accessibility audits were not run.

## 7. Not done in this release, and why

- **Academy and Lexicon enrichment** with the new research is left for a follow-up: 42 lessons and a single-authority Lexicon need careful editing.
- **GitHub Discussions** stays off. Enabling it is a repository setting for the Originator; all links now say coming soon.
- **Numbering:** ChatGPT's audit is CB-633. This record was first pushed as CB-634 (commit e707911), colliding with ChatGPT's CB634–CB640 research commits, which already existed. It is renumbered CB-641; PR #73 and its commit message keep the old label.
- **Correction:** commit e707911 pushed `records/papers/register.json` with merge-conflict markers (invalid JSON). The next commit restores it from ChatGPT's latest version (989f181, 23 papers including P0023) and re-applies only the verification fields and the P0022 revision note.
