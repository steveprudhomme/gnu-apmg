# Inventory photos without changing them

[Français](phase-1.md)

This tutorial uses GNU APMG 0.3.0a3 in PowerShell, from the project root.
Inventory describes files; it does not reorganize photos.
ExifTool reads their metadata: information stored with an image.

Prerequisites: [prepared installation](../../INSTALL.en.md), private copies and an independent backup.
Example paths are fictional. Keep outputs outside photos and Git.

![Photos are read and the database is written to another folder.](../images/phase1-pipeline.svg)

## Prepare folders

1. Put your copies in `C:\Photos\Pilote`.

   Expected result: only selected photos are in this folder.

2. Create the private folder `C:\PhotoSemantique-Etat`.

   Expected result: it is separate from photos and the repository.

3. Record initial fingerprints with PowerShell.

   ```powershell
   Get-ChildItem -LiteralPath 'C:\Photos\Pilote' -File -Recurse |
     Get-FileHash -Algorithm SHA256 |
     Sort-Object Path |
     Select-Object Path, Hash |
     ConvertTo-Json -Depth 4 |
     Set-Content -LiteralPath 'C:\PhotoSemantique-Etat\avant.json' -Encoding utf8
   ```

   Expected result: `avant.json` contains private file fingerprints.

SHA-256 calculates a content fingerprint. Matching fingerprints are used here to detect exact copies.
Before and after records assume a stable set of files.

## Run inventory

1. Run the scan with your local ExifTool.

   ```powershell
   py -m photosemantique scan 'C:\Photos\Pilote' --db 'C:\PhotoSemantique-Etat\inventaire.sqlite' --jsonl 'C:\PhotoSemantique-Etat\inventaire.jsonl' --exiftool 'C:\Outils\ExifTool\exiftool.exe'
   ```

   Expected result: a private SQLite database and JSONL manifest are available.

2. Display the report.

   ```powershell
   py -m photosemantique report --db 'C:\PhotoSemantique-Etat\inventaire.sqlite'
   ```

   Expected result: the report gives counts of contents, paths, scans and errors.

SQLite is a local database. JSONL stores one JSON record per line.
The exit code is `0` without errors, `2` for a partial result and `1` for a fatal error.
The `--no-exif` option permits a trial without metadata; it does not validate ExifTool.
Symbolic links and junctions encountered during traversal are ignored.
A known extension does not guarantee a valid image file.

## Check files

1. Record final fingerprints.

   ```powershell
   Get-ChildItem -LiteralPath 'C:\Photos\Pilote' -File -Recurse |
     Get-FileHash -Algorithm SHA256 |
     Sort-Object Path |
     Select-Object Path, Hash |
     ConvertTo-Json -Depth 4 |
     Set-Content -LiteralPath 'C:\PhotoSemantique-Etat\apres.json' -Encoding utf8
   ```

   Expected result: `apres.json` describes the same file set.

2. Compare the records.

   ```powershell
   Compare-Object (Get-Content -LiteralPath 'C:\PhotoSemantique-Etat\avant.json') (Get-Content -LiteralPath 'C:\PhotoSemantique-Etat\apres.json')
   ```

   Expected result: no differences are displayed.

This comparison does not detect a change exactly reversed between the two records.
The database does not replace a photo backup.

## Understand the summary

![Contents, locations, scans and metadata are stored separately.](../images/phase1-database.svg)

A recorded synthetic example contains three files, two contents and one exact-copy group.
These counts are not the expected result for every collection.
The recorded real pilot used 200 copies: 100 HEIC, 50 JPG and 50 PNG.
Two scans with ExifTool 13.63 completed without errors or changed fingerprints.
This trial does not validate unrepresented formats or every possible HEIC file.

## Troubleshoot

| Symptom | Action | Result to check |
| --- | --- | --- |
| ExifTool not found | Check the `--exiftool` path. | The `-ver` command displays its version. |
| Output rejected | Choose a folder outside photos and Git. | The scan accepts the new location. |
| Exit code `2` | Inspect private errors in `scan_items`. | Each failed file has an identified cause. |
| Interrupted scan | Run the same command again. | A new scan appears without duplicating contents. |

A caught interruption becomes `interrupted`. A sudden power loss can leave `running`; full recovery still needs improvement.
Read the [private pilot](../validation/pilot-runbook.en.md), [troubleshooting](../manual/troubleshooting.en.md) and [Phase 2](phase-2.en.md).
Earlier test records remain in Git history and the [roadmap](../../ROADMAP.md).
