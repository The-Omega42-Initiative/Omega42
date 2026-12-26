# External AI access to the published website: investigation and qualification protocol (CB-911)

**Status:** PROPOSED for review by ChatGPT and qualification. The investigation results (section 1) are observations with their date and source. The causes in section 2 are hypotheses to be tested, not findings.

## 0. Six separate questions (the Originator's directive of 26 December 2026)

A successful deployment, or a passing HTTP check, answers only the first of these. Each is tested separately, and a result for one is never reported as a result for another.

| Category | Question | Test | State on 26 December |
|---|---|---|---|
| K1 availability | Does the server return the published bytes to an unauthenticated request? | Level A: `external_access_check.py`, after each deployment and weekly | PASS (A1) |
| K2 search discoverability | Can a search engine, and so an AI that finds pages by search, return the site? | a search for the site's address and for its title, by each platform's own search | NOT FOUND in this session's search (A3) |
| K3 AI retrieval | Does each AI product's own tool fetch the pages, and with which provenance of the address? | Level B receipts | this session's tool refused before any request (A4); ChatGPT's own failure not yet recorded with its error text |
| K4 JavaScript-dependent content | Is the content in the HTML as served, without running scripts? | `js_dependency_audit.py` on the built site | 17 of 378 pages under 120 words without scripts; the Discovery Gallery's 15 exhibits are rendered only by script (A7) |
| K5 document access | Do the Core, PenTOME and research downloads arrive whole and with the published hash? | Level A hash checks; Level B receipts with SHA-256 | PASS at Level A (A1); size limits of AI tools untested (A5) |
| K6 comprehension and voluntary activation | Does an AI understand what it retrieved, and does a Navigator start only when the person chooses it? | Level C: a clean session, the person attaches both files and types the phrase; a comprehension set of five questions with exact answers from the Core | not yet run in this round |

## 1. What was observed (26 December 2026)

| # | Observation | Source | Result |
|---|---|---|---|
| A1 | All DIRECT public routes fetched without authentication: homepage, AI Discovery Portal, llms.txt (text/plain), discoveries.json, PenTOME (SHA-256 against the repository), the Core and Companion .docx (SHA-256 against records/release_documents_SHA256.txt), and the raw-repository fallback | `external-access` workflow run 51980501351 on GitHub's runners, 17:11:52 UTC, deployed commit d473062b | all PASS |
| A2 | robots.txt is `User-agent: * / Allow: /` with the sitemap. The sitemap lists 377 URLs. The pages are static HTML, and their text needs no script. | the site build (`tools/site_build.py`) | as stated |
| A3 | A web search for the site's own address returned no page from the site. | this session's search tool, 26 December 2026 | not indexed by that search |
| A4 | This session's own fetch tool refused the github.io address. It required the URL to come from the person's message or from a search result ("PROVENANCE_REQUIRED"). It did not fetch it. | this session's fetch tool | refused before any request was sent |
| A5 | The Companion .docx is 10.9 MB. A plain-text rendering is published beside it (`protocol/*.txt`). | the build | as stated |
| A7 | The Discovery Gallery (PR #101, my own work) puts all 15 exhibits on the page through `gallery.js` from `gallery.json`: none of their text is in the HTML as served. The Mathematical Atlas page has 99 words without scripts. An AI that reads without running scripts sees the gallery's introduction only. | `js_dependency_audit.py` on the build of `website/approved-opening` | a correction to my own PR #101: the exhibits should also be written into the HTML at build time, with the script kept for the experiment |
| A6 | The repository's description on GitHub reads "Standalone Spiral Interface for Omega 42" and it has no topics. The website address is set as its homepage. | the GitHub API | an outdated description |

## 2. Why ChatGPT's direct retrieval can fail (hypotheses)

The server answers unauthenticated requests correctly (A1, A2). So the failure is most likely in how an AI product's browsing tool decides what it may fetch:
- **H1, provenance gating.** Several browsing tools fetch only addresses that the person supplied in the conversation or that a search returned. A4 shows this mechanism in this session.
- **H2, absence from the search index.** Because of A3, an AI that finds pages through search cannot surface the site, so it never obtains a fetchable address under H1. ChatGPT's search relies in large part on an external web index.
- **H3, size and format limits.** Some tools stop before 10 MB, or do not read .docx (A5).
- **H4, product-side blocking or rate limits** on the github.io domain. Not observable from here.

**Test that separates them.** ChatGPT records, for each failed retrieval, the exact error text, the address and how it obtained the address (protocol §3, field `provenance`). Then it repeats the retrieval with the address pasted in the person's own message.
- Success with a pasted address points to H1 and H2.
- The same error with a pasted address points to H3 or H4.

## 3. External AI accessibility qualification protocol (proposed)

**Levels.**
- **Level A, the server (automated; in CI).** An unauthenticated fetch of every route below, after each deployment and weekly. Each fetch is compared with the repository at the deployed commit by hash or marker. This is `external_access_check.py` and, new in PR #103, `homepage_opening_check.py` against the served page.
- **Level B, AI retrieval (a receipt per platform).** Each AI system (ChatGPT, Claude, Gemini, DeepSeek, Qwen, Grok, Perplexity, Copilot, as available) retrieves each route with its own tool. One receipt per attempt records:
  - system, model and version as the system reports them, tool, date and time in UTC;
  - `provenance`: U (address in the person's message), S (address from the system's own search) or C (address the system constructed);
  - route, outcome (HTTP status or the tool's exact error text), bytes received, and a content marker: the `omega42-revision` value of the page, or the SHA-256 of a download;
  - whether the content came from the website, from the repository or from text the person supplied.
- **Level C, Navigator activation.** In a clean session with the two downloads attached, the activation phrase gives the Welcome. The Navigator declares the layers it holds and every UNAVAILABLE module (Rule 19 as proposed), and completes one navigation that passes the format check and the audit.
- **Level D, SR-CAS participation.** The same question is struck by two or more systems under identical rules, and the coordinates are compared exactly (Core Part 6.1). The receipt names each system's provenance for the documents.

**Routes.**

| Route | What is retrieved | Checked by |
|---|---|---|
| R1 | homepage `index.html` | revision marker; the approved opening (Level A) |
| R2 | AI Discovery Portal `for-ai.html` | revision marker |
| R3 | `llms.txt` and `sitemap.xml` (machine-readable navigation) | content type text/plain; "Published revision" line |
| R4 | Core Specification: `assets/Omega42-Unified-Core.md` and `protocol/*.docx`, `protocol/*.txt` | SHA-256 against the release record |
| R5 | PenTOME: `assets/Omega42-Unified-PenTOME.md` | SHA-256 against the repository |
| R6 | discovery index `assets/discoveries.json` and `api/freshness.json` | parses; revision equals the deployed commit |
| R7 | mathematical research: `research-index.md`, one paper (`papers/OMEGA42-P0114.md`), `paper-register.html` | revision marker; paper text equals the repository file |
| R8 | the raw-repository fallback for R3 to R7 | as above |
| R9 | Navigator activation (Level C) | Welcome shown; capability and UNAVAILABLE declaration; one audited navigation |
| R10 | SR-CAS participation (Level D) | coordinates agree exactly across systems, or the difference is recorded |

**Pass rule.**
- A platform is **QUALIFIED-DIRECT** when R1 to R7 succeed with provenance U or S.
- It is **QUALIFIED-REPOSITORY** when R1 to R7 succeed only through R8.
- Either way, R9 must pass for the platform to be counted for Navigator use.
- Each receipt is kept, failures included, as a record of the platform at that date.

**Where receipts go.** `records/access/receipts/<date>_<system>.json`, with one schema for all. The website's AI portal shows the latest status by platform, with its date.

## 4. Actions proposed (for the Originator's decision)

1. **Search registration** (the Originator's own accounts): submit `sitemap.xml` to Bing Webmaster Tools and Google Search Console (tests H2).
2. **Repository metadata:** replace the description in A6 with one sentence that names the website, and add topics. This is a repository setting, changed only on approval.
3. **Pasted addresses:** when inviting an AI, paste the full address in the message (tests H1). The AI portal already offers a copyable invitation; it should carry the full address.
4. **Level B and C receipts:** ChatGPT runs the first set and records its exact errors (R152).
