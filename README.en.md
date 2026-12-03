# GNU APMG — Describe your photos locally

[Lire cette page en français](README.md)

GNU APMG inventories your photos and suggests metadata, the information describing them, on your computer.
You choose keywords before exporting them on copies.

**Free of charge, free software and open source**, under the [GNU GPL version 3 only](COPYING), without warranty.
**Pre-alpha 0.4.0a1**: experimental software, with irregular releases and no promised date for the next version.
The full name is GNU Automatic Picture Metadata generator; no official GNU affiliation is claimed.

## Understand the scope

The current workflow covers inventory, local suggestions, human review and export on new copies.
Inventory leaves original photos unchanged; export creates XMP sidecars, annotation files placed beside copies.
Planned features appear below; they are unavailable today.

## See a command example

From the repository folder, run this PowerShell command:

```powershell
py -m photosemantique --version
```

Exact output for this version:

```console
GNU APMG 0.4.0a1
```

![Photos are read; a local inventory is written to a separate folder.](docs/images/phase1-pipeline.svg)

The diagram shows the inventory workflow. It does not represent an interface screenshot.

## Identify available and planned features

**Available**

- Inventory and exact copy detection with SHA-256, a fingerprint calculated from file contents.
- Embedded metadata reading with ExifTool, an optional tool.
- Preparation of HEIC images and experimental vision suggestions with optional dependencies. HEIC is an image format.
- Optical character recognition (OCR), which suggests text present in an image, with optional dependencies.
- Human keyword review and XMP sidecar export on copies.
- Human reference preparation, checked answers for measuring errors, and local word search.

**Planned, not implemented**

- Geocoding, to find a place, and face recognition.
- Vector search, using proximity between numerical representations, and an event graph, to link events.

## Check requirements

- **Python 3.12 or later** is required. The Python module keeps the name `photosemantique`.
- **Windows 11 with PowerShell** is the verified workflow. Linux is included in automated repository checks.
- The complete HEIC workflow is not guaranteed on Linux.
- The inventory core needs no additional Python packages. ExifTool adds embedded metadata reading.
- Experimental features require optional dependencies and local models, files used to produce suggestions.
- Minimum processor, memory and disk requirements have not been established. Models may require several GB.

The [installation guide](INSTALL.en.md) explains the tools, models and dependencies for each feature.

## Start without installation

Open PowerShell in the repository folder containing this README.
These checks read no photos and create no private output.

1. Check the Python version.

   ```powershell
   py --version
   ```

   Expected result: Python 3.12 or later.

2. Display project help.

   ```powershell
   py -m photosemantique --help
   ```

   Expected result: the `scan` and `report` commands appear.

The [inventory tutorial](docs/tutorial/phase-1.en.md) continues with your photo copies.
Keep private outputs outside photo folders and the Git repository, the project's file history.

## Know the status and limits

- Pre-alpha **0.4.0a1** evolves through irregular releases. No delivery date or signed binary release is promised.
- Automatic suggestions can be wrong. Keyword decisions remain separate from references used to measure errors.
- No human evaluation references are filled in; quality measurements remain undefined (`null`).
- The digiKam graphical interface test and annotation round trip remain pending.
- Understanding this README within **30 seconds** is an unmeasured goal.
- No WCAG, ASD-STE100, ISO or PDF/UA conformity is claimed; automatic tests are insufficient.

The [review record](docs/redaction/audit.en.md) details completed checks, pilot results and remaining trials.

## Read manuals and participate

- [Download the 0.4.0a1 manuals in PDF, HTML5, man and Info](output/manual/gnu-apmg-manuals-0.4.0a1.zip).
- [Read the French PDF](output/pdf/gnu-apmg-manual-fr.pdf) or [the English PDF](output/pdf/gnu-apmg-manual-en.pdf).
- [Choose a task in the manual](docs/manual/README.en.md) or [resolve a problem by symptom](docs/manual/troubleshooting.en.md).
- [Rebuild all four formats without LaTeX](docs/redaction/review-tutorial.en.md) from DITA sources, a format for topic-based documentation.
- [Contribute to the project](CONTRIBUTING.en.md) and [read the code of conduct](CODE_OF_CONDUCT.en.md).
- [Read the change history](CHANGELOG.md), [planned work](ROADMAP.md) and [frequent questions](FAQ.en.md).
- [Report a problem on GitHub Issues](https://github.com/steveprudhomme/gnu-apmg/issues).
- [Protect private data](PRIVACY.en.md) and [understand governance](GOVERNANCE.en.md).
- [Read vocabulary licences](third_party/vocabularies/README.en.md) and [open the public repository](https://github.com/steveprudhomme/gnu-apmg).

The published archive and PDFs are in this repository. Photos and private outputs stay outside Git.
