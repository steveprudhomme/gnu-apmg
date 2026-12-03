# Report a vulnerability

[Français](SECURITY.md)

A vulnerability is a defect that can compromise data or program operation.
Version 0.3.0a3 is experimental; no signed production release is available.

## Choose a channel

1. Check whether the repository offers a private security reporting channel.

   Expected result: an explicitly published, verifiable channel before sensitive information is sent.

2. Submit a fictional example through that verified channel.

   Expected result: the defect can be understood without real photos, identities, coordinates or secrets.

If no private channel is available, hold the sensitive report.
This page does not confirm activation of GitHub private reporting.
Public issues must contain no personal data.

## Protections and limits

Inventory reads originals and writes results outside sources and Git.
Vision uses Ollama at local address `127.0.0.1:11434`.
OCR, optical character recognition, uses explicitly selected local models.
Its Python connection block does not replace a system firewall.
Installation can download tools and models; analysis does not automatically download a missing model.

Path and file tests do not constitute a complete security audit.
Encryption, backups and computer permissions still require management for the intended use.
Private journals are not tamper-proof cryptographic evidence.

## If private data was published

Deleting a file in the latest commit can leave copies in history, caches or repository copies.
Contact the maintainer through a verified private channel without repeating exposed data publicly.
Read the [privacy policy](PRIVACY.en.md) and [release conditions](docs/release-checklist.en.md).
