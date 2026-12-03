# Component: Export on copies

[Français](README.md)

**Status in 0.3.0a3:** Implemented for accepted or corrected keywords. ExifTool reading checked on two HEIC copies.

| Item | Reference |
| --- | --- |
| Actual code | `photosemantique/xmp_export.py` |
| Input | Review session and matching image folder. |
| Output | Plan, copies, XMP sidecars, backups and rollback journal. |

An XMP sidecar stores metadata separately. Copies keep private embedded metadata; the digiKam test remains open.

JSONL contains one JSON record per line. Private results remain outside Git.
Originals remain unchanged.

Read the [operation guide](../../docs/tutorial/export-xmp.en.md), [actual contracts](../../docs/architecture/contracts.en.md) and [overview](../../docs/architecture/overview.en.md).
