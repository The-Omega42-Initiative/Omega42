# Versioning architecture: protocol, reference script, PenTOME and certificates (CB-905, 26 December 2026)

**Status: RECOMMENDATION for the Originator (ESC).** The Phase I release implements only the part that needs no version change: the register of reference implementations. Everything else is proposed, not adopted.

## 1. The finding

The release uses one label, "V335 Rev.451", for four different things:

| Thing | Where the label appears | How it changes in practice |
|---|---|---|
| The protocol text (Core and Companion) | document titles, both docx file names, every AI edition file name, signatures | when normative text changes in a release |
| The reference script | its header, the CI pin, every navigation's SCRIPT SHA-256 | when the extraction pipeline changes |
| PenTOME (the operational package) | its own labels: v1.2 evaluated, candidate v0.3 | by its own tests and trials |
| Certificates | the signature "V335 Rev.451 STABLE * date", which tools/certify.py accepts only for Rev.450 and Rev.451 | the format has not changed since CERT-0001 |

Some of these have already drifted apart without a rule:
- **The script.** The script header said "Rev.449" through all of protocol Rev.450 and Rev.451 until 6 December. The script of the Rev.450 release (9 October) is labelled Rev.449 in its own header.
- **The protocol text.** It changed between releases without a label change: L-563 to L-566 and CA-55 (11 December 2026) were added to main under "Rev.451" (Rule 36).
- **Fingerprint and label.** The fingerprint, not the label, is what every record uses to identify the script.

## 2. The principle

Each thing is identified by what makes it reproducible, and the label is a name for people.
- **Reference script.** Identity is its SCRIPT SHA-256 (L-417). The register `scripts/reference_versions.json` maps each fingerprint to a preserved implementation, its dates in force and its label ("reference script Rev.452"). Script revisions are numbered in their own sequence, and the number appears only in prose.
- **Protocol.** Identity is the label V335 Rev.NNN together with the two documents' SHA-256, which `records/release_documents_SHA256.txt` records for each release. The label changes only when the Originator declares a protocol release, as before.
- **PenTOME.** It keeps its own semantic version (v1.2 evaluated; candidates v0.x). A PenTOME build records the protocol label and the script fingerprint it was built from.
- **Certificates.** A certificate already records the SCRIPT SHA-256 and its own RESULT SHA. Its format is versioned separately, as CERT-F1 for the current format, and the format changes only when the fields change. A certificate is reproduced under the implementation its fingerprint names, from the register.
- **The release manifest.** `records/releases/manifest.json`, built by `tools/release_manifest.py`, is the one place that binds the axes for each release:
  - the protocol label;
  - the two document hashes;
  - the current SCRIPT SHA-256 and every preserved one;
  - the PenTOME version;
  - the certificate format.
  It is proposed as a field set for Phase II (a code change of `release_manifest.py`). It is not in Phase I.

## 3. Answer for Rev.452

There is no protocol version change. Phase I ships "reference script Rev.452 within protocol V335 Rev.451", and the register binds them. The reasons:
- **The label is used everywhere.** Renaming the protocol to Rev.452 would rename both documents and every AI edition and site download. It would also break every link to them and need a new certificate signature rule. The script change alone does not need any of that.
- **Practice already allows it.** Amendments have entered main within Rev.451 before (L-563 to L-566, CA-55). L-571 and CA-56 follow the same practice.
- **Nothing old is lost.** Every historical record stays reproducible, because it carries a fingerprint and the register resolves it. The two exceptions are fingerprints of Rev.448 and Rev.449 cited by six corpus examples. Those are declared UNRECOVERED rather than substituted.

The next protocol label change is the Originator's to call. It fits a release that changes normative text broadly, for example the Phase II research integration. At that point:
- the documents take the new label;
- the script keeps its fingerprint;
- the certificate signature rule is extended by one revision;
- the manifest records the step.

## 4. Rules proposed for the Guidelines (Phase VI)
1. A change to the reference script needs:
   - a register entry, with the old implementation preserved byte for byte;
   - a CI line for each preserved fingerprint;
   - a golden-output impact table, which tools/reference_versions.py and the adoption tests produce.
2. A record never cites a label without its fingerprint. A label alone ("Rev.451") is not reproducible, because two different scripts carried it.
3. An audit uses the exact implementation of record. Where it cannot, it declares the limitation (scripts/m193_m225.py, CB-905).
4. A protocol label change is declared by the Originator. Its manifest entry lists every axis.
