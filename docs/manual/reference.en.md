# Read command help

[Lire l'aide des commandes en français](reference.md) · [Open the manual](README.en.md)

A command is an action entered in a terminal.
The `--help` option lists its parameters without analyzing a photo.
A parameter specifies a file or option.

1. Open PowerShell in the repository directory.
2. Run the command for your task.

| Task | Help command |
| --- | --- |
| Inventory or show a report | `python -m photosemantique --help` |
| Prepare, describe or read text | `python -m photosemantique.phase2 --help` |
| Find a concept | `python -m photosemantique.taxonomy --help` |
| Review keywords | `python -m photosemantique.review --help` |
| Export or undo XMP sidecars | `python -m photosemantique.xmp_export --help` |
| Measure quality or prepare the page | `python -m photosemantique.evaluation --help` |
| Build or query the index | `python -m photosemantique.search --help` |
| Prepare or compare the digiKam trial | `python -m photosemantique.digikam_lab --help` |

Expected result: help lists the options, then the program exits.
JSON output uses stable English keys for other software.
These keys are not instructions to translate.
Human-facing explanations are bilingual.

The [manual's how-to guides](README.en.md#complete-a-task) show complete commands.
They explain where to keep private outputs.
