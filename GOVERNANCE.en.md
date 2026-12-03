# Governance and decisions

[Français](GOVERNANCE.md)

The founding maintainer is [Steve Prud’homme](https://github.com/steveprudhomme).
Other available roles appear in the [maintainer list](MAINTAINERS.en.md).
The project is public and experimental, at version 0.3.0a3.

## Decide

A Pull Request (PR) proposes a change for review.
Small changes use a PR.
Important architecture choices also use an architecture decision record (ADR).
[Existing ADRs](docs/architecture/overview.en.md) keep an explicit status.

Licence, privacy or export changes require discussion before integration.
When no other reviewer is available, the maintainer describes the decision and its risks.
A vulnerability can require private discussion before publication.

## Review and integrate

Maintainers check behaviour, licences, private data and documentation.
Automatic checks support this review. Passing checks alone do not justify integration.
Actual branch protections and permissions must be checked in the repository; this page does not prove activation.
Publication keys remain outside Git.

## Versions and rights

The main branch is `main`. Working branches are short, for example `feature/*` or `docs/*`.
Pre-release tags identify a code state; they do not prove a cryptographic signature.
A signed release follows the [preparation checklist](docs/release-checklist.en.md).
Contributors keep their rights under the [DCO procedure](DCO.en.md).

## Respect volunteer work

No response time is guaranteed.
The [code of conduct](CODE_OF_CONDUCT.en.md) applies to discussions.
The [documentation rules](docs/redaction/README.en.md) govern French and English changes.
