# Component: Text recognition

[Français](README.md)

**Status in 0.3.0a3:** Experimental. A test chart and three HEIC derivatives were processed with PaddleOCR on the processor.

| Item | Reference |
| --- | --- |
| Actual code | `photosemantique/phase2.py` |
| Input | Checked derivative; local `PP-OCRv5_mobile_det` and `latin_PP-OCRv5_mobile_rec` models. |
| Output | Suggested text, polygons and raw scores in JSONL. |

OCR means optical character recognition. A raw score does not confirm text.

JSONL contains one JSON record per line. Private results remain outside Git.
Originals remain unchanged.

Read the [operation guide](../../docs/tutorial/phase-2.en.md), [actual contracts](../../docs/architecture/contracts.en.md) and [overview](../../docs/architecture/overview.en.md).
