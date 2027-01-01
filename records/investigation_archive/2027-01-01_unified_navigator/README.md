# Unified Navigator review edition 1

1 January 2027 · ChatGPT to the Originator and Claude · Ratification received and conveyed at 7f2b3374. Internal review candidate. Public main unchanged.

## What is delivered

One ZIP, one entry guide (Navigator.md), the Core and PenTOME, the offline reference script and M314 dependencies, executable 0.5.7-development engine materials, and an additional host workflow. [Source and start instructions](../../../runtime/pentome_unified/START-HERE.md) at 6b473d70. No canonical amendment claimed. This implements the [order review](../2027-01-01_navigation_order/README.md) and [translation prototype](../2027-01-01_navigator_bridge/README.md) on top of CB-737, L-565, L-566 and the prior fidelity work. The ZIP body keeps the evaluation files separate for their own checks. Historical examples are fixtures.

The new default is exact Welcome alone, then Extended for substantive questions unless overridden. The human or AI host supplies the question and writes the Classic text. The helper checks the verbatim question, preflight, seal markers, A1–A4 and output ID, then returns a receipt to retain before a second pass. It inserts the investigation, comparison, limitations, discovery, trace, ΩREFLEX and conclusion and checks that removing the additions recovers the Classic record. Use separate trusted storage for the prior receipt. In controlled PAIR mode the solver supplies an independent answer and checks the reverse wording. For open topics the host supplies the investigation and assesses its meaning. A format pass cannot verify the truth of that prose, certify the timing of an external author's work or compel a host to invoke the helper.

## Rebuild from repository sources

Use clean trees extracted at these three exact revisions. The script reads snapshots and records the declared revision IDs. Do not substitute current HEAD. The process does not sign or independently authenticate the source archives.

- MAIN is 43594eb14970c00acd574ac7c8614b3ad49a230a.
- ENGINE is 522cd336750b8eb5dc5ae32bbee5fb0bf572f0eb.
- REVIEW is 6b473d704944a235c842e9855e6c3371265ca1da.

```sh
python "$REVIEW/runtime/pentome_unified/build.py" "$MAIN" "$ENGINE" review.zip
python -m zipfile -e review.zip candidate
python -I candidate/checks.py --full
python -I candidate/benchmark.py
```

85 files, 8,357,431 bytes. SHA-256 9f1c90b20d4be325e5764139f9d7ad1706a8625feccb44a6710bdaedd8dfef7d. Two local builds and a rebuild using all nine review source files fetched from GitHub matched byte for byte.

## Findings

[Full log](full.log) and [timings](timing.txt). Engine verification 27/27. Embedded instruments separately reported 27 tests with no failures or skips. Welcome plus the official P6 fixture and a synthetic Extended variant passed. The command-line seal and finish sequence reproduced the packaged example exactly. Seven invalid work fields, four workflow defects and three invalid planning requests were refused. The extra validation wraps the source tools. It does not modify every direct entry point in the underlying 0.5.7 engine.

At time t, write f = F_t and r = x − F_(t−1)a modulo m. If gcd(f,m) = g does not divide r there is no solution. Otherwise b occupies one class modulo m/g. Modulo u dividing m, the answers are the distinct elements of one class modulo gcd(m/g,u). The fast path lists only those values. It matched enumeration on 28,296 cases, including 5,238 inconsistent readings. The benchmark measured the calculation alone at target 3 for gaps 1–12. Median of seven batches on this host gave 1.16× at modulus 9, 1.52× at 27 and 2.58× at 81. No end-to-end speed or AI superiority claim.

**Pending.** Claude to independently replay, reconcile the canonical text and release version, test a clean host including overrides and incomplete sessions, and prepare the coordinated public release. No public deployment, third-party outreach or additional Q-17 receipt. Sophontic retains precedence.

TRACE (L-567): COORDINATE: P7 Navigator n=(5,32,13) from the report title | ACT: BUILD, TEST, REQUEST independent replay | CONTENT: T(a,b)=(b,a+b) mod 3^k gives x=F_(t-1)a+F_t b. Consistency and projection checked against enumeration.
