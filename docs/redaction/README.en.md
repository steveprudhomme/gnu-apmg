# Write clear help for GNU APMG

[Lire le guide de rédaction français](README.md) · [Open the manual](../manual/README.en.md)

## Help the reader complete a task

The documentation targets readers at the start of secondary school.
Readers must be able to find an action, understand it and check its result.
These rules cover the manual, READMEs, technical guides and release notes.
They also cover GitHub forms, error messages and tool help.

1. State the reader's task in the title.
2. Explain each technical term when it first appears.
3. Number actions in their execution order.
4. Give one action per step.
5. Put each condition before its action.
6. State a result that the reader can check.
7. Update French and English together.
8. Compare examples, paths, units and results in both languages.

Expected result: the reader can explain what the procedure changed.

## Use short sentences and stable words

Target at most 20 words per procedural sentence.
Target at most 25 words per explanatory sentence.
Keep commands exact, even when they are long.
Explain their purpose in a short sentence.
Sentence length alone does not prove reading level.

| Stable term | Simple meaning |
| --- | --- |
| Original photo | Starting file. Analysis does not change it. |
| Working copy | New file used for a test. |
| Metadata | Information that describes a photo. |
| SHA-256 hash | Code calculated from a file to check whether its bytes changed. |
| Suggestion | Automatic result that awaits a human decision. |
| Human decision | Explicit choice recorded by a person. |
| XMP sidecar | File stored with a copy to keep its annotations. |
| Human reference | Checked answer used to measure an error. |
| Index | Organized copy of text for fast retrieval. |

Use **open** for a page or menu.
Use **choose** for an option and **check** for a checkbox.
Use the displayed label, such as **Exporter les références / Export references**.
Do not translate command names or JSON keys.
JSON is a structured text format used by the tools.

## Organize pages around reader needs

The manual follows [Diátaxis, a documentation organization method](https://diataxis.fr/start-here/).

| Reader need | Page type |
| --- | --- |
| Learn by completing a first example | Tutorial |
| Complete a specific task | How-to guide |
| Check an option or format | Reference |
| Understand a decision or mechanism | Explanation |
| Resolve an observed problem | Symptom-based troubleshooting |

## Make content accessible

The target is [WCAG 2.2 Level AA](https://www.w3.org/TR/WCAG22/).
The project adds [AAA reading criterion 3.1.5](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html).
Add a plain-language explanation for complex passages.
Describe useful diagrams in text as well.

1. Use headings that describe their content.
2. Give links meaningful names without relying on nearby text.
3. Describe the useful information in each image.
4. Check commands with a keyboard.
5. Check text and control contrast.
6. Check the page on a narrow screen.
7. Ask a beginner to follow a procedure.
8. Record the observed result and difficulties.

Automatic checks do not replace these trials.
Unperformed trials remain **pending** in the [review record](audit.en.md).

## Sources and limits

These rules adapt the [GNU Rebuild The Sky writing guide](https://github.com/steveprudhomme/GNU-Rebuild-the-sky/blob/main/docs/redaction/README.md).
The consulted file has identifier `94aaf6b222680e3a252a071ea707773234305df2`.

| Reference | Use in GNU APMG |
| --- | --- |
| [CAN-ASC-3.1:2025 plain language](https://accessibilite.canada.ca/normes-et-guides-techniques/base-de-donnees-des-normes-et-des-guides-techniques/can-asc-312025-langage-clair?mode=full-html) | Help readers find, understand and use information. |
| [Québec school programs](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/programme-formation-ecole-quebecoise) | Adapt explanations to early secondary education. |
| [Simple French independent project](https://github.com/quantumsheep/simple-french) | Practical reference; not a claimed standards authority. |
| [ASD-STE100 Issue 9](https://www.asd-ste100.org/STE_downloads.html) | English writing reference; complete dictionary checking is not performed. |
| [ISO/IEC/IEEE 26514:2022](https://www.iso.org/standard/77451.html) | Manual content target; formal verification remains open. |

The supplied kit contains an inventory, links and a script.
It does not contain the full publications.
Its script was not run during this review.
Publisher texts are not redistributed.
Free access does not automatically permit copying.

The full ISO text was not consulted.
Full WCAG, STE or ISO conformity is not claimed.
[Recorded exceptions](exceptions.en.md) protect licences, archives and official data.


## Apply scaled presentation to READMEs

The first screen targets understanding within 30 seconds.
State the mission in one or two sentences.
State scope, no-cost use, open-source status and the exact licence.
Then show an example, requirements and a quick start.
Label planned features and state development limits.
Link contribution rules, conduct rules, changes and the real issue tracker.
The target requires a reader trial; sentence counts do not measure reading time.


The following checklist is required for the project entry-point READMEs.
It follows the seven sections requested by the maintainer.

| Section | Content to check |
| --- | --- |
| Title and mission | Clear name, tagline, one- or two-sentence mission, explicit scope and exclusions. |
| No-cost use and licence | Free software, open source and no-cost use in the header; exact licence and `COPYING` link. |
| Preview | Described illustration and actual command output, as appropriate for the tool. |
| Features and requirements | Lists of current and planned features; versions, systems and known hardware requirements. |
| Quick start | Reusable minimal example; short installation or link to `INSTALL.en.md`. |
| Status | Maturity, actual release schedule and known limits. |
| Resources | Links to contribution, conduct, changes and available communication channels. |

First help visitors understand the project and choose an initial trial.
Keep detailed pilot results in specialized guides.
Do not turn a planned feature into a permanent exclusion.
If hardware minimums are unknown, state that instead of inventing values.
After revision, compare examples and expected results in both languages.
The [illustrated tutorial](review-tutorial.en.md#review-the-project-entry-point) describes this review.

## Maintain DITA and printed outputs

Use [OASIS DITA 1.3](https://docs.oasis-open.org/dita/dita/v1.3/os/part1-base/dita-v1.3-os-part1-base.html) maps and topics for the manual.
Update matching French and English topics together.
Validate against official grammars before publication.
Regenerate PDF, HTML5, man and Info from DITA maps after source changes.
The [build tutorial](review-tutorial.en.md) explains publication tools and their limits.

Essential SVG descriptions stay in DITA topics, so they remain readable in Info and man.
Keep topic, reuse and command identifiers stable in both languages.
