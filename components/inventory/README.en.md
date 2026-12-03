# Component: Inventory

[Français](README.md)

**Status in 0.3.0a3:** Implemented. The recorded pilot covers 200 copies, including 100 HEIC, without errors or changed fingerprints.

| Item | Reference |
| --- | --- |
| Actual code | `photosemantique/inventory.py`, `exiftool.py`, `storage.py` |
| Input | Read-only photo folder; optional local ExifTool. |
| Output | SQLite database and optional JSONL manifest. |

A known extension does not validate an image. Detected duplicates are exact copies, not visual similarities.

JSONL contains one JSON record per line. Private results remain outside Git.
Originals remain unchanged.

Read the [operation guide](../../docs/tutorial/phase-1.en.md), [actual contracts](../../docs/architecture/contracts.en.md) and [overview](../../docs/architecture/overview.en.md).
