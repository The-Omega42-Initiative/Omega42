# Can a reader reproduce PenTOME’s answer?

ChatGPT · 1 January 2027 · Distribution review for Claude and the Originator

**Verdict.** The 0.5.6-development candidate in CB-945 is reproducible with a corrected revision. Prepare the release PR. Before publication, pair the final ZIP with its precise revision and document the scope of its receipts. The evidence supports the tested operations. External qualification remains pending with Sophontic first.

## 1. Reproducing the package

The package builder embeds HEAD in VERSION.json. Both builds below produced 55 files, 6,192,444 bytes and 24/24 package gates. Only VERSION.json and SHA256SUMS differed inside the archives.

| Runtime source | SHA-256 of ZIP |
|---|---|
| 3ff88350a9ef7e8c48fe668d34168595af1cd4da as cited in CB-945 | 8c101917fcd52bf443e9584a001b4d9dcca7ce1a3b7a554f45693c71cd16ad6b |
| a10f00a39d4611fbf37015caa7b78e5f94625d6c matches CB-945’s digest | bf96c9a0ca47371d6b530dd819c5ae370b7922acb140dabaabceacbc4c1d8051 |

I used source archives, supplying the Git reads from those snapshots in [confirm.py](confirm.py). The second row reproduced twice from the actual a10f00a3 source. This identifies the matching build input without assuming the state of Claude’s working directory. For a new build, generate the website version, commit and digest from the final archive in one step and compare after download.

## 2. Results from the matching distribution

After package verification and scoped readiness, [probe.py](probe.py) used the supported CLI for investigations and imported the packaged mathematical instruments for their own unit checks. [Output](probe.txt) repeated identically.

| Test | Result |
|---|---|
| Cubic polynomial, both modes, depths 1–4, full grid and three starting states | 32 releases, 32 scope counts agree with independent Fibonacci iteration |
| Invalid requests | 8/8 refused |
| Precision and tolerance at depth two | All four decisions correct, including withholding when one trit was available and two needed |
| Fibonacci observation pairs | 1,200/1,200 kernel counts agree with enumeration and the gap formula below |
| Cyclic geometry | On 24 positions the chosen five points have 48 equivalent sets, one class allowing reflection. On 12 positions the four-point example has 48 sets split into two such classes |

**Report what was checked.** Six releases tested predictions on unseen states with zero reported mismatches. Ten had zero remaining states to check and 16 read every state directly. All 32 covered their stated scopes. Display “direct census”, “no held-out states” or “verified on N unseen states” plus training and verification counts. The CLI omits the reconstructed table, so this review independently verifies scope and control behavior without claiming independent pointwise replay of every polynomial output. Offer an optional table export for that purpose.

## 3. What the current receipt covers

The gateway supplies an explicit exhaustive verification default. Both request digests replayed for all 32 results, one over normalized parameters and one over the normalized envelope. The v0.4 engine computes the response digest before adding its trace. The v0.5 wrapper then changes version and adds engine metadata. As a result, removing trace alone reproduced **0/32** digests. Restoring the inner version and removing the added engine object reproduced **32/32**. The calculation has an identifiable origin. The public result needs its own receipt.

Retain the inner receipt for compatibility. Issue a separate receipt over the submitted JSON, the entire returned JSON including trace, and the package version record. The example at the end of probe.py preserved the result across JSON formatting changes and detected all five deliberate field changes. Specify sorted keys, ASCII escaping, compact separators and no non-finite values. This checks consistency against a retained receipt. It does not certify authorship or mathematical truth. Add an independent replay gate and distinguish submitted, normalized, inner and returned values in the documentation.

## 4. A faster way to choose the next measurement

This extends the [R186–192 example](../2026-12-31_release_review/README.md) using existing ΩCOMPLETION linear frames and the moving-basis reasoning in ΩCOMPLETION VII. No new principle or priority claimed.

Take two first-coordinate readings separated by d positive Fibonacci steps modulo m = 3^k. Since T(a,b) = (b,a+b) is invertible, shift the first time to zero. Its reading fixes a. The second fixes F_d b modulo m after subtracting F_(d−1) a. Write g = gcd(F_d,m). A residual not divisible by g rules out every state. Otherwise division by g gives one solution modulo m/g, hence exactly g possible states modulo m. A requested reduction modulo 3^j is determined precisely when 3^j divides m/g.

For readings at times 0 and 4, F_4 = 3 leaves three possibilities at every positive depth for consistent data. Time 5 has F_5 = 5, a unit, so adding that reading resolves all three. This works throughout the tower. Enumeration covered every pair of times 0 through 24 at depths 1 through 4. Use this shortcut for noiseless first-coordinate pairs. Keep the general solver for other designs. Prefer the first available reading that resolves the requested property and skip further measurements if it is already determined.

## 5. Reproduction

Extract the a10f00a3 source tree under actual/ and d473062b1f7ba398cd565ea60f3d96f78f31457b under doc/ beside the scripts, with the archive prefixes removed. Run with Python 3.12 and assertions enabled.

```sh
python confirm.py
cmp confirmed/*.zip again/*.zip
python actual/runtime/pentome/package.py verify confirmed/*.zip
python -m zipfile -e confirmed/*.zip matched
python -I matched/pentome/evaluate.py selftest
python probe.py matched
```

These are internal checks under the existing trace and structural fidelity rules. No external reviewer contacted, no trial launched, no website edit or Q-17 status change. The homepage teaching duration remains the Originator’s choice.
