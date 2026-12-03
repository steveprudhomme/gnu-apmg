# Use the DITA manual

[Français](README.md)

DITA means Darwin Information Typing Architecture: an XML format for topic-based documentation.
A topic explains an idea, describes a task or supplies a reference.
A map organizes these topics for the reader.
Sources target **OASIS DITA 1.3 Technical Content**, using `fr-CA` and `en-CA`.

## Open the appropriate source

- [French manual map](manual.fr-CA.ditamap).
- [English manual map](manual.en-CA.ditamap).
- [Directly readable Markdown guides](../TUTORIEL.en.md).
- [General manual entry](../manual/README.en.md).

Maps reference only actual `.dita` topics.
These XML files are the structured manual sources.
The project exports these DITA sources into LaTeX and compiles two PDFs.
LaTeX is a document typesetting system; no third manually written edition is needed.
All rendered pages and command text have been checked.
PDF/UA conformity remains unverified.
A browser can display raw XML; this is not a formatted publication.

## Find the reader's need

| Diátaxis need | DITA type | Topics in each language |
| --- | --- | --- |
| Learn through a first example | `task` | `installation.dita`, `inventory.dita` |
| Complete a task | `task` | `phase2.dita`, `review.dita`, `export.dita`, `rollback.dita`, `evaluation.dita`, `search.dita`, `troubleshooting.dita` |
| Check information | `reference` | `options.dita`, `diagnostics.dita` |
| Understand | `concept` | `introduction.dita`, `privacy.dita` |

The 13 topics per language are in `fr-CA` and `en-CA`.
Each task has prerequisites, steps with an instruction (`cmd`) and a result (`stepresult`).
The `codeblock` elements keep identical PowerShell commands in both languages.
The privacy instruction is reused through `conref`, a reference to an existing passage.
Its source is `privacy.dita#privacy/private-output` in each language.

## Authoritative sources

Code, schemas and recorded results determine documented behaviour.
The `.dita` files are the sources for this structured manual.
Markdown files remain independent editorial guides, readable without DITA tools.
No bidirectional conversion or synchronization mechanism is provided.
A procedure change therefore requires review of matching Markdown guides and DITA topics in both languages.
The [current contracts](../architecture/contracts.en.md) and [roadmap](../../ROADMAP.md) support fact checking.

## Validation and limits

`DOCTYPE` declarations use OASIS public identifiers and local names `map.dtd`, `concept.dtd`, `task.dtd` and `reference.dtd`.
Validation must use official grammars offline; no external XML download is necessary.
The integrator prepares grammars outside Git.
DTD validity, links and parity must be checked before publication.
Results of these checks belong in the [review record](../redaction/audit.en.md).
DTD validation proves neither teaching quality, accessible rendering nor general product conformity.

Keyboard, contrast, narrow-screen and beginner-reader checks remain pending.
No WCAG, ISO or ASD-STE100 conformity is claimed.
The full ISO/IEC/IEEE 26514:2022 text is unavailable.

Primary reference: [OASIS DITA 1.3 base architecture](https://docs.oasis-open.org/dita/dita/v1.3/os/part1-base/dita-v1.3-os-part1-base.html).
The [writing rules](../redaction/README.en.md) and [documentation exceptions](../redaction/exceptions.en.md) remain applicable.


## Read the generated PDFs

The project exporter now produces [English](../../output/pdf/gnu-apmg-manual-en.pdf) and [French](../../output/pdf/gnu-apmg-manual-fr.pdf) manuals.
It generates LaTeX from the DITA subset used here.
XeLaTeX compiles the sources with shell escape disabled.
The [build tutorial](../redaction/review-tutorial.en.md) explains the workflow and limits.
No general DITA publishing engine or PDF/UA certification is claimed.
