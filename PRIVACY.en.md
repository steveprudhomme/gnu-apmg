# Privacy of photos and results

[Français](PRIVACY.md)

Analyses are designed to run on your computer.
Required models can be downloaded during installation.
Synchronization software can transfer a folder independently of GNU APMG.

## Data to keep private

- Original photos, copies and previews.
- Paths, dates and GPS coordinates: the position stored with a photo.
- Recognized text, descriptions and keyword suggestions.
- SQLite databases, JSONL files, review and evaluation pages.
- Human references, decisions, search indexes and export journals.

A SHA-256 fingerprint identifies file contents; it does not make all data anonymous.
A derivative without metadata can still show a person or private text.
An export copy keeps its source's embedded metadata.

## Usage rules

Keep outputs outside photo folders and every Git repository.
Use copies for export trials and an independent backup for originals.
Publish only fictional data or aggregate results without private identifiers.
Review the rights and consent of photographed people for the intended use.

Face recognition and geocoding are not implemented.
No identity, address or sensitive characteristic should be inferred as certain fact.
Deleting a database does not delete its copies, exports or backups.

This policy is not regulatory certification.
Read [security](SECURITY.en.md), the [private pilot](docs/validation/pilot-runbook.en.md) and the [export guide](docs/tutorial/export-xmp.en.md).
