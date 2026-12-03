# Evaluation and local search — 0.3.0a2

[Guide français](evaluation-recherche.md) · [Changes](../../CHANGELOG.md)

## 1. Plan and evidence boundaries

Planning commit `269929e` precedes milestone Q implementation; `fcc13c2` adds bilingual documentation and versioning. Inputs are existing Phase 2 JSONL files, checked against their schema. No photos or models are processed again. Outputs must be new and private, outside input directories and Git.

![Separate evaluation and retrieval workflows](../images/evaluation-search.svg)

This is a synthetic diagram, not a screenshot or a private photograph.

## 2. Human references

From PowerShell at the repository root, adapt these fictional paths:

```powershell
$analyses = @('D:\PrivateState\analysis\vision.jsonl', 'D:\PrivateState\analysis\ocr.jsonl')
& .\scripts\Invoke-AnalysisTools.ps1 -Action PrepareEvaluation `
  -ObservationFiles $analyses -Output 'D:\PrivateState\annotations\references.json'
```

The JSON template has one entry per photo represented in the supplied observations, identified by SHA-256. Set `annotation_actor` to the annotator's declared name/pseudonym; this is not authentication. Inspect the private photo, then fill in:

| Field | Human reference |
| --- | --- |
| `objects` | Expected object labels, such as `["planeur", "arbre"]`; `[]` means verified absence. |
| `ocr_text` | Verified transcription in JSONL reading order; `""` means verified absence. |
| `description_adequate` | `true` or `false` after examining the generated description and image. |
| `description_hallucination` | `true` for an invented visual assertion; otherwise `false`. |

**`null` always means unannotated.** Predictions are never copied into the reference template. Do not change photo identifiers, cohort membership or corpus digest. Evaluate different runs separately: conflicting provenance for one photo and multiple descriptions are refused.

## 3. Score and interpret

```powershell
& .\scripts\Invoke-AnalysisTools.ps1 -Action Score -ObservationFiles $analyses `
  -References 'D:\PrivateState\annotations\references.json' `
  -Output 'D:\PrivateState\reports\evaluation-001.json'
```

The output must be outside both annotation and observation directories; existing reports are never overwritten.

- Objects: micro precision, recall and F1, plus per-label true/false positives and false negatives. Labels use NFC Unicode, collapsed whitespace and case folding. No synonyms, translations or automatic conceptual equivalence.
- OCR: Levenshtein character/word edit counts, corpus CER and WER. NFC and collapsed whitespace; case and accents preserved. JSONL observation order is used without inventing a spatial reading order. CER/WER may exceed 1. Zero denominators yield `null`; insertions are still counted.
- Descriptions: human adequacy and hallucination rates, with separate rated counts. An unrated description is never counted as correct.
- Coverage: evaluated and missing-prediction counts are separate. Missing predictions are excluded from quality scores, which can favor successful cases; inspect the counts before drawing conclusions.

Limits: empty OCR output has no observation and cannot be distinguished from failed/not-run OCR. Photos with no observations are outside the cohort. This is not a full 200-photo pipeline coverage measurement. No OCR box-detection, geocoding or face metrics. Input and edit-distance computation limits bound processing cost. Scoring changes neither keyword decisions nor metadata validity.

## 4. Search observations

```powershell
& .\scripts\Invoke-AnalysisTools.ps1 -Action BuildSearch -ObservationFiles $analyses `
  -Output 'D:\PrivateState\index-001'
& .\scripts\Invoke-AnalysisTools.ps1 -Action Search -Index 'D:\PrivateState\index-001' `
  -Query 'planeur' -Kind object -Limit 20
```

The private index contains `search.sqlite` and `sources.json`, including source hashes. Queries open the database read-only. All entered words are required together; SQL/FTS operators and punctuation never become executable syntax. Queries allow 1–12 terms, at most 500 characters, and 1–100 results. Optional type filters: `object`, `description`, `text`.

Each hit preserves photo/observation IDs, kind, literal, `suggested` status, tool, version and model digest. BM25 rank is not confidence. The Unicode tokenizer in [SQLite FTS5](https://www.sqlite.org/fts5.html) allows `ecole` to match `école`. This remains word search, without vectors, translation or synonym understanding. Human keyword decisions and XMP are not indexed. Build a new index for changed observations; there is no automatic synchronization.

The index may contain personal text and must remain private. No Web server, remote service, face recognition or download is started. Do not open databases from untrusted sources.

## 5. Verification

Tests use synthetic observations and known results: F1 0.5, one substitution in `C-FABC`, missing annotations, changed-source refusal, incompatible runs, private-output guards, accent handling and unchanged search database bytes. These scores are not measurements of your photos. Actual milestone results are recorded in [ROADMAP.md](../../ROADMAP.md).


## 6. Offline annotation page — 0.3.0a2

Prior planning commit: `c518af1`. The page works offline and never auto-saves.

![Annotation controls: synthetic example](../images/evaluation-form.svg)

This illustration explains the controls; it is not a screenshot.

```powershell
& .\scripts\Invoke-AnalysisTools.ps1 -Action EvaluationPage -ObservationFiles $analyses `
  -References 'D:\PrivateState\annotations\references.json' `
  -Output 'D:\PrivateState\page-001\index.html'
```

Optional `-PreparedDirectories` accepts Phase 2 derivative directories. Manifests and PNG hashes are checked, photos matched by SHA-256, and total previews limited to 25 MB. Images are embedded in the private page: never publish it. Initial references remain unchanged. Previews are 8-bit working derivatives without guaranteed HDR fidelity.

Open `index.html`, inspect each preview, enter the annotator, and check “objects reviewed” or “text reviewed” only after examination. A checked box with empty text means verified absence; an unchecked box exports `null` even if text was typed. Use one object label per line. Model descriptions start collapsed to reduce annotation bias; expand them to rate adequacy and hallucinations. Missing descriptions disable these ratings.

Click “Export references”, verify the downloaded file, then copy it under a new name into the private annotation directory, such as `references-reviewed.json`. Export before closing: no draft is retained and no existing file is changed. Run `Score` using that private copy and a sibling reports directory. Exported annotations are not XMP export decisions.

Local tests cover unannotated/verified-empty states, required annotator when a field is rated, editing, export, fake script text, and successful synthetic-export scoring. These are simulated DOM interactions with jsdom installed outside the repository, not actual visual browser, real download or complete accessibility verification.

Existing pilot integration: five JSONL files, 54 observations, three photos; blank references, private index and a page with three previews created. Retrieval and unchanged sources verified. Quality metrics remain `null`; models were not rerun. The first milestone passed [Windows/Linux GitHub checks](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47161961699).

0.3.0a2 delivery: 73 local tests (71 passed, 2 skipped), [Windows/Linux CI passed](https://github.com/steveprudhomme/gnu-apmg/actions/runs/47163342087), development wheel built offline and contents verified. Git pre-release tags only; no signed binary release.
