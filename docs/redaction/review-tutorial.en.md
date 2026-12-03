# Review a page and produce the manual

[Lire le tutoriel de révision français](review-tutorial.md) · [Open the writing rules](README.en.md)

## Understand the workflow

![Two languages feed DITA, then PDF, HTML5, man and Info. Checks follow publication.](../images/documentation-paths.svg)

The diagram separates writing from verification.
DITA topics organize the manual.
DITA-OT and Apache FOP compose PDF. Texinfo and roff carry text publications.
Markdown guides remain readable on GitHub.
These sources are maintained together; no automatic conversion from Markdown is claimed.

## Review an active page

1. Open both language versions of the page.

   Expected result: both versions are available for comparison.

2. State the reader's task in the title.

   Expected result: the title names a task.

3. Explain necessary technical terms.

   Expected result: necessary terms have an explanation.

4. Give one action per step.

   Expected result: each step requests one action.

5. State the expected result.

   Expected result: the reader can recognize success.

6. Compare commands and units in both languages.

   Expected result: examples and units match.

7. Describe the useful information in images.

   Expected result: image meaning remains available in text.

8. Run `python scripts/check_documentation.py`.

   Expected result: the report lists errors and warnings.


Expected result: no missing translation and no broken local link.
A long-sentence warning requires review, not automatic deletion.

## Review a README

1. State the mission in one or two sentences.

   Expected result: the mission appears first.

2. State no-cost use, open-source status and licence.

   Expected result: cost and licence are explicit.

3. Give a clearly labelled output example.

   Expected result: a fictional output is recognizable.

4. Separate available features from planned features.

   Expected result: planned features are labelled.

5. State requirements and development status.

   Expected result: the reader knows requirements and status.

6. Add a quick start with a checkable result.

   Expected result: the first trial has an observable result.

7. Link guides and ways to contribute.

   Expected result: participation links are present.


Expected result: the reader quickly finds whether the project meets their need.
The 30-second target is not a completed measurement.

## Check DITA sources

DITA is a topic-based documentation format.
A map organizes French and English topics.
A task contains actions and checkable results.
A reference describes options.
An explanation describes the reasons for a choice.

1. Edit matching topics in `docs/dita/fr-CA/` and `docs/dita/en-CA/`.

   Expected result: both topics describe the same behaviour.

2. Run `python scripts/validate_dita.py`.

   Expected result: links and bilingual examples are checked.

3. Run DTD validation with the [prepared local grammars](audit.en.md#repeat-checks).

   Expected result: the DTD validation result is available.


Expected result: links, content reuse and DITA structures are valid.
Vali
## Understand publication tools

| Term | Meaning |
| --- | --- |
| SVG | Image described by shapes and text, without requiring a photo. |
| DTD | Grammar that defines allowed XML elements. |
| DITA-OT | Tool that transforms DITA topics into publications. |
| Apache FOP | Tool that composes PDF pages. |
| Texinfo | Source format compiled into the GNU Info manual. |
| roff | Text format composed for terminal man pages. |

## Choose where to change content

| Change | Source |
| --- | --- |
| Task, result, explanation or link | Topic in `docs/dita/fr-CA/` and its `en-CA/` partner |
| Reading order or new task | Both `docs/dita/manual.*.ditamap` maps |
| Command, option or example | Stable section in both `commands.dita` files |
| Reused instruction | The `conref` target, such as `privacy/private-output` |
| Illustration and description | SVG in `docs/dita/images/`, alternative text and paragraph in the topic |
| Text conversion | `scripts/dita_text_formats.py` and its tests |
| GitHub presentation or guide | Both matching Markdown pages |

Manual editorial content stays in DITA.
Generated publications are not sources to edit.
The pipeline and caption, previously added by the LaTeX exporter, are in `overview.dita`.

## Illustrate a procedure

1. Create an SVG with fictional data.

   Expected result: no private data appears in the SVG.

2. Add a `fig` element to the DITA topic.

   Expected result: the topic contains a figure location.

3. Give the figure a title.

   Expected result: the figure announces its content.

4. Add an image with a useful `alt` element.

   Expected result: essential meaning remains available without images.

5. Describe essential information in an adjacent paragraph.

   Expected result: the workflow is explained in text.

6. Translate the alternative text and paragraph.

   Expected result: both languages describe the same information.


Expected result: the procedure remains understandable without displaying the image.
`review.dita#review/review-procedure` shows a fictional review example.
Its paragraph explains that only importing stores decisions.
Links and essential text remain available in Texinfo and roff.

## Build all four formats

The following commands and paths form the 0.4.0a1 migration contract.
The integrator verifies actual execution before publication.
The historical `Build-ManualPdf.ps1` name remains the entry point for all four formats.

Requirements: Python 3.12 or later, DITA-OT 4.4.2, Java 17 or later and GNU Texinfo.
The PDF2 transformation uses Apache FOP; HTML5 uses the corresponding DITA-OT transformation.
GNU Texinfo compiles `.texi` into `.info` with `makeinfo` or `texi2any --info`.
No LaTeX tool is required.
On Windows, Java, DITA-OT and Texinfo can run in Ubuntu through WSL.
WSL runs Linux tools on Windows.
Local locations are discovered or supplied through a JSON configuration outside Git.
Info and man readers, with groff, support separate checks.

1. Open PowerShell at the repository root.

   Expected result: the current directory contains project scripts.

2. Run publication:

   Expected result: outputs or a diagnostic are available.


```powershell
& .\scripts\Build-ManualPdf.ps1 -Python '.\.venv-phase2\Scripts\python.exe' -OutputDirectory '..\publication-manuels\0.4.0a1-final-checked'
```

3. Open `../publication-manuels/0.4.0a1-final-checked/` relative to the repository root.

   Expected result: the version directory is accessible.

4. Examine each language's outputs.

   Expected result: four formats are identifiable for each language.


Expected result: `fr-CA/{pdf,html5,man,info}` and `en-CA/{pdf,html5,man,info}`.
Texinfo sources are retained in `info/gnu-apmg.texi`.
Man pages have stable ASCII names, such as `gnu-apmg-phase2-prepare.1`.
Texinfo compiles `gnu-apmg-fr.info` and `gnu-apmg-en.info`; they are never written by hand.

To isolate French text conversion:

```powershell
python scripts/dita_text_formats.py --source docs/dita --map manual.fr-CA.ditamap --output '..\publication-manuels\0.4.0a1-final-checked\fr-CA' --version 0.4.0a1
```

This command produces `.texi` and `.1`; the publisher compiles Info.
The API returns `{'texi': Path, 'man_pages': list[Path]}`.
Its `output` parameter denotes one language directory.
A relative map path is resolved from `dita_root`.

## Check publications

1. Run generator tests.

   Expected result: a clear test success or failure is available.


```powershell
python -m unittest discover -s tests -p test_dita_text_formats.py
```

2. Check characters, figures, tables and commands in the FOP PDF.

   Expected result: readable elements and observed defects are recorded.

3. Follow local links from the HTML5 entry point.

   Expected result: expected pages are accessible.

4. Open a page from each command family with man.

   Expected result: expected commands are readable.

5. Browse menus and cross-references in GNU Info.

   Expected result: menus and cross-references are observed.

6. Record each observed check in the review record.

   Expected result: the record separates facts from unperformed trials.


Expected result: each format is readable and links lead to the expected content.
These steps describe checks to perform; they do not claim successful results.
Legacy LaTeX sources and exporter are removed after FOP PDF verification.
DTD validation proves neither accessibility, PDF/UA conformity nor beginner understanding.

plicit refusal.
The PDFs are not PDF/UA-certified.

## Keep an honest record

1. Record completed checks in the [review record](audit.en.md).

   Expected result: the record describes actual observations.

2. Leave unperformed trials open.

   Expected result: missing checks remain visible.

3. Record the changes in a separate commit.

   Expected result: the documentation change can be reviewed separately.


Expected result: the next reader can distinguish facts, targets and limits.


## Reader checks and publication archive

The reader check uses Emacs, man, groff and the Python `pypdf` library.
It is separate from the build command.
These tools support verification; they are not required to read the PDFs.

```powershell
python scripts/check_manual_readers.py '..\publication-manuels\0.4.0a1-final-checked' --emacs 'C:\Program Files\Emacs\emacs-30.2\bin\emacs.exe' --wsl-distro Ubuntu
```

Expected result: `verification.json` records PDF links and actual reader navigation.
Visual review of PDF pages remains a separate human step.
The HTML check uses the Emacs EWW text browser.
It does not check contrast or narrow-screen display.

To prepare public files after verification:

```powershell
python scripts/manual_artifacts.py --publication '..\publication-manuels\0.4.0a1-final-checked' --write
```

Expected result: `output/manual/gnu-apmg-manuals-0.4.0a1.zip` contains the eight outputs and notices.
PDFs are also copied into `output/pdf/`.
Logs, caches and work directories stay outside this archive.
HTML style sheets retain their Apache-2.0 licence and original notices.


## Review the project entry point

![Understand the mission and licence, see a result, then choose a first trial and the guides.](../images/readme-reading-path.svg)

This diagram shows a reading order; it does not represent a tested interface.
The review follows the maintainer checklist assigned to the documentation agent.

1. Check the name, mission and scope at the top of the README.

   Expected result: readers understand the software purpose and limits.

2. Check no-cost use and the link to the exact licence.

   Expected result: `COPYING` is accessible from the header.

3. Compare the example with actual software output.

   Expected result: `GNU APMG 0.4.0a1` matches the checked version command.

4. Distinguish current, experimental and planned features.

   Expected result: future features do not appear to be available now.

5. Check requirements and the installation link.

   Expected result: readers can prepare a first trial without invented hardware minimums.

6. Check status, limits and participation links.

   Expected result: links lead to existing documents and channels.

7. Compare the French README with the English README.

   Expected result: matching commands, version and expected results.

The review record and link checks document this revision.
The 30-second understanding target still needs measurement with a beginner reader.
This documentation change does not modify the program or DITA manual sources.
