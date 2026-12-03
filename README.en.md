# GNU Automatic Picture Metadata generator (GNU APMG)

[Lire cette page en français](README.md)

GNU APMG inventories your photos and suggests metadata, the information describing them, on your computer.
You choose the keywords; automatic suggestions do not guarantee accuracy, and original photos remain unchanged.

**Free of charge, free software and open source**, under the [GNU GPL version 3 only](COPYING), without warranty.
**Pre-alpha 0.3.0a3**: experimental software, with no promised release schedule or official GNU affiliation.

![Photos are read; a local inventory is written to a separate folder.](docs/images/phase1-pipeline.svg)

This diagram illustrates the inventory process; it is not an interface screenshot. No demonstration video is available.

## Prepare for the first trial

- **Python 3.12 or later** is required. The Python module keeps the name `photosemantique`.
- **Windows** is the verified system. Linux is included in automated repository checks, without a guarantee for the complete HEIC process.
- HEIC is an image format. Its preparation uses the optional Pillow and pillow-heif libraries.
- The inventory core needs no additional Python packages. ExifTool adds embedded metadata reading.
- Vision suggests descriptions and objects. It uses Ollama, a tool that runs a local artificial intelligence model.
- The vision pilot computer has an NVIDIA RTX 4070 with **12 GB**. Ollama and this card serve vision; the core does not require them.
- Optical character recognition (OCR) suggests text within an image; it uses the optional PaddleOCR and PaddlePaddle packages.

The [installation guide](INSTALL.en.md) details optional dependencies, models and their downloads of several GB.

## Check startup without installation

Run these PowerShell commands from the repository folder containing this README.
They create no private output and install nothing on your computer.

1. Check the Python version.

   ```powershell
   py --version
   ```

   Expected result: Python 3.12 or later.

2. Check the GNU APMG version.

   ```powershell
   py -m photosemantique --version
   ```

   Expected result: `GNU APMG 0.3.0a3`.

3. Display help.

   ```powershell
   py -m photosemantique --help
   ```

   Expected result: the `scan` and `report` commands appear.

The [inventory tutorial](docs/tutorial/phase-1.en.md) continues with your photo copies.
Keep all private outputs outside photo folders and the Git repository, the public project history.

## Distinguish available and planned functions

| Status | Function |
| --- | --- |
| Available | Inventory and exact copy detection with SHA-256, a fingerprint calculated from file contents. |
| Available with ExifTool | Embedded metadata reading. The `--no-exif` option allows a trial without this reading. |
| Experimental, available with optional dependencies | HEIC preparation, vision suggestions and OCR. |
| Available | Human keyword review and export of XMP sidecars, annotation files placed beside new copies. |
| Available | Human reference preparation, checked answers for measuring errors, and local word search. |
| Planned, not implemented | Geocoding, meaning finding a place, and face recognition. |
| Planned, not implemented | Vector search, using proximity between numerical representations, and an event graph, linking events. |

## Understand results and limits

- The Phase 1 pilot inventoried **200 copies: 100 HEIC, 50 JPG and 50 PNG**, with no fingerprint changes.
- Current evaluation contains **54 observations across 3 private photos**, from five analysis files.
- **Zero human evaluation references** are filled in; quality measurements remain undefined (`null`).
- Keyword decisions form a separate review; they do not replace evaluation references.
- Vision accepted two HEIC trials out of three and rejected an incomplete response; this does not establish general accuracy.
- The README targets understanding within **30 seconds**. No timed reader trial has been performed.
- XMP export applies only to new copies. Copies keep their embedded metadata and remain private.
- The digiKam graphical interface test and annotation round trip remain pending.
- No signed binary release is available. Readability and accessibility goals are not completed validations.

The [review record](docs/redaction/audit.en.md) gives check results and remaining verification work.

## Explore further and participate

- [Install GNU APMG](INSTALL.en.md) and [choose a task in the manual](docs/manual/README.en.md).
- [Read the manual's DITA sources](docs/dita/README.en.md), a documentation format organized by topic.
- [French PDF manual](output/pdf/gnu-apmg-manual-fr.pdf) and [English PDF manual](output/pdf/gnu-apmg-manual-en.pdf).
- These PDFs are produced from DITA using LaTeX/XeLaTeX, document composition tools. Rendered pages and command text were checked. PDF/UA certification remains open.
- [Resolve a problem](docs/manual/troubleshooting.en.md) and [read frequent questions](FAQ.en.md).
- [Contribute to the project](CONTRIBUTING.en.md) and [read the code of conduct](CODE_OF_CONDUCT.en.md).
- [Read the change history](CHANGELOG.md) and [planned work](ROADMAP.md).
- [Report a problem on GitHub Issues](https://github.com/steveprudhomme/gnu-apmg/issues).
- [Understand governance](GOVERNANCE.en.md) and [protect private data](PRIVACY.en.md).
- [Read vocabulary licences](third_party/vocabularies/README.en.md) and [open the public GNU APMG repository](https://github.com/steveprudhomme/gnu-apmg).
