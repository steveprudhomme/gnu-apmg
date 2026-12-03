# Maintain the DITA manual

[Français](README.md) · [Choose a task](../manual/README.en.md)

DITA is an XML format for documentation topics.
Maps organize OASIS DITA 1.3 topics in Canadian French and Canadian English.
They are authoritative for PDF, HTML5, man and GNU Info.

## Open the right source

- [French map](manual.fr-CA.ditamap).
- [English map](manual.en-CA.ditamap).
- [French command reference](fr-CA/commands.dita).
- [English command reference](en-CA/commands.dita).
- [Writing and publication guide](../redaction/review-tutorial.en.md).

Markdown guides remain readable on GitHub.
They are reviewed alongside DITA; no automatic synchronization from Markdown is provided.

## Choose where to edit

| Need | Source |
| --- | --- |
| Add or fix a task | Partner topics in `fr-CA/` and `en-CA/` |
| Change reading order | Both `manual.*.ditamap` maps |
| Fix a command or option | Sections in `commands.dita` |
| Fix a reused instruction | The `conref` target, such as `privacy/private-output` |
| Illustrate a procedure | SVG in `images/`, alternative text and description in the topic |
| Fix text conversion | `scripts/dita_text_formats.py` and its tests |

The `task`, `reference` and `concept` types separate procedures, references and explanations.
Tasks give one action per step, followed by a checkable result.
Identifiers stay stable across languages.
Examples keep matching commands, fictional paths, units and results.

`overview.dita` contains the presentation, photo workflow diagram and caption.
These contents were previously added by the LaTeX exporter.
`review.dita` contains an illustrated procedure without photos or private data.
Essential figure information remains readable without images, including in Info.

## Declare a public command

Each `commands.dita` section with `outputclass="command"` produces a man page.
Its ASCII identifier sets the filename, such as `gnu-apmg-phase2-prepare.1`.
It stays identical in both languages.
The title and synopsis give the actual executable command.
The man filename creates no new executable.

A section contains purpose, syntax, parameters, constraints and an example.
The `purpose`, `syntax` and `example` classes identify these contents for checks.
Python examples are checked by their parsers, without running private operations.
PowerShell examples are compared with script declarations.
These checks do not prove execution on a photo dataset.

## Build all four formats

Requirements: Python 3.12 or later, DITA-OT 4.4.2, Java 17 or later and GNU Texinfo.
DITA-OT produces HTML5 and PDF2 with Apache FOP.
The standard Python generator produces Texinfo and roff from the same maps.
GNU Texinfo compiles Info files; no `.info` file is written by hand.
Publication uses native local tools or Ubuntu in WSL, without LaTeX.
Tools and their JSON configuration stay outside Git.

```powershell
& .\scripts\Build-ManualPdf.ps1 -Python '.\.venv-phase2\Scripts\python.exe' -OutputDirectory '..\publication-manuels\0.4.0a1-final-checked'
```

The historical script name remains compatible with publishing all four formats.
`Publish-Manual.ps1` is the direct entry; `Setup-ManualPublication.ps1` prepares local WSL configuration.
The [complete options](en-CA/commands.dita) explain paths and tools.
The output directory must be new.

Expected result under the requested directory:

| Language directory | Publication |
| --- | --- |
| `fr-CA/pdf/` | `gnu-apmg-manual-fr.pdf` |
| `en-CA/pdf/` | `gnu-apmg-manual-en.pdf` |
| `fr-CA/html5/`, `en-CA/html5/` | `index.html` entry and local resources |
| `fr-CA/man/`, `en-CA/man/` | One `.1` page per declared command |
| `fr-CA/info/` | `gnu-apmg.texi`, then compiled `gnu-apmg-fr.info` |
| `en-CA/info/` | `gnu-apmg.texi`, then compiled `gnu-apmg-en.info` |

Version outputs stay in `../publication-manuels/0.4.0a1-final-checked/`, outside Git.
Paths start from the repository root.
Legacy LaTeX sources were removed after FOP PDF verification.

## Check before publication

```powershell
python scripts/validate_dita.py
python -m unittest discover -s tests -p test_dita_text_formats.py
```

The first check verifies links, reuse and command parity.
DTD validation requires official local grammars, using `--grammars`.
The generator rejects unknown elements, targets outside the source and reuse cycles.
It handles this project's DITA subset; it is not a general DITA engine.

Reading in Info and man, PDF rendering and HTML5 links require separate checks.
Observed results belong in the [review record](../redaction/audit.en.md).
Beginner trials, WCAG, PDF/UA and ISO verification are not inferred from automatic tests.
