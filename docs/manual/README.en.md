# Choose a task in GNU APMG

[Ouvrir le manuel français](README.md) · [Read the writing rules](../redaction/README.en.md)

GNU APMG describes photos on your computer.
It suggests text and keywords.
A person chooses what is correct.
The software is a pre-release: some planned features are not available.

## Learn with an example

A tutorial guides a first trial.
Use copies and keep private photos outside the Git repository.
Git records the history of project files.

- [Make a first photo inventory](../tutorial/phase-1.en.md).
- [Prepare a photo and obtain suggestions](../tutorial/phase-2.en.md).
- [Choose keywords from reference vocabularies](../tutorial/taxonomie.en.md).

## Complete a task

A how-to guide leads to a specific result.

- [Install the required tools](../../INSTALL.en.md).
- [Review and export keyword decisions](../tutorial/revue-mots-cles.en.md).
- [Create XMP sidecars on copies](../tutorial/export-xmp.en.md).
- [Measure errors and search text](../tutorial/evaluation-search.en.md).
- [Prepare a digiKam test on two copies](../tutorial/digikam-lab.en.md).

An XMP sidecar is a file that stores annotations beside a photo.
The current export does not write to original photos.

## Check a detail

A reference describes commands and formats.

- [Check options with tool help](reference.en.md).
- [Check data formats](../architecture/data-model.en.md).
- [Check exchanges between modules](../architecture/contracts.en.md).
- [Check photo categories](../ontology/TAXONOMIE-PERSONNELLE.en.md).

## Understand how it works

An explanation presents the reasons for a choice.

- [Understand the photo workflow](../architecture/overview.en.md).
- [Understand model memory limits](../architecture/vram.en.md).
- [Understand planned local place lookup](../architecture/offline-geocoding.en.md).
- [Understand private-data protection](../../PRIVACY.en.md).

## Resolve a problem

[Open symptom-based troubleshooting](troubleshooting.en.md).
Troubleshooting starts with what you observe.
It gives a safe action and the expected result.

## Check a procedure with a beginner

1. Choose a copy of a synthetic or non-private photo.
2. Open the same tutorial in each language.
3. Follow one action at a time.
4. Compare paths, units and expected results.
5. Record steps that need an explanation.

The [review record](../redaction/audit.en.md) lists completed checks.
Unperformed trials remain open.

## Choose a manual format

DITA maps are authoritative for all four publications.
Markdown guides remain independent pages; synchronization requires bilingual review.

| Need | Format |
| --- | --- |
| Read or print a document | PDF |
| Navigate topics | HTML5 |
| Look up a command in a terminal | man, section 1 |
| Browse the text manual and its cross-references | GNU Info |

Version 0.4.0a1 outputs are in `../publication-manuels/0.4.0a1-final-checked/{fr-CA,en-CA}/{pdf,html5,man,info}`, relative to the repository root.
Read the [DITA source guide](../dita/README.en.md) and the [build tutorial without LaTeX](../redaction/review-tutorial.en.md).
Beginner trials and accessibility certifications remain open.
