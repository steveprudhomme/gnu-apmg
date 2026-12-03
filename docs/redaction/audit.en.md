# Check the documentation review

[Lire le bilan français](audit.md) · [Open the manual](../manual/README.en.md)

## Review scope

The documentation agent revised active pages and their English partners.
This covers READMEs, installation, tutorials, references, explanations and governance.
Release notes, GitHub forms and tool help are also part of the review.
[Preservation exceptions](exceptions.en.md) explain how archives and official texts are handled.

The [per-file report](coverage.json) lists pages, language partners and automatic warnings.
A translation's presence does not prove its quality.

## Completed checks

- Editorial page review by the documentation agent.
- Command comparison in both languages.
- Offline link and image-description checks.
- Validation of 28 DITA files against official OASIS 1.3 grammars.
- Checks of links and reused elements in DITA topics.
- Tests of bilingual help and privacy-safe messages.
- Catalogue regeneration checks without changing official sources.

DTD validation uses the native XML reader and refuses remote resources.
A DTD is a grammar that describes allowed XML elements.
An initial lxml trial hit an expansion limit in the OASIS declarations.
It is not reported as successful validation.

## Checks still pending

| Trial | State |
| --- | --- |
| Procedure followed by a beginner | Arrange with a real person. |
| Actual keyboard navigation | Not performed; the test browser is blocked by its profile already being in use. |
| Complete contrast check in the browser | Not performed. |
| Narrow-screen reading | Not performed. |
| Screen-reader trial | Not performed. |
| STE dictionary check | Not performed. |
| Formal ISO 26514 verification | Full text unavailable. |
| PDF/UA conformity | Not verified; no certification claimed. |

## Repeat checks

1. Open PowerShell in the repository directory.
2. Run `python scripts/check_documentation.py`.
3. Run `python scripts/build_taxonomy.py --check`.
4. Run `python scripts/validate_dita.py`.

Expected result: no missing local links and no malformed DITA sources.
Without grammars, the last command does not perform DTD validation.

For DTD validation, prepare grammars outside Git:

```powershell
python scripts/fetch_dita_grammars.py --output '..\dita-grammars'
python scripts/validate_dita.py --grammars '..\dita-grammars\tech-content-grammars'
```

The download is explicit and checked with SHA-256.
Subsequent validation uses local files.
PowerShell must be available for DTD checking.

Read the [review tutorial](review-tutorial.en.md) to publish all four formats from DITA.
Final counts and commits are recorded in the [roadmap](../../ROADMAP.md).


## Delivery results — 0.3.0a3

The review covers 126 Markdown files, including paired pages and recorded preservation exceptions.
Command examples match in 57 Markdown pairs and 13 DITA topic pairs.
The local suite ran 85 tests: 83 passed and 2 were skipped for symbolic-link permissions.
The French PDF has 16 pages; the English PDF has 15.
Every page was rendered and visually reviewed.
All 22 command blocks per language were found in extracted PDF text.
The file language metadata matches each manual.
No missing glyph or overflow warning was found in the final compilation logs.
These checks do not establish PDF/UA, WCAG, STE or reading-level conformity.


Source-text hashes use UTF-8 and LF line endings. PDF hashes check exact bytes. This rule fixes an observed Linux CI failure.

The reuse test now uses a resolved path. This covers Windows short names on the CI runner.


Publication: [Windows and Linux checks passed](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47181643010). Pre-release 0.3.0a3 contains both PDF manuals and their LaTeX sources.


## Migration record — 0.4.0a1

The bilingual plain-language rules still apply to the manual, guides and READMEs.
All 32 DITA sources pass the official OASIS 1.3 grammar.
Well-formed XML checks are recorded separately from this DTD validation.
Topics preserve procedures, examples, tables, references and image descriptions.
Two DITA illustrations replace additions from the former exporter.
Images reused through `conref` retain their descriptions in Info and man.
Legacy LaTeX sources and their exporter were removed after FOP PDF verification.

The local suite has 98 tests: 96 passed and two skipped for symbolic-link permissions.
ExifTool 13.63 was tested with synthetic images.
The command returns exit code 1 when the output directory already exists.
The previous manifest remains unchanged.

The checked local directory is `../publication-manuels/0.4.0a1-final-checked/`, from the repository root.
Paths below start in that directory.

| Language | Format | Path | Actual generation and checks |
| --- | --- | --- | --- |
| FR | PDF | `fr-CA/pdf/gnu-apmg-manual-fr.pdf` | FOP 2.11; 32 pages rendered and inspected; accents, page 4 illustration, bookmarks and 40 internal links checked. |
| FR | HTML5 | `fr-CA/html5/index.html` | 16 reachable pages; local resources; entry and link followed in EWW. |
| FR | man | `fr-CA/man/*.1` | 43 pages rendered with groff and opened with man; no warnings. |
| FR | Info | `fr-CA/info/gnu-apmg-fr.info` | Emacs Info: Top, menu to overview, cross-reference to inventory. |
| EN | PDF | `en-CA/pdf/gnu-apmg-manual-en.pdf` | FOP 2.11; 31 pages rendered and inspected; page 4 illustration, bookmarks and 40 internal links checked. |
| EN | HTML5 | `en-CA/html5/index.html` | 16 reachable pages; local resources; entry and link followed in EWW. |
| EN | man | `en-CA/man/*.1` | 43 pages rendered with groff and opened with man; no warnings. |
| EN | Info | `en-CA/info/gnu-apmg-en.info` | Emacs Info: Top, menu to overview, cross-reference to inventory. |

The Texinfo intermediate is `info/gnu-apmg.texi` in each language.
The [public archive of all eight outputs](../../output/manual/gnu-apmg-manuals-0.4.0a1.zip) includes licences and notices.
Local logs and caches are excluded.
The [structured evidence](publication-results.json) distinguishes generators from readers.

Poppler reports two unavailable fallback fonts: Symbol and ArialUnicode.
Review of rendered pages showed no missing characters.
The graphical browser remains unavailable; EWW checks text reading and links only.
Clicks in a graphical PDF reader were not tested.
Beginner, keyboard, contrast, narrow-screen and screen-reader trials remain open.
No full WCAG, STE, ISO or PDF/UA conformity is claimed.

First GitHub check: Windows and Linux tests, then all eight outputs generated successfully.
Artifact upload rejected a relative path. Configuration now uses an absolute temporary path.

Confirmation: [Windows, Linux and all eight publication outputs passed](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47196522306).
Commits `513efd8` and `091193d` separate migration from local evidence.
Commit `3653909` fixes artifact upload. Version marker: `v0.4.0a1`.


## README review — seven-section checklist

The documentation agent revised `README.md` and `README.en.md` after the maintainer confirmed the checklist.
Mission, licence, scope, preview, features, requirements and quick start are present.
Status, limits and participation links complete the entry point.
Published manual links replace the former statement that outputs stayed outside Git.
The lasting checklist and illustrated tutorial were updated in both languages.

Exact README commands were run: Python 3.13.6, GNU APMG 0.4.0a1 and scan/report help.
French and English examples match.
Automatic link and translation checks pass, with no long-sentence candidates.
The new SVG is an explanatory diagram; its XML is well formed.
No additional timed, beginner or graphical trial is claimed.
Program, DITA sources and generated manuals remain unchanged.
