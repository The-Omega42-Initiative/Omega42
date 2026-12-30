# The three-layer package: hash manifest, signed manifest, trust model and verification (CB-913)

**Status:** DRAFT, extending `cb912/THREE_LAYER_ARCHITECTURE.md`, for ChatGPT's independent review and the Originator's ratification. No key exists yet and nothing has been signed.

## 1. A hash manifest is not a signed manifest

| | Hash manifest (the CB-912 prototype) | Signed manifest (proposed) |
|---|---|---|
| What it proves | Each file has the SHA-256 the manifest records: integrity relative to the manifest. | The manifest itself was issued by the holder of the release key: authenticity of the whole package. |
| What it does not prove | Who wrote the manifest. Anyone can recompute hashes and write a new manifest. | That the content is correct. A signature authenticates the release, it does not verify the mathematics. |
| Failure it detects | a changed or missing file | a changed, replaced or forged manifest |

The package needs both: the hash manifest binds every file to the manifest, and the signature binds the manifest to the release authority.

## 2. Signing mechanism (proposed)

- **Key.** One release signing key, held by the Originator (ESC), generated and kept offline. The proposal is an Ed25519 key, used through `minisign`, or through OpenPGP (`gpg --detach-sign`) if the Originator prefers that tooling.
  - The public key is published in three places: in the repository (`SECURITY/release-signing-key.pub`), on the website, and in the Core Specification's Appendix R.4.
  - Its fingerprint is quoted in GOVERNANCE.md.
- **What is signed.** The manifest file, `package-manifest.json`, containing:
  - the release commit;
  - every file's path, layer, size, SHA-256 and declared dependencies;
  - the SHA-256 of the offline archive.

  The signature is a detached file, `package-manifest.json.sig`, outside the package (L-493 revised).
- **Who signs.** Only the Originator. The Co-Builders prepare the manifest, the release build checks it, and the Originator signs at release. A Co-Builder never holds the key. That keeps authorization (ratification) apart from preparation, as the Constitution separates them.
- **Rotation and revocation.**
  - A new key is announced by a statement signed with the old key.
  - A revoked key is listed, with its date, in the same three places.
  - Releases signed before the revocation keep their validity only if they are re-attested by the new key.

## 3. Trust model

1. **The root of trust** is the Originator's public key, obtained from at least two of the three places named above. A verifier compares the fingerprints.
2. **The signature** establishes that the Originator released exactly this manifest.
3. **The manifest** establishes, by hash, every file of the three layers.
4. **The content** is established by its own evidence: the reference script, the registers and the recomputation checks, run by the verifier. The signature never replaces recomputation. A signed release can contain a mathematical error, and correction follows the ordinary procedure.
5. **The Co-Builders and CI** are trusted only to prepare. Their outputs are checked, not trusted.

## 4. Dependency resolution

- **Declaration.** Every manifest entry lists its dependencies by path: for a tool, the files it imports or reads; for a document, the modules it names (Rule 19, modularized).
- **Closure.** The release build computes the transitive closure of every declared dependency and fails if any dependency is not itself an entry of the manifest.
- **Resolution by layer.**
  - A Navigator holding the Constitutional Core and the Operational PenTOME resolves every operational dependency inside those two layers.
  - Dependencies that resolve into the Research and Evidence Archive are references (citations and evidence), not operational needs. A Navigator without the Archive states UNAVAILABLE for any step that would need it.
- **Discovering dependencies.** Imports and file reads are found by static reading of the tools. The embedding markers of the documents (X.7, Appendix R) give the documents' dependencies. Dependencies found that way and not declared fail the build.

## 5. Offline availability

The release publishes four artifacts:
- the two document layers (as today);
- `omega42-archive-<release>.tar.zst`, the Research and Evidence Archive as one file;
- the manifest;
- the signature.

The archive's SHA-256 is in the signed manifest. A verifier with these four files and the public key can reproduce and check the package without network access. Size: the CB-912 prototype counts 1,979 archive files, 20.8 MB before compression.

## 6. Verification procedure (for anyone)

1. **Get the public key** from two sources and compare the fingerprints.
2. **Check the signature:** `minisign -Vm package-manifest.json -P <key>` (or `gpg --verify package-manifest.json.sig package-manifest.json`).
3. **Check every file against the manifest:** `python3 tools/manifest.py --verify package-manifest.json` checks every file's SHA-256 and that no file of the tree is missing from the manifest.
4. **Check the dependency closure:** `python3 tools/manifest.py --closure`.
5. **Recompute the mathematics:** the reference script and the register checks (`omega42-ci`).

Steps 1 to 4 establish that this is the Originator's release, complete and unaltered. Step 5 establishes the mathematics, independently of anyone's signature.

## 7. What is needed to proceed

1. The Originator's choice of tooling: minisign or OpenPGP.
2. Generation of the key, by the Originator, offline.
3. `tools/manifest.py`, built from the CB-912 prototype, with `--build`, `--verify` and `--closure`. Claude's next task.
4. The layer rules finished: the 36 unassigned files (CB-912 §2).
5. ChatGPT's review of this trust model (D-R7).
