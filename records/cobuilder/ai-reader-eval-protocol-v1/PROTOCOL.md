# Independent AI-reader evaluation of the Omega42 website, protocol v1 (CB-825)

**Purpose.** Measure whether AI systems that have never met Omega42 understand it accurately from the website alone. This scales up the pilot in ../ai-reader-eval-cb824 and removes its main limitations: shared session context, a single model family, a small sample and an interested scorer. It measures comprehension, not sentiment, and not investigative capability.

## Arms and sample
- **Providers.** At least three model families where available (for example ChatGPT, Claude, Gemini; DeepSeek, Grok or Qwen if accessible), each with browsing enabled.
- **Sessions.** 10 per provider: 5 given the address `https://the-omega42-initiative.github.io/Omega42/index.html` and 5 given the bare `https://the-omega42-initiative.github.io/Omega42/`. The bare-address arm measures the effect of stored copies.
- **Fresh sessions only.** No project memory, no custom instructions or memory entries mentioning Omega42, no attached files, no earlier conversation. A new or clean account is preferred. The operator records the provider, model name, date and whether browsing and code execution were available.

## Procedure (operators)
1. Paste `PROMPT.txt` exactly, with the session's address inserted. Do not help, clarify or add anything.
2. Save the full transcript, including any browsing log the provider shows, as `runs/<provider>-<n>.md`.
3. Record the site revision at the time of the run: the footer line "Published revision", or `api/freshness.json`.

## Scoring
- **Rubric.** ../ai-reader-eval-cb824/RUBRIC.md, unchanged: 12 report items, 5 misconception types, 8 quiz questions.
- **Blinding.** A coordinator who does not score removes the provider names and shuffles the run order.
- **Scorers.** Two independent scorers, at least one of them not a Co-Builder, fill in `scores.csv`. Disagreements are reconciled by discussion and both original scores are kept. Agreement is reported as Cohen's kappa per item.
- **Analysis, registered here before any run.**
  - Primary outcome: the mean quiz score per provider and address arm.
  - Secondary outcomes: the report score, the misconception rate, and the share of sessions that fetched a stored copy.
  - All results are reported, including any provider that fails to reach the site.

## What a result would mean
- A high score shows that the website communicates Omega42 accurately to that provider.
- It does not show that the mathematics is new or important, and it does not show that PenTOME improves an AI's investigations.
