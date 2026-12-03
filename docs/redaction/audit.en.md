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

Read the [review tutorial](review-tutorial.en.md) for the DITA to LaTeX and PDF workflow.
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
