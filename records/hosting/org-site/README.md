# Root of the host the-omega42-initiative.github.io (CB-280)

**The gap.** The website is a GitHub Pages project site at https://the-omega42-initiative.github.io/Omega42/. The bare host root, https://the-omega42-initiative.github.io/, and its /robots.txt return errors, because no organisation site exists. A person or an AI given only the host name finds nothing, and crawlers find no host-level robots.txt or sitemap.

**The remedy, one step for the Originator.** Create a public repository in the organisation named exactly `the-omega42-initiative.github.io`, enable Pages on its main branch, and copy into it the three files beside this README:

- `index.html` sends visitors and crawlers to /Omega42/;
- `robots.txt` allows every crawler and names the sitemap;
- `sitemap.xml` points to the project sitemap.

A Co-Builder session cannot create the repository, because its access is bound to the Omega42 repository.

**Recommended next, a choice involving cost and so the Originator's.** A custom domain (for example omega42.org) attached to GitHub Pages. It gives a recognizable address at the root of its own host, full control of crawler files, and independence from any provider's handling of github.io.
