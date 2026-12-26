# Registering the Omega42 website with search engines, and the repository description (CB-912)

**For the Originator (ESC).** Each step is done in your own accounts. Claude cannot do these steps and has not done them.

**Why.** The site answers every request correctly (CB-911, category K1), but it was not found by search (K2). Several AI products fetch only the addresses that a person pastes into the conversation or that their own search returns, so an unindexed site is hard for them to reach (K3).

**Site address:** https://the-omega42-initiative.github.io/Omega42/
**Sitemap:** https://the-omega42-initiative.github.io/Omega42/sitemap.xml (377 addresses; robots.txt allows all crawlers and names the sitemap).

## 1. Bing Webmaster Tools
1. Open https://www.bing.com/webmasters and sign in with a Microsoft account.
2. Choose "Add a site" and enter the site address above.
3. **Verification.** Bing offers three methods:
   - an HTML file placed in the site;
   - a meta tag in the homepage;
   - importing the site from Google Search Console (after step 2 below).
   The simplest is the meta tag. Send Claude the tag Bing shows, and Claude adds it to the site's layout through a pull request for your approval. Then press "Verify".
4. Under "Sitemaps", submit the sitemap address above.
5. Optional: under "URL Submission", submit the homepage, `for-ai.html` and `llms.txt` for prompt crawling.

## 2. Google Search Console
1. Open https://search.google.com/search-console and sign in with a Google account.
2. **Choose the property type.** Choose "URL prefix" (not "Domain": the github.io domain belongs to GitHub). Enter the site address above.
3. **Verification.** Choose "HTML tag", and send Claude the tag for a pull request, as for Bing.
4. Under "Sitemaps", submit `sitemap.xml`.
5. Optional: use "URL inspection" on the homepage and press "Request indexing".

## 3. Other engines
- **DuckDuckGo** uses Bing's index, among other sources, so step 1 covers it.
- **Yandex Webmaster** (https://webmaster.yandex.com) follows the same pattern, if wanted.

## 4. After registration
Indexing takes days to weeks. The external-access protocol's K2 test (a search for the site's address and its title, run by each platform's own search) is repeated weekly and recorded with its date. No result is claimed until it is observed.

## 5. Proposed repository description and topics (for your approval)

**The present description** reads "Standalone Spiral Interface for Omega 42", which is outdated.

**Proposed description (under 350 characters):**
> Omega42: an open mathematical thought experiment built on the Fibonacci rule (a, b) → (b, a + b) modulo 9 — reproducible discoveries with their evidence status, the PenTOME investigative framework for AI, and the Co-Builders' open research record. Website: the-omega42-initiative.github.io/Omega42

**Proposed topics** (GitHub topics: lower-case, hyphens):
`mathematics`, `fibonacci`, `modular-arithmetic`, `number-theory`, `dynamical-systems`, `reproducible-research`, `open-science`, `artificial-intelligence`, `ai-research`, `llm`, `thought-experiment`, `golden-ratio`, `finite-fields`, `research-protocol`

**How it is applied.** The description and topics are repository settings, so they need your approval. Once you approve, they can be set in the repository's "About" panel (the gear icon on the repository page), or Claude sets them through the GitHub API.
