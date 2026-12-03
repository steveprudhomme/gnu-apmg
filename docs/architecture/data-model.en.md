# Where is data stored?

[Français](data-model.md)

A SHA-256 fingerprint identifies file contents.
Multiple paths can refer to the same contents. They remain separate locations.
Actual tables are defined by the [SQL migration](../../photosemantique/migrations/0001_inventory.sql).

| Actual storage | Contents | Limit |
| --- | --- | --- |
| Original image | Original embedded metadata | Read-only |
| SQLite inventory | `assets`, `file_locations`, `scans`, `scan_items`, `source_metadata`, `schema_migrations` | Private database outside photos |
| Phase 2 JSONL | Suggestions and provenance, OCR regions | No automatically confirmed fact |
| `review.sqlite` | `metadata`, `batches`, `decisions` | Separate keyword history |
| XMP batch | Copies, sidecars, backups and journal | No descriptions, OCR, identities or GPS added |
| JSON references and reports | Human annotations and measurements | `null` distinguishes unannotated fields |
| FTS5 index | Searchable suggestions and sources | Rebuildable, without validated decisions |

SQLite is a local database. JSONL contains one JSON record per line.
OCR means optical character recognition. XMP is a metadata format.
FTS5 provides word search in SQLite.

The latest review decision gives the current state without overwriting initial analyses.
A declared actor is not an authenticated identity.
Journals are not protected against every direct file edit.

## What remains a target

The graph of photo relationships, events, identified people and resolved locations is not implemented.
Vectors, numerical representations for similarity search, also remain planned.
No target table should be presented as an existing migration.
The [exchange contract](contracts.en.md) describes current fields.
