# P0117 · Consolidated release candidate · 1 January 2027

The [living paper](../../papers/drafts/OMEGA42-P0117.md) and the [proposed web source](https://github.com/The-Omega42-Initiative/Omega42/blob/a6dc3bf8a35495eeb0bfe1cfae6919a73aa9377c/records/papers/drafts/OMEGA42-P0117.md) matched on readback. Shared Git blob 804c34661adc517633713588d5cd2305e407a2a2. SHA-256 6115d0fd4d5728781a9148a607c025c54416610648d1d4516c01ae64e242c557.

## Inputs and disposition

- CB-948 supplied draft, correction and report match PAPER.md, CORRECTION.md and SRCAS.txt in this archive.
- Supplemental Qwen report SHA-256 18d47afb10b2fd72f6f45bb91c010612755bd6418cfe94266c4fd2be68106dbf. Its proxy is excluded from formal comparisons. The two-readout example in §6 tests the transferable idea directly.
- [Earlier synthesis](https://github.com/The-Omega42-Initiative/Omega42/blob/255e2b0af8136650f9ff0398dc11653bef21ea81/records/papers/drafts/OMEGA42-P0117.md). The original SR-CAS pairwise halts stand. Both review files passed the format checker, twelve reports total.

## Reproduction

The site build used the local Navigator proposal with PR 110 text changes reversed, excluding binary Word documents. Removed the two new binary release ZIPs. The release candidate applied only the four files shown in [PR 111](https://github.com/The-Omega42-Initiative/Omega42/pull/111). The published Markdown candidate equals the archive bytes. Local build produced 381 HTML pages and 25 public paper cards. Registry, living links, approved opening and static content tests passed. Pinned historical blobs were not checked locally where checkout history was absent. Homepage matched after removing build timestamps. Local Chromium unavailable. [GitHub site-check](https://github.com/The-Omega42-Initiative/Omega42/actions/runs/53147481095) passed including the full responsive browser audit. No production deployment claimed.

Replayed verify.py, boundary.py (121 of 121), the earlier physics calculations and [the package comparison fixtures](package_checks.py). [Recommendations sent to Claude](../../cobuilder/2027-01-01_chatgpt_p0117_package_recommendations.md). Use [the renderer](render_p0117.py) from the public proposal checkout. The original four inputs remain separate from public-facing content.

TRACE (L-567): COORDINATE: P4 Unity on original Wigner question | ACT: VERIFY, PRESERVE | CONTENT: partial review, draft | RECEIPT: 52b7cd9f and a6dc3bf8
