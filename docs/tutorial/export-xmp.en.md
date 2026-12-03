# Export keywords on copies

[Français](export-xmp.md)

An XMP sidecar is a metadata file beside an image.
Export uses the latest accepted or corrected decisions from [review](revue-mots-cles.en.md).
Rejections and missing decisions add nothing.
Prerequisites: Phase 2 environment, reviewed session and available matching photos.
PowerShell is open at the project root. Paths are fictional.

![A plan precedes copies and sidecars; the journal supports rollback.](../images/xmp-export.svg)

## Prepare the plan

1. Run the simulation.

   ```powershell
   & .\scripts\Export-ValidatedKeywords.ps1 -SessionDirectory 'D:\EtatPrive\revue-001' -ImagesDirectory 'D:\Photos\Pilote' -Output 'D:\EtatPrive\plan-xmp.json' -PlanOnly
   ```

   Expected result: a private plan describes located photos and selected concepts.

2. Inspect errors and concepts in the plan.

   Expected result: every required content is located by SHA-256, its file fingerprint.

A name alone does not prove photo identity. Missing content prevents export.
Simulation creates no copies or sidecars.

## Create the batch

1. Export to a new folder.

   ```powershell
   & .\scripts\Export-ValidatedKeywords.ps1 -SessionDirectory 'D:\EtatPrive\revue-001' -ImagesDirectory 'D:\Photos\Pilote' -Output 'D:\EtatPrive\export-xmp-001'
   ```

   Expected result: `files`, `backups` when needed and `journal.json` appear in the batch.

2. Compare the summary with the plan.

   Expected result: exported photos and concepts match your choices.

Keep the batch outside images, the session and Git.
Files follow the `image.ext.xmp` convention.
Copies keep embedded metadata: they are not anonymized.
Decisions and originals remain unchanged.

## Understand fields

| Field | Content |
| --- | --- |
| `dc:subject` | Labels without exact duplicates |
| `lr:hierarchicalSubject` | Known classification paths; Adobe extension |
| `Iptc4xmpExt:AboutCvTerm` | Concept identifiers and names |

Media Topics are not IPTC SubjectCode codes.
A Getty fragment does not always supply all parents; no complete hierarchy is invented.
Notes, actors, descriptions, OCR text, names and coordinates are not added.

An existing sidecar is merged conservatively and backed up.
Two naming conventions together, ambiguous XML or unsupported encoding cause rejection.
The accepted format is UTF-8, with or without an initial byte mark. UTF-16 is not converted automatically.
Unknown properties are preserved by meaning; initial bytes remain in the backup.

## Check and roll back if needed

ExifTool read two HEIC copies in the recorded trial: 4 concepts for one photo, 3 for the other.
digiKam display and round trip remain pending in a [separate laboratory](digikam-lab.en.md).
Reading a file does not prove compatibility with every application.

1. Run rollback only if you want to remove this export.

   ```powershell
   & .\scripts\Undo-KeywordExport.ps1 -ExportDirectory 'D:\EtatPrive\export-xmp-001'
   ```

   Expected result: new sidecars are removed or previous ones restored within the batch.

Photo copies remain. Rollback affects neither sources nor their sidecars.
A changed fingerprint causes rejection. The `rolling_back` state supports resuming an interrupted rollback.
The journal is not tamper-proof cryptographic evidence.

## Troubleshoot

| Symptom | Action | Result to check |
| --- | --- | --- |
| Missing source | Check the image folder used by the plan. | Each required fingerprint is located. |
| Two sidecars detected | Inspect both conventions on a working copy. | The conflict is understood before another attempt. |
| Rollback rejected | Compare files with the private journal. | The external modification is identified. |
| Keywords invisible in digiKam | Follow the laboratory protocol. | Sidecar reading is tested separately. |

Rollback trials use fictional data. This guide does not roll back a private batch for you.
