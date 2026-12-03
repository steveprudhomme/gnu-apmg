# Install and prepare GNU APMG

[Français](INSTALL.md)

**Version: 0.4.0a1.** This guide uses Windows 11 and PowerShell.
Python 3.12 or later is required. ExifTool reads metadata: information stored with a photo.
The paths below are fictional. Adapt them before running commands from the project root.

## Check the core from source

1. Check the Python version.

   ```powershell
   py --version
   ```

   Expected result: Python 3.12 or later.

2. Check the project version.

   ```powershell
   py -m photosemantique --version
   ```

   Expected result: `GNU APMG 0.4.0a1`.

3. Install ExifTool using the [official ExifTool guide](https://exiftool.org/).

   Expected result: a local executable and its `exiftool_files` folder remain together.

4. Check that executable.

   ```powershell
   & 'C:\Outils\ExifTool\exiftool.exe' -ver
   ```

   Expected result: a version number. The recorded pilot used version 13.63.

## Make a first inventory

Photos are in `C:\Photos\Pilote`. Outputs are in `C:\PhotoSemantique-Etat`, outside photos and Git.
SQLite is the local database format. JSONL contains one JSON record per line.

1. Run the inventory.

   ```powershell
   py -m photosemantique scan 'C:\Photos\Pilote' --db 'C:\PhotoSemantique-Etat\inventaire.sqlite' --jsonl 'C:\PhotoSemantique-Etat\inventaire.jsonl' --exiftool 'C:\Outils\ExifTool\exiftool.exe'
   ```

   Expected result: the private database and JSONL file are created; photos remain unchanged.

2. Display the summary.

   ```powershell
   py -m photosemantique report --db 'C:\PhotoSemantique-Etat\inventaire.sqlite'
   ```

   Expected result: aggregate counts without private paths.

The `--no-exif` option replaces `--exiftool` for a trial without metadata extraction.
Such a trial does not validate ExifTool reading.

## Optional development installation

A virtual environment keeps the project's Python packages separate.
Installation can download the build tools declared in `pyproject.toml`.
Running from source remains possible without this installation.

1. Create the environment.

   ```powershell
   py -m venv .venv
   ```

   Expected result: the `.venv` folder exists.

2. Install the project in that environment.

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -e .
   ```

   Expected result: installation finishes without an error.

3. Check the installed command.

   ```powershell
   .\.venv\Scripts\gnu-apmg.exe --version
   ```

   Expected result: `GNU APMG 0.4.0a1`. The `photosemantique` alias remains available after installation.

## Add experimental functions

Phase 2 prepares images and produces suggested visual information or text.
Optical character recognition (OCR) suggests a transcription; it does not confirm accuracy.

1. Check free space before downloads of several Go.

   Expected result: enough space for packages, models and private outputs.

2. Run the optional setup.

   ```powershell
   & .\scripts\Setup-Phase2.ps1 -DownloadVisionModel -DownloadOcrModels
   ```

   Expected result: `.venv-phase2` and local models are available.

Declared versions are in `pyproject.toml` and `requirements-phase2-windows.lock.txt`.
This Windows lock file does not prove compatibility on every system.
Do not delete a possible `.venv-phase2` junction target as if it were a cache.

## Check or continue

- [Inventory tutorial](docs/tutorial/phase-1.en.md): before and after fingerprints.
- [Phase 2 tutorial](docs/tutorial/phase-2.en.md): preparation and models.
- [Keyword review](docs/tutorial/revue-mots-cles.en.md): export then import decisions.
- [XMP export on copies](docs/tutorial/export-xmp.en.md): plan and rollback.
- [Evaluation and search](docs/tutorial/evaluation-search.en.md): Phase 2 environment and SQLite FTS5, its text search engine.
- [digiKam laboratory](docs/tutorial/digikam-lab.en.md): separate installation and pending visual test.
- [Help by symptom](docs/manual/troubleshooting.en.md).

The [review record](docs/redaction/audit.en.md) gives the latest test results and remaining limits.
The development package was built offline; no global installation or signed binary release is claimed.

## Prepare manual publication

Publication uses Python 3.12 or later, DITA-OT 4.4.2, Java 17 or later and GNU Texinfo.
Apache FOP produces PDFs; the HTML5 transformation produces Web pages.
`makeinfo` or `texi2any --info` compiles Texinfo sources.
GNU Info and man readers support reading checks; groff formats man pages.
On Windows, the planned workflow uses Ubuntu in WSL for Java, DITA-OT and Texinfo.
Local tools and their JSON configuration stay outside Git.
No LaTeX tool is required.

```powershell
& .\scripts\Build-ManualPdf.ps1 -Python '.\.venv-phase2\Scripts\python.exe' -OutputDirectory '..\publication-manuels\0.4.0a1'
```

Expected result: `fr-CA/{pdf,html5,man,info}` and `en-CA/{pdf,html5,man,info}` under the requested directory.
The script keeps its historical name; it publishes all four formats.
The [publication tutorial](docs/redaction/review-tutorial.en.md) describes sources, checks and limits.
