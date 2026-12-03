# Review a page and produce the manual

[Lire le tutoriel de révision français](review-tutorial.md) · [Open the writing rules](README.en.md)

## Understand the workflow

![Two languages feed the DITA manual, then LaTeX sources and checked PDFs.](../images/documentation-paths.svg)

The diagram separates writing from verification.
DITA topics organize the manual.
LaTeX describes its printed layout.
Markdown guides remain readable on GitHub.
These sources are maintained together; no automatic conversion from Markdown is claimed.

## Review an active page

1. Open both language versions of the page.
2. State the reader's task in the title.
3. Explain necessary technical terms.
4. Give one action per step.
5. State the expected result.
6. Compare commands and units in both languages.
7. Describe the useful information in images.
8. Run `python scripts/check_documentation.py`.

Expected result: no missing translation and no broken local link.
A long-sentence warning requires review, not automatic deletion.

## Review a README

1. State the mission in one or two sentences.
2. State no-cost use, open-source status and licence.
3. Give a clearly labelled output example.
4. Separate available features from planned features.
5. State requirements and development status.
6. Add a quick start with a checkable result.
7. Link guides and ways to contribute.

Expected result: the reader quickly finds whether the project meets their need.
The 30-second target is not a completed measurement.

## Check DITA sources

DITA is a topic-based documentation format.
A map organizes French and English topics.
A task contains actions and checkable results.
A reference describes options.
An explanation describes the reasons for a choice.

1. Edit matching topics in `docs/dita/fr-CA/` and `docs/dita/en-CA/`.
2. Run `python scripts/validate_dita.py`.
3. Run DTD validation with the [prepared local grammars](audit.en.md#repeat-checks).

Expected result: links, content reuse and DITA structures are valid.
Validation does not judge the clarity of explanations.

## Produce both PDFs

The workstation has XeLaTeX in TeX Live 2026.
No new global TeX tool was installed for this trial.

1. Open PowerShell in the repository directory.
2. Run compilation:

```powershell
& .\scripts\Build-ManualPdf.ps1 -Python '.\.venv-phase2\Scripts\python.exe'
```

3. Open the [French PDF](../../output/pdf/gnu-apmg-manual-fr.pdf).
4. Open the [English PDF](../../output/pdf/gnu-apmg-manual-en.pdf).
5. Check tables, commands, characters and page numbers.

Expected result: two manuals with contents and cross-topic links.
The script writes sources in `docs/manual/latex/`.
It compiles twice to resolve contents and links.
Command execution from TeX is disabled.
The [source and PDF manifest](../../output/pdf/manifest.json) helps detect stale output.

The exporter handles DITA elements used by this manual.
It is not a general DITA processor.
Unsupported elements produce an explicit refusal.
The PDFs are not PDF/UA-certified.

## Keep an honest record

1. Record completed checks in the [review record](audit.en.md).
2. Leave unperformed trials open.
3. Record the changes in a separate commit.

Expected result: the next reader can distinguish facts, targets and limits.
