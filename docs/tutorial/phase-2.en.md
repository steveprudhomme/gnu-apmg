# Prepare an image and obtain suggestions

[Français](phase-2.md)

Phase 2 is experimental in GNU APMG 0.3.0a3.
Vision suggests a description and objects. Optical character recognition (OCR) suggests text.
No suggestion is confirmed automatically.

Prerequisites: [Phase 2 installation](../../INSTALL.en.md), local models and a private image copy.
Commands use PowerShell from the project root. Paths are fictional.

![A copy produces a derivative, then separate visual and text suggestions.](../images/phase2-pipeline.svg)

## Analyse a copy

1. Run analysis in a new private folder.

   ```powershell
   & .\scripts\Invoke-Phase2.ps1 -SourceFile 'D:\Photos\essai.heic' -OutputDirectory 'D:\EtatPrive\essai-001' -Vision -Ocr
   ```

   Expected result: `prepared`, `vision.jsonl` and `ocr.jsonl` appear if each operation succeeds.

2. Check the summary from each operation.

   Expected result: each finished step reports `completed`; an error remains a failure to inspect.

3. Keep the produced files in that private folder.

   Expected result: no photo or analysis appears in Git.

Without `-Vision -Ocr`, the script only prepares the image.
An OCR run without text can produce an empty file. This does not prove that no visible text exists.
An existing output folder is rejected. A new attempt requires a new folder.

## Understand the derivative

The derivative is a working image: `prepared/image.png`, accompanied by `manifest.json`.
Preparation applies orientation and reduces the longest edge to 1 600 pixels by default.
It creates an 8-bit RGB PNG without reinserting source metadata.
Available profiles are converted to sRGB, a common colour space.
Without a profile, the manifest records the sRGB assumption.

Only the primary HEIF image is processed. Images above 50 million pixels are rejected.
HDR fidelity and secondary images are not guaranteed.
The manifest records parameters and SHA-256 fingerprints calculated from the files.

## Understand models

Vision uses the local `qwen3-vl:8b` model through Ollama at `127.0.0.1:11434`.
The program requires vision capability and a stable model fingerprint.
It does not download a model during analysis.
OCR uses `PP-OCRv5_mobile_det` and `latin_PP-OCRv5_mobile_rec` in local folders.
Recorded trials use the processor and disable oneDNN to work around an observed error.
The Python connection block during OCR is not a system firewall.

Suggestions follow the [Phase 2 schema](../../photosemantique/schemas/phase2-observation.schema.json).
Their status remains `suggested`. Confidence is `null` because it is not calibrated.
Raw OCR scores are not reliable probabilities of accuracy.

## Recorded results

| Trial | Result |
| --- | --- |
| HEIC preparation | 10 derivatives out of 10; unchanged source fingerprints |
| OCR of three HEIC derivatives | 37 suggestions to review |
| Vision of three HEIC derivatives | 2 accepted responses; 1 incomplete response rejected |
| Accepted vision durations | 30,25 s and 16,43 s |
| Observed total GPU memory peak | 8 693 MiB; other applications included |

These results do not establish general quality. The small sample cannot provide a reliable duration percentile.
Historical test records are in the [roadmap](../../ROADMAP.md).

## Troubleshoot

| Symptom | Action | Result to check |
| --- | --- | --- |
| Phase 2 Python missing | Follow setup in the installation guide. | `.venv-phase2` is available. |
| Model missing or rejected | Check the selected local model. | Its name and vision capability match. |
| `incomplete_response` | Keep this trial as a failure. | No truncated observation is accepted. |
| Changed derivative | Prepare a new folder from the source copy. | Manifest fingerprints match. |

Continue with [keyword review](revue-mots-cles.en.md) or [human evaluation](evaluation-search.en.md).
Geocoding, faces and vector search remain unavailable.
