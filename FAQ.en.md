# Frequent questions

[Français](FAQ.md)

## Are results confirmed?

No. Analyses remain suggestions with their source and `suggested` status.
Keyword review stores your decisions separately. It does not confirm complete descriptions.

## Do photos leave my computer?

Analysis uses local tools. Installation can download packages and models.
A synchronized folder can also cause transfers through its own software.
Outputs contain private information: keep them outside Git.
Read the [privacy policy](PRIVACY.en.md).

## Do HEIC files work?

The pilot read metadata from 100 HEIC copies without changing their fingerprints.
Ten HEIC files produced reduced working images. Three were used for vision and text trials.
These trials do not cover all HEIC files, HDR colours or digiKam display.
The [Phase 2 tutorial](docs/tutorial/phase-2.en.md) explains these limits.

## Is a 12 Go graphics card sufficient?

This is not guaranteed. Two private vision trials completed; a third produced an incomplete response.
Optical character recognition (OCR) uses the processor in the recorded trials.
Read the [memory budget](docs/architecture/vram.en.md).

## How do I save my choices?

Clicks on the review page remain a draft.
Exporting then importing the decision file saves your choices in the private database.
The [review guide](docs/tutorial/revue-mots-cles.en.md) gives the steps.

## How do I transfer keywords?

Export creates copies and XMP sidecars: separate metadata files.
ExifTool read the fields on two HEIC copies. The digiKam round trip remains pending.
Copies keep their embedded private information.
Read the [export guide](docs/tutorial/export-xmp.en.md).

## Why does a quality measurement show `null`?

`null` means an undefined value, for example when human references are missing.
The current corpus has 54 observations across 3 photos and no completed human evaluation annotations.
A verified empty field differs from an unannotated field.
Read the [evaluation guide](docs/tutorial/evaluation-search.en.md).

## Where are faces, locations and search by meaning?

These functions remain planned. Current search finds words in suggestions.
Neither vector search nor an event graph is implemented.
The [roadmap](ROADMAP.md) separates delivered and planned work.

## Does the project replace a gallery?

No. It prepares information for use with other tools.
The [architecture comparison](docs/architecture/comparative-study.en.md) describes digiKam, Immich and ExifTool roles.

## Can I redistribute the project?

Read the [full code licence](COPYING) and [component and data licences](docs/legal/licenses.en.md).
This FAQ grants no additional permission.

## A command fails: where can I find help?

Read [help by symptom](docs/manual/troubleshooting.en.md).
Guides also give the expected result and limits of each step.
