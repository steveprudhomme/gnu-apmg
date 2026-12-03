# Implemented exchange reference

[Français](contracts.md)

This page describes GNU APMG 0.3.0a3. Earlier design contracts are not delivered interfaces.
A command-line interface (CLI) uses the options below.
Words such as `SOURCE`, `DB` and `SESSION` are parameters to replace, not real paths.

## Inventory

```text
python -m photosemantique scan SOURCE --db DB [--exiftool EXE] [--jsonl MANIFEST] [--no-exif]
python -m photosemantique report --db DB
```

Exit codes: `0` without errors, `2` for a partial scan, `1` for a fatal error.
Optional JSONL contains `path_local`, `asset_sha256`, `status`, `error_code` and `error_detail`.
JSONL means one JSON record per line. Paths and detailed errors remain private.
Metadata is in `source_metadata`, with its JSON value and ExifTool version.
The [actual SQL migration](../../photosemantique/migrations/0001_inventory.sql) is authoritative for tables.

## Phase 2

```text
python -m photosemantique.phase2 prepare SOURCE --output DOSSIER
python -m photosemantique.phase2 vision DOSSIER --model MODELE --output FICHIER_JSONL
python -m photosemantique.phase2 ocr DOSSIER --detection MODELE_DETECTION_LOCAL --recognition MODELE_RECONNAISSANCE_LOCAL --output FICHIER_JSONL
```

Preparation produces `image.png` and `manifest.json`.
Observations follow the [Phase 2 v1 schema](../../photosemantique/schemas/phase2-observation.schema.json).
They retain identifier, photo, type, text, tool, version, model fingerprint and derivative fingerprint.
Status is always `suggested` and confidence `null`.
OCR, optical character recognition, also retains polygons in derivative pixels and raw scores.
The exit code is `0` when technical processing succeeds, otherwise `1`.
`incomplete_response` identifies a rejected truncated vision response.

## Human review

```text
python -m photosemantique.review create --input OBSERVATIONS --output SESSION [--prepared DERIVE]
python -m photosemantique.review apply SESSION --decisions LOT_JSON --actor ACTEUR
python -m photosemantique.review render SESSION
python -m photosemantique.review status SESSION
```

`--input` and `--prepared` are repeatable.
The batch contains `version`, `batch_id`, `session_id`, `base_revision`, `catalogue_digest` and `decisions`.
Each decision contains `observation_id`, `action`, `concept_uris` and `note`.
`accept` requires suggested candidates; `correct` permits manually chosen known concepts; `reject` contains no concept.
The transaction rejects an entire inconsistent batch. The same batch can be replayed without duplication.
The actor is not authenticated. The latest decision per observation gives the current state.

## XMP export

```text
python -m photosemantique.xmp_export plan --session SESSION --images IMAGES --output PLAN_JSON
python -m photosemantique.xmp_export export --session SESSION --images IMAGES --output DOSSIER_EXPORT
python -m photosemantique.xmp_export rollback DOSSIER_EXPORT
```

The batch contains `files`, `backups` when needed and `journal.json`.
Written fields are `dc:subject`, `lr:hierarchicalSubject` and `Iptc4xmpExt:AboutCvTerm`.
Media Topics do not become SubjectCode codes.
Rollback restores sidecars within the batch; photo copies remain.

## Evaluation and search

```text
python -m photosemantique.evaluation template --observations JSONL --output REFERENCES
python -m photosemantique.evaluation page --observations JSONL --references REFERENCES --output HTML
python -m photosemantique.evaluation score --observations JSONL --references REFERENCES --output RAPPORT
python -m photosemantique.search build --observations JSONL --output INDEX
python -m photosemantique.search query --index INDEX TEXTE [--kind object|description|text] [--limit 20]
```

`--observations` accepts multiple files. The page also accepts `--prepared` with multiple folders.
References remain separate from XMP decisions.
Search indexes suggestions only; ranking is not validation.
[Tutorials](../TUTORIEL.en.md) give fictional paths and expected results.

## Vocabulary consultation

```text
python -m photosemantique.taxonomy QUERY [--source iptc|getty] [--include-retired]
```

This command only reads bundled public vocabularies.
It assigns no photo keywords. [Official labels](../ontology/README.en.md) remain unchanged.
