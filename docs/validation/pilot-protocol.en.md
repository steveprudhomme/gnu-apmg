# Private validation protocol

[Français](pilot-protocol.md)

A pilot is a limited trial before wider use.
The target is 100 to 200 private photos selected to cover different situations.
Keep photos and results outside Git.

## Prepare the corpus

1. Select copies with varied formats and difficulties.

   Expected result: formats, clear or blurred text, absent metadata and Unicode names are represented when available.

2. Independently record files and fingerprints before the trial.

   Expected result: a private list supports coverage and integrity checks.

3. Record tool and model versions.

   Expected result: trial conditions are traceable.

The [run procedure](pilot-runbook.en.md) gives practical conditions.
A SHA-256 fingerprint is calculated from file contents.
An exact duplicate shares those contents; visual similarity is insufficient.

## Inventory criteria

| Check | Expected result |
| --- | --- |
| Coverage | Every eligible file appears or has an explained error |
| Integrity | No before-and-after fingerprint difference |
| Exact copies | Copies introduced for testing are recognized |
| Metadata | Checked values match direct ExifTool reading |
| Errors and recovery | No silent failure; interruptions are described |

## Evaluate analyses

Human references remain separate from predictions.
The [evaluation procedure](../tutorial/evaluation-search.en.md) calculates object precision, recall and F1.
It calculates CER and WER, character and word error rates, for recognized text.
Descriptions receive human judgments about adequacy and invented assertions.

References without predictions are counted separately and excluded from scores.
Photos without observations are outside the evaluation corpus.
No acceptable threshold or accuracy percentage should be invented.
Duration, memory and failures must remain separate from quality measurements.
Network-disabled testing and privacy review remain evidence to record for each relevant trial.

## Recorded state

Inventory processed 200 copies, including 100 HEIC, without errors or changed fingerprints.
Phase 2 prepared 10 HEIC files and analysed 3 derivatives; two vision responses were accepted.
The evaluation corpus contains 54 observations across 3 photos, without completed human references.
The [review record](../redaction/audit.en.md) gives the latest test results and remaining limits.
These results establish neither general accuracy nor visual digiKam compatibility.
