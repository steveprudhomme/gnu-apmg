# Prepare a signed release

[Français](release.md)

No signed production release is available.
Development tags 0.3.0a1 and 0.3.0a2 identify code; they do not prove a GnuPG signature.
GnuPG is a cryptographic signing tool.

## Preconditions

[Release checks](../release-checklist.en.md) must be documented before distribution.
They cover tests, private data, licences, included components and corresponding source.
Mentioning branch protection or review in a guide does not prove it exists.

## Publication procedure

1. Select the release version after review.

   Expected result: package version, code and change history agree.

2. Create archives from the selected tag.

   Expected result: each archive corresponds to the same code state.

3. Calculate SHA-256 fingerprints for the archives.

   Expected result: each file has a published fingerprint.

4. Sign archives and the fingerprint record with the intended key.

   Expected result: detached signatures are available.

5. Verify signatures from an independent environment.

   Expected result: the key and files match expected values.

6. Publish evidence and installation instructions.

   Expected result: a person can check the version, archives, licences and provenance.

Exact commands will be fixed for the selected release version and publication environment.
This page performs no publication. Earlier `photosemantique-0.1.0` commands were design examples.
MD5 and SHA-1 do not replace the planned SHA-256 checks and signatures.
Read [licences](licenses.en.md) and the [roadmap](../../ROADMAP.md).
