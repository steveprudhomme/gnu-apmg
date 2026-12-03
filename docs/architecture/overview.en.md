# Current architecture

[Français](overview.md)

GNU APMG 0.3.0a3 is a modular monolith: one Python package with modules that have distinct roles.
A command-line interface (CLI) runs operations.
The main flow is `inventory → phase2 → review → xmp_export`.
Evaluation and search also read observations without changing decisions.

| Actual module | Role | Private output |
| --- | --- | --- |
| `inventory`, `exiftool`, `storage` | Inventory and metadata reading | SQLite and optional JSONL |
| `phase2` | Preparation, local vision and text recognition (OCR) | PNG, manifest and JSONL |
| `taxonomy` | Public vocabulary consultation | Lookup results |
| `review` | Lexical candidates and human decisions | Review database and local page |
| `xmp_export` | Accepted keywords on copies | Images, XMP sidecars and journal |
| `digikam_lab` | Interoperability laboratory | Copies and XML comparison |
| `analysis_corpus` | Checked observation input | Snapshot used in memory |
| `evaluation` | Human references and measurements | JSON and local page |
| `search` | Word search | Rebuildable SQLite FTS5 database |

JSONL contains one JSON record per line.
XMP stores metadata; an XMP sidecar is separate from the image.
FTS5 is SQLite's text search engine.
A search result remains a suggestion with its provenance.

## Boundaries and limits

Private outputs are separate from photos and Git.
ExifTool is a local process; vision contacts Ollama at `127.0.0.1:11434`.
OCR uses local models. Blocking Python connections does not replace a firewall.
`analysis_corpus` reuses the review observation reader; modules are therefore not all independent executables.
Interface versions must follow the [implemented contract](contracts.en.md).

Complete orchestration, faces, geocoding, vectors and the event graph remain planned.
The digiKam round trip awaits human observation. File tests do not validate it.

## Decisions and further reading

- [ADR-0001: modular monolith](adr/0001-modular-monolith.en.md).
- [ADR-0002: local processing](adr/0002-local-first.en.md).
- [Actual data model and targets](data-model.en.md).
- [Memory budget](vram.en.md).
- [Comparison with existing tools](comparative-study.en.md).
- [Task manual](../manual/README.en.md).

An ADR is an architecture decision record. Both ADRs retain proposed status.
