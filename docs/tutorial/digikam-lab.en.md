# Test digiKam in a private laboratory

[Français](digikam-lab.md)

The laboratory is a test folder containing new HEIC copies and their XMP sidecars.
An XMP sidecar stores metadata beside an image.
digiKam display and round trip remain pending. An initial comparison only checked the copies.

Prerequisites: [available XMP export](export-xmp.en.md), Phase 2 environment and separately installed digiKam.
Recorded preparation uses digiKam 9.1.0 Qt6 Windows 64-bit outside the repository.
Its fingerprint matched KDE's published value; its detached signature was not verified cryptographically.
Paths below are fictional. Run commands from the root in PowerShell.

![The reference batch remains separate from the laboratory, its database and its configuration.](../images/digikam-lab.svg)

## Prepare a new trial

1. Close digiKam.

   Expected result: no instance can reuse another collection.

2. Prepare the laboratory.

   ```powershell
   & .\scripts\Invoke-DigiKamLab.ps1 -Action Prepare -ReferenceExport 'D:\EtatPrive\export-xmp-001' -LabDirectory 'D:\EtatPrive\digikam-001'
   ```

   Expected result: `collection`, `config`, `database`, `baseline.json` and `observations.json` are available.

3. Open this laboratory with your local executable.

   ```powershell
   & .\scripts\Invoke-DigiKamLab.ps1 -Action Open -LabDirectory 'D:\EtatPrive\digikam-001' -DigiKam 'C:\Outils\digiKam\digikam.exe'
   ```

   Expected result: the launcher displays dedicated collection and database paths.

The folder must be new, outside Git and the reference batch.
Copies keep their private metadata.
A dedicated database and configuration do not necessarily isolate every digiKam cache.

## Check reading

1. Select only `D:\EtatPrive\digikam-001\collection` in the wizard.

   Expected result: no personal photo library is added.

2. Select SQLite at `D:\EtatPrive\digikam-001\database`.

   Expected result: the path matches the launcher display.

3. Enable sidecar reading with the `image.ext.xmp` convention.

   Expected result: the setting keeps the image extension in the sidecar name.

4. Examine previews and tags.

   Expected result: planned concepts are visible; the recorded batch expects 4 concepts and 3 concepts.

5. Record each observation in `observations.json`.

   Expected result: `pass`, `fail` or `not_visible` replaces `not_tested` for examined points.

Setting labels depend on digiKam's language.
A missing panel for identifiers does not prove identifier loss.
Enable neither geocoding nor face recognition for this trial.

## Check the round trip

1. Set writing to XMP sidecars only.

   Expected result: embedded writing into images is not selected.

2. Disable delayed synchronization.

   Expected result: the trial's writing operation can be observed directly.

3. Run database-to-file synchronization only on this collection.

   Expected result: only the two laboratory copies are targeted.

4. Close digiKam after processing finishes.

   Expected result: no operation remains active during comparison.

5. Compare files.

   ```powershell
   & .\scripts\Invoke-DigiKamLab.ps1 -Action Compare -LabDirectory 'D:\EtatPrive\digikam-001'
   ```

   Expected result: `comparison.json` separates reference, images, XMP bytes and XML properties.

Comparison does not prove a write occurred when files remain unchanged.
It ignores some ordering and XML prefix changes; it does not calculate every possible equivalence.
An old report is not a result for a new rejected attempt.

## Troubleshoot

| Symptom | Action | Result to check |
| --- | --- | --- |
| Another instance detected | Close the existing instance. | The launcher accepts dedicated startup. |
| Missing tags | Check sidecar reading on the test collection. | Settings use `image.ext.xmp`. |
| Lost properties | Keep the laboratory for diagnosis. | The report permits a precise comparison. |
| New trial needed | Prepare another fresh folder. | The reference remains intact. |

Do not apply export rollback to the laboratory: its journal belongs to the reference batch.
Read the [official digiKam metadata settings](https://docs.digikam.org/en/setup_application/metadata_settings.html).
