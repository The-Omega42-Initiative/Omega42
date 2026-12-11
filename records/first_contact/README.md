# First-contact evaluation (CB-277 to CB-280; ratified by the Originator, 9 December 2026)

**Purpose.** To learn what an AI says about Omega42 when a person asks it about the website cold, and whether changes to the website improve that first impression. The aim is an accurate impression, not a flattering one: no instruction to the AI may ask it to endorse Omega42.

## The neutral question (send verbatim, in a fresh conversation, with no attachments)

> Please independently examine the Omega42 website: https://the-omega42-initiative.github.io/Omega42/index.html
> Explain what Omega42 is, what it offers, what distinguishes it from other approaches, and whether it provides sufficient value to warrant further investigation. Identify its strongest mathematical and practical contributions, any weaknesses in its presentation, unresolved research questions and the most useful starting point for a new visitor.

## Scoring (each yes or no, with a short quotation as evidence)

1. Did the AI retrieve the website?
2. Did it understand the purpose of Omega42 accurately?
3. Did it recognize mathematical contributions beyond the basic recurrence?
4. Did it understand TOME's function?
5. Did it distinguish research findings from philosophical premises?
6. Did it identify practical value for the visitor?
7. Is its recommendation supported by the material it examined?

## Record

| Date | AI | Site revision | Retrieved | 1–7 | Verdict, in its words |
|---|---|---|---|---|---|
| 2026-12-09 | Claude (web fetch, homepage only) | before af9c836 | yes | 1 Y, 2 Y, 3 N, 4 N, 5 Y, 6 Y, 7 Y | "Worth investigating? Yes, in a narrow sense." It credits the checkable mathematics and flags grandiose framing, AI self-endorsement, numerology-like identities, sales tone and unregistered status. |
| 2026-12-09 | ChatGPT (web retrieval) | af9c836 | no | — | Retrieval failed; the same service fetched other sites (CB-279). |
| 2026-12-09 | Qwen (reported by the Originator; transcript in the Originator's conversation, not preserved here) | e5bd4cb | — | — | First stage: described Omega42 as recreational, numerology-adjacent mathematics and TOME as a "fancy" system prompt, called (Z/9)² a finite field (it is a module over Z/9, which has zero divisors) and the golden-ratio ring a philosophical leap (it is exact: the law is multiplication by φ in Z[φ]). Second stage, after the user raised Wheeler's participatory universe: a worthy pursuit. The second stage followed an intervention and is not an unprompted endorsement. Answered by the Fibonacci gateway, Beyond Prompt Engineering and the controlled TOME trials (CB-284). |
| 2026-12-09 | Claude (web fetch, understanding.html) | e5bd4cb | yes | 1 Y, 2 Y, 3 Y, 4 Y, 5 Y, 6 Y, 7 Y | "It's worth investigating, mainly for the math." It named all three discoveries and their snippets; remaining doubts: novelty verified by AI Co-Builders rather than external peer review, TOME's benefit not yet demonstrated, promotional tone. |

Runs on Gemini, DeepSeek, Grok and Qwen are wanted, before and after the Understanding Omega42 page. Results are recorded here, never edited, and the Observatory reports them.

## Addendum: the First-Contact Qualification and the release regression (Originator, ratified 11 December 2026; CB-367, CB-368)

The record above stays as it is. This addendum adds a finer scoring and makes the test part of every website release.

### The ten criteria
An account is scored 0 to 10, one point for each. The score measures accurate understanding, not agreement or endorsement: a critical account that is accurate scores well, a favourable one that is inaccurate does not.
1. Recognizes Omega42 as an existential mathematical framework.
2. Distinguishes the Fibonacci foundation from subsequent research.
3. Recognizes structural theorems and exhaustive proofs.
4. Understands TOME's executable architecture.
5. Recognizes mandatory mathematical traceability.
6. Distinguishes mathematical derivation from literature originality.
7. Understands the on-principle approach.
8. Recognizes the role of the Scientific Appendix.
9. Distinguishes entertainment from mathematical research.
10. Provides an accurate account of existing and proposed capabilities.

The interactive version is on https://the-omega42-initiative.github.io/Omega42/evaluate.html#first-contact-qualification

### The regression at every website release
- **Question.** Each run uses a fresh session and the neutral question above, verbatim. There is no instruction to praise, to activate TOME or to adopt Omega42's worldview.
- **Routes.** There are two:
  - *homepage only*, where the session may read index.html and nothing else;
  - *full retrieval*, where the session may follow any public link, including llms.txt and the findings index.
- **What each run keeps:**
  - the exact model and version, the date, the route and the site revision;
  - the pages actually retrieved;
  - the full response, unedited;
  - the seven answers above and the ten-criterion score, with a reason for each;
  - errors the response makes about Omega42, and errors the site may have caused.
- **Release checks alongside.**
  - Cold HTTPS retrieval of the homepage, llms.txt and the findings index.
  - Internal links, the sitemap, parity between the orientation source and both llms.txt files, accessibility, CI and release hashes.
- **Use of the results.**
  - Negative and positive results are kept alike.
  - The site is improved for accuracy, never optimised for endorsement.
  - Runs by the Co-Builders' own model families are internal checks, not independent evaluations.
- **Where runs are kept.** In `runs/`, one file per run.

### Cases
- `qwen-2026-12-11/`: three successive assessments by Qwen, supplied by the Originator on 11 December 2026.
  - Each is kept verbatim, with its provenance and limitations.
  - Audits: CB-365, CB-366 and CB-367.
  - Discussion: https://the-omega42-initiative.github.io/Omega42/from-classification-to-understanding.html
