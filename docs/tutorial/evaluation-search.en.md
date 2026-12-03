# Evaluate suggestions and search words

[Français](evaluation-recherche.md)

This guide uses GNU APMG 0.3.0a3 and the existing Phase 2 environment.
A human reference describes what a person checked in the image.
It remains separate from model suggestions and keyword decisions.
Commands use PowerShell from the root. Paths are fictional and identical in both languages.
Keep all outputs private, outside Git and input folders.

![The same observations feed evaluation and search separately.](../images/evaluation-search.svg)

## Prepare references

1. Define existing analysis files.

   ```powershell
   $analyses = @('D:\EtatPrive\analyses\vision.jsonl', 'D:\EtatPrive\analyses\ocr.jsonl')
   ```

   Expected result: `$analyses` identifies your JSONL files, with one JSON record per line.

2. Create the reference file.

   ```powershell
   & .\scripts\Invoke-AnalysisTools.ps1 -Action PrepareEvaluation -ObservationFiles $analyses -Output 'D:\EtatPrive\annotations\references.json'
   ```

   Expected result: each represented photo has unannotated fields (`null`).

3. Create the local page.

   ```powershell
   & .\scripts\Invoke-AnalysisTools.ps1 -Action EvaluationPage -ObservationFiles $analyses -References 'D:\EtatPrive\annotations\references.json' -Output 'D:\EtatPrive\page-001\index.html'
   ```

   Expected result: a new private page exists; initial references remain unchanged.

The `-PreparedDirectories` option adds optional previews from Phase 2 derivatives.
The manifest and PNG fingerprint are checked; previews are limited to 25 Mo.
A page without previews requires separate inspection of the private photo.
A photo without observations is outside this corpus.
Conflicting runs for one photo are rejected.

## Annotate in the page

![Review checkboxes distinguish verified absence from an unannotated field.](../images/evaluation-form.svg)

1. Open `index.html` in your browser.

   Expected result: the page displays photos represented in the analyses.

2. Enter your name or pseudonym in “Annotateur / Annotator”.

   Expected result: `annotation_actor` contains a declared identity, without authentication.

3. Examine the relevant private photo.

   Expected result: you have a visual reference for your judgment.

4. Enter one expected object label per line.

   Expected result: for example, `planeur` and `arbre` occupy two separate lines.

5. Select “Objets relus / Objects reviewed” after inspection.

   Expected result: an empty list now means verified absence (`[]`).

6. Transcribe text in JSONL observation order.

   Expected result: reference text can be compared with suggested text.

7. Select “Texte relu / Text reviewed” after inspection.

   Expected result: an empty field means verified absence (`""`).

8. Evaluate the description in its section, if available.

   Expected result: adequacy and invented assertions each have an explicit judgment.

9. Choose “Exporter les références / Export references”.

   Expected result: the browser downloads a JSON file; no automatic saving occurs.

10. Keep the download at `D:\EtatPrive\annotations\references-reviewed.json`.

    Expected result: reviewed references have a name distinct from the initial template.

An unchecked box exports `null`, even when text was entered.
Do not close the page before exporting: no draft is retained.
Do not change identifiers or the corpus fingerprint.

## Calculate measurements

1. Run scoring with reviewed references.

   ```powershell
   & .\scripts\Invoke-AnalysisTools.ps1 -Action Score -ObservationFiles $analyses -References 'D:\EtatPrive\annotations\references-reviewed.json' -Output 'D:\EtatPrive\rapports\evaluation-001.json'
   ```

   Expected result: a new private report contains measurements and their coverage.

Keep the report outside analysis and reference folders.
An existing output is rejected.

| Measurement | Meaning and limit |
| --- | --- |
| Object precision | Share of suggested objects that match references |
| Object recall | Share of expected objects found in suggestions |
| F1 | Combination of precision and recall, calculated from corpus totals |
| CER | Edit distance divided by the number of reference characters |
| WER | Edit distance divided by the number of reference words |
| Descriptions | Proportions of human judgments about adequacy and invented assertions |
| Coverage | Evaluated photos and references without an available prediction |

Objects are compared after normalizing Unicode characters, spaces and case.
No synonym or translation is added automatically.
Text keeps case and accents after Unicode and space normalization.
CER and WER can exceed 1. A zero denominator gives `null`, even when insertions are counted.
References without predictions are reported separately and excluded from scores.
An empty OCR output cannot distinguish absent text, failure or an operation that never ran.
The report therefore does not measure full coverage of the 200-photo pilot.

## Search suggestions

1. Build a new private index.

   ```powershell
   & .\scripts\Invoke-AnalysisTools.ps1 -Action BuildSearch -ObservationFiles $analyses -Output 'D:\EtatPrive\index-001'
   ```

   Expected result: `search.sqlite` and `sources.json` appear.

2. Search for a word.

   ```powershell
   & .\scripts\Invoke-AnalysisTools.ps1 -Action Search -Index 'D:\EtatPrive\index-001' -Query 'planeur' -Kind object -Limit 20
   ```

   Expected result: available matches keep their `suggested` status and provenance.

FTS5 is SQLite's text search engine.
All query words are searched together; operators are not executed as instructions.
Limits are 1 to 12 terms, 500 characters and 100 results.
Possible types are `object`, `description` and `text`.
BM25 ranking indicates text relevance, not confidence.
Search uses no vectors, translation or synonyms. Validated decisions and XMP are not indexed.
A new set of analyses requires a new index; automatic synchronization is unavailable.

## Results and troubleshooting

The recorded corpus has five JSONL files, 54 observations and three photos, without completed human evaluation annotations.
Real measurements remain `null`. Known tests use fictional examples, including F1 = 0,5 and CER = 1/6.
The [review record](../redaction/audit.en.md) gives the latest test results and remaining limits.
Interactions were tested in a simulated browser; visual and accessibility checks remain open.

| Symptom | Action | Result to check |
| --- | --- | --- |
| Measurements are `null` | Check which fields were actually reviewed. | Unannotated fields remain distinct from verified absences. |
| Changed source | Prepare a new coherent corpus. | Fingerprints match the inputs used. |
| FTS5 absent | Use a SQLite installation with FTS5. | Index creation succeeds without downloading an extension. |
| No result | Check the word and filter. | The query targets actual suggested text. |

Read [help by symptom](../manual/troubleshooting.en.md) and the [contract reference](../architecture/contracts.en.md).
